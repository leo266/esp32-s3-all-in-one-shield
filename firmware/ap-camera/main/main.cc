// SPDX-License-Identifier: Apache-2.0
#include <atomic>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>

#include "driver/uart.h"
#include "esp_app_desc.h"
#include "esp_camera.h"
#include "esp_event.h"
#include "esp_heap_caps.h"
#include "esp_http_client.h"
#include "esp_http_server.h"
#include "esp_jpeg_enc.h"
#include "esp_log.h"
#include "esp_netif.h"
#include "esp_psram.h"
#include "esp_timer.h"
#include "esp_wifi.h"
#include "factory_status_led.h"
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "freertos/task.h"
#include "lwip/sockets.h"
#include "lwip/tcp.h"
#include "mbedtls/base64.h"
#include "nvs_flash.h"

namespace {
constexpr char kTag[] = "opendot_ap";
constexpr char kSsid[] = "ESP32S3 CAM";
FactoryStatusLed factory_led;
std::atomic<bool> ap_started{false}, web_ready{false};
constexpr int kWidth = 320;
constexpr int kHeight = 240;
constexpr framesize_t kFrameSize = FRAMESIZE_QVGA;
constexpr int kJpegQuality = 60;
constexpr size_t kOutputCapacity = kWidth * kHeight * 2 + 4096;
SemaphoreHandle_t camera_mutex;
jpeg_enc_handle_t encoder = nullptr;
std::atomic<bool> camera_ready{false};
std::atomic<unsigned> captured{0}, failures{0};
std::atomic<unsigned> leases{0}, last_disconnect_reason{0};
std::atomic<uint64_t> capture_us{0}, encode_us{0};
std::atomic<uint64_t> send_us{0};
std::atomic<unsigned> streamed{0};
std::atomic<bool> benchmarking{false}, streaming{false};
std::atomic<unsigned> repeated_timestamps{0};
int64_t last_frame_timestamp = -1; // Protected by camera_mutex.
esp_netif_t *ap_netif = nullptr;
extern const char page_start[] asm("_binary_index_html_start");
extern const char page_end[] asm("_binary_index_html_end");

// Identical DVP wiring to the supplied N16R8 / GC0308 mainboard.
esp_err_t initialize_camera() {
  if (!esp_psram_is_initialized())
    return ESP_ERR_NO_MEM;
  camera_config_t c = {};
  c.pin_d0 = 11;
  c.pin_d1 = 9;
  c.pin_d2 = 8;
  c.pin_d3 = 10;
  c.pin_d4 = 12;
  c.pin_d5 = 18;
  c.pin_d6 = 17;
  c.pin_d7 = 16;
  c.pin_xclk = 15;
  c.pin_pclk = 13;
  c.pin_vsync = 6;
  c.pin_href = 7;
  c.pin_sccb_sda = 4;
  c.pin_sccb_scl = 5;
  c.pin_pwdn = -1;
  c.pin_reset = -1;
  c.xclk_freq_hz = 20000000;
  c.ledc_timer = LEDC_TIMER_0;
  c.ledc_channel = LEDC_CHANNEL_0;
  // GC0308 can output packed YCbYCr (YUV422), but has no JPEG encoder.
  // Feed that native sensor format straight to esp_new_jpeg.
  c.pixel_format = PIXFORMAT_YUV422;
  c.frame_size = kFrameSize;
  c.jpeg_quality = 12; // Raw sensor; the software encoder uses kJpegQuality.
  c.fb_count = 2;
  c.fb_location = CAMERA_FB_IN_PSRAM;
  c.grab_mode = CAMERA_GRAB_LATEST;
  esp_err_t result = esp_camera_init(&c);
  if (result != ESP_OK)
    return result;
  sensor_t *sensor = esp_camera_sensor_get();
  if (!sensor || sensor->id.PID != GC0308_PID) {
    esp_camera_deinit();
    return ESP_ERR_NOT_SUPPORTED;
  }
  sensor->set_hmirror(sensor, 0);
  sensor->set_vflip(sensor, 0);
  jpeg_enc_config_t jpeg_config = DEFAULT_JPEG_ENC_CONFIG();
  jpeg_config.width = kWidth;
  jpeg_config.height = kHeight;
  jpeg_config.src_type = JPEG_PIXEL_FORMAT_YCbYCr;
  jpeg_config.subsampling = JPEG_SUBSAMPLE_420;
  jpeg_config.quality = kJpegQuality;
  jpeg_config.task_enable = false;
  if (jpeg_enc_open(&jpeg_config, &encoder) != JPEG_ERR_OK) {
    esp_camera_deinit();
    return ESP_ERR_NO_MEM;
  }
  camera_ready = true;
  return ESP_OK;
}

// The caller owns the allocated JPEG. The camera framebuffer always goes back
// to the driver, including error paths. Only one conversion may run at a time.
bool capture_jpeg(uint8_t **jpeg, size_t *length) {
  *jpeg = nullptr;
  *length = 0;
  if (!camera_ready ||
      xSemaphoreTake(camera_mutex, pdMS_TO_TICKS(1500)) != pdTRUE) {
    ++failures;
    return false;
  }
  int64_t capture_start = esp_timer_get_time();
  camera_fb_t *frame = esp_camera_fb_get();
  int64_t encode_start = esp_timer_get_time();
  capture_us += encode_start - capture_start;
  bool ok = frame && frame->format == PIXFORMAT_YUV422 &&
            frame->width == kWidth && frame->height == kHeight &&
            frame->len == static_cast<size_t>(kWidth * kHeight * 2);
  if (ok) {
    int64_t stamp = static_cast<int64_t>(frame->timestamp.tv_sec) * 1000000 +
                    frame->timestamp.tv_usec;
    if (stamp == last_frame_timestamp)
      ++repeated_timestamps;
    last_frame_timestamp = stamp;
    // Camera PSRAM buffers must satisfy the S3 codec's SIMD alignment.
    ok = reinterpret_cast<uintptr_t>(frame->buf) % 16 == 0;
    *jpeg = static_cast<uint8_t *>(heap_caps_malloc(
        kOutputCapacity + 128, MALLOC_CAP_SPIRAM | MALLOC_CAP_8BIT));
    int written = 0;
    if (ok && *jpeg)
      ok = jpeg_enc_process(encoder, frame->buf, frame->len, *jpeg,
                            kOutputCapacity, &written) == JPEG_ERR_OK;
    else
      ok = false;
    if (ok)
      *length = written;
  }
  encode_us += esp_timer_get_time() - encode_start;
  if (frame)
    esp_camera_fb_return(frame);
  xSemaphoreGive(camera_mutex);
  if (ok && *jpeg && *length > 4)
    ++captured;
  else {
    free(*jpeg);
    *jpeg = nullptr;
    *length = 0;
    ++failures;
    ok = false;
  }
  factory_led.SetCameraReady(ok);
  return ok;
}

void status_json(char *out, size_t size) {
  wifi_sta_list_t stations = {};
  esp_wifi_ap_get_sta_list(&stations);
  esp_netif_dhcp_status_t dhcp = ESP_NETIF_DHCP_STOPPED;
  if (ap_netif)
    esp_netif_dhcps_get_status(ap_netif, &dhcp);
  snprintf(
      out, size,
      "{\"version\":\"%s\",\"ssid\":\"%s\",\"ip\":\"192.168.4.1\","
      "\"camera_ready\":%s,\"sensor\":\"GC0308\",\"width\":%d,\"height\":%d,"
      "\"captured\":%u,\"failures\":%u,\"clients\":%d,\"uptime_s\":%lld,\"heap_"
      "free\":%u,\"dhcp_running\":%s,\"leases\":%u,\"last_disconnect_reason\":%"
      "u,\"streamed\":%u,\"streaming\":%s,\"capture_us\":%llu,\"encode_us\":%"
      "llu,\"send_us\":%llu,\"repeated_timestamps\":%u}",
      esp_app_get_description()->version, kSsid,
      camera_ready ? "true" : "false", kWidth, kHeight, captured.load(),
      failures.load(), stations.num, esp_timer_get_time() / 1000000LL,
      static_cast<unsigned>(esp_get_free_heap_size()),
      dhcp == ESP_NETIF_DHCP_STARTED ? "true" : "false", leases.load(),
      last_disconnect_reason.load(), streamed.load(),
      streaming ? "true" : "false", capture_us.load(), encode_us.load(),
      send_us.load(), repeated_timestamps.load());
}

void no_cache(httpd_req_t *req) {
  httpd_resp_set_hdr(req, "Cache-Control", "no-store, max-age=0");
  httpd_resp_set_hdr(req, "X-Content-Type-Options", "nosniff");
}
esp_err_t page_handler(httpd_req_t *req) {
  no_cache(req);
  httpd_resp_set_type(req, "text/html; charset=utf-8");
  return httpd_resp_send(req, page_start, page_end - page_start);
}
esp_err_t status_handler(httpd_req_t *req) {
  char json[1024];
  status_json(json, sizeof(json));
  no_cache(req);
  httpd_resp_set_type(req, "application/json");
  return httpd_resp_sendstr(req, json);
}
esp_err_t capture_handler(httpd_req_t *req) {
  if (benchmarking) {
    httpd_resp_set_status(req, "503 Service Unavailable");
    return httpd_resp_sendstr(req,
                              "Camera benchmark in progress; retry shortly.");
  }
  uint8_t *jpeg = nullptr;
  size_t length = 0;
  no_cache(req);
  if (!capture_jpeg(&jpeg, &length)) {
    httpd_resp_set_status(req, "503 Service Unavailable");
    httpd_resp_set_type(req, "text/plain");
    return httpd_resp_sendstr(req,
                              "Camera unavailable. Wait, then retry. Check the "
                              "ribbon with USB power disconnected.");
  }
  httpd_resp_set_type(req, "image/jpeg");
  esp_err_t result =
      httpd_resp_send(req, reinterpret_cast<const char *>(jpeg), length);
  free(jpeg);
  return result;
}

// A dedicated server keeps the UI/status/photo port responsive while a viewer
// holds its continuous MJPEG connection. No per-frame HTTP request or delay.
esp_err_t stream_handler(httpd_req_t *req) {
  if (benchmarking) {
    httpd_resp_set_status(req, "503 Service Unavailable");
    return httpd_resp_sendstr(req, "Camera benchmark in progress.");
  }
  int no_delay = 1;
  if (setsockopt(httpd_req_to_sockfd(req), IPPROTO_TCP, TCP_NODELAY, &no_delay,
                 sizeof(no_delay)) != 0)
    return ESP_FAIL;
  no_cache(req);
  httpd_resp_set_type(req, "multipart/x-mixed-replace;boundary=opendotframe");
  httpd_resp_set_hdr(req, "Access-Control-Allow-Origin", "*");
  streaming = true;
  esp_err_t result = ESP_OK;
  while (!benchmarking) {
    uint8_t *jpeg = nullptr;
    size_t length = 0;
    if (!capture_jpeg(&jpeg, &length)) {
      result = ESP_FAIL;
      break;
    }
    char header[128];
    int n = snprintf(header, sizeof(header),
                     "\r\n--opendotframe\r\nContent-Type: "
                     "image/jpeg\r\nContent-Length: %u\r\n\r\n",
                     static_cast<unsigned>(length));
    int64_t start = esp_timer_get_time();
    // One MIME part per send, avoiding a separate tiny HTTP chunk per header.
    memmove(jpeg + n, jpeg, length);
    memcpy(jpeg, header, n);
    result = httpd_resp_send_chunk(req, reinterpret_cast<const char *>(jpeg),
                                   length + n);
    free(jpeg);
    send_us += esp_timer_get_time() - start;
    if (result != ESP_OK)
      break;
    ++streamed;
  }
  streaming = false;
  return result;
}

void start_web() {
  httpd_config_t config = HTTPD_DEFAULT_CONFIG();
  config.server_port = 80;
  config.stack_size = 12288;
  config.max_open_sockets = 5;
  config.lru_purge_enable = true;
  config.recv_wait_timeout = 5;
  config.send_wait_timeout = 5;
  httpd_handle_t server = nullptr;
  ESP_ERROR_CHECK(httpd_start(&server, &config));
  const httpd_uri_t routes[] = {
      {.uri = "/",
       .method = HTTP_GET,
       .handler = page_handler,
       .user_ctx = nullptr},
      {.uri = "/status",
       .method = HTTP_GET,
       .handler = status_handler,
       .user_ctx = nullptr},
      {.uri = "/capture",
       .method = HTTP_GET,
       .handler = capture_handler,
       .user_ctx = nullptr},
  };
  for (const auto &route : routes)
    ESP_ERROR_CHECK(httpd_register_uri_handler(server, &route));
  config.server_port = 81;
  config.ctrl_port += 1;
  config.core_id = 1;
  httpd_handle_t stream_server = nullptr;
  ESP_ERROR_CHECK(httpd_start(&stream_server, &config));
  const httpd_uri_t stream_route = {.uri = "/stream",
                                    .method = HTTP_GET,
                                    .handler = stream_handler,
                                    .user_ctx = nullptr};
  ESP_ERROR_CHECK(httpd_register_uri_handler(stream_server, &stream_route));
}

void wifi_event(void *, esp_event_base_t base, int32_t event, void *data) {
  if (base == WIFI_EVENT &&
      (event == WIFI_EVENT_AP_START || event == WIFI_EVENT_AP_STOP)) {
    ap_started = event == WIFI_EVENT_AP_START;
    factory_led.SetNetworkReady(ap_started.load() && web_ready.load());
  }
  if (base == IP_EVENT && event == IP_EVENT_ASSIGNED_IP_TO_CLIENT) {
    ++leases;
    ESP_LOGI(kTag, "DHCP assigned an address to a camera viewer");
    return;
  }
  if (event == WIFI_EVENT_AP_STACONNECTED)
    ESP_LOGI(kTag, "A client joined the camera hotspot");
  if (event == WIFI_EVENT_AP_STADISCONNECTED) {
    const auto *disconnected =
        static_cast<wifi_event_ap_stadisconnected_t *>(data);
    last_disconnect_reason = disconnected->reason;
    ESP_LOGI(kTag, "A client left the camera hotspot, reason=%u",
             last_disconnect_reason.load());
  }
}
void start_ap() {
  ESP_ERROR_CHECK(esp_netif_init());
  ESP_ERROR_CHECK(esp_event_loop_create_default());
  esp_netif_t *netif = esp_netif_create_default_wifi_ap();
  ap_netif = netif;
  esp_netif_ip_info_t info = {};
  IP4_ADDR(&info.ip, 192, 168, 4, 1);
  IP4_ADDR(&info.gw, 192, 168, 4, 1);
  IP4_ADDR(&info.netmask, 255, 255, 255, 0);
  esp_err_t stopped = esp_netif_dhcps_stop(netif);
  if (stopped != ESP_ERR_ESP_NETIF_DHCP_ALREADY_STOPPED)
    ESP_ERROR_CHECK(stopped);
  ESP_ERROR_CHECK(esp_netif_set_ip_info(netif, &info));
  // Setting a static AP address after dhcps_stop leaves DHCP STOPPED.
  // Re-enable it before AP-up so associated viewers receive an address.
  ESP_ERROR_CHECK(esp_netif_dhcps_start(netif));
  wifi_init_config_t init = WIFI_INIT_CONFIG_DEFAULT();
  ESP_ERROR_CHECK(esp_wifi_init(&init));
  ESP_ERROR_CHECK(esp_wifi_set_storage(WIFI_STORAGE_RAM));
  ESP_ERROR_CHECK(esp_event_handler_register(WIFI_EVENT, ESP_EVENT_ANY_ID,
                                             wifi_event, nullptr));
  ESP_ERROR_CHECK(esp_event_handler_register(
      IP_EVENT, IP_EVENT_ASSIGNED_IP_TO_CLIENT, wifi_event, nullptr));
  wifi_config_t wifi = {};
  memcpy(wifi.ap.ssid, kSsid, sizeof(kSsid) - 1);
  wifi.ap.ssid_len = sizeof(kSsid) - 1;
  // Match the proven Lafvin ESP32-S3 camera access point settings.
  wifi.ap.channel = 9;
  wifi.ap.max_connection = 4;
  wifi.ap.authmode = WIFI_AUTH_OPEN;
  wifi.ap.pmf_cfg.required = false;
  ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_AP));
  ESP_ERROR_CHECK(esp_wifi_set_config(WIFI_IF_AP, &wifi));
  ESP_ERROR_CHECK(esp_wifi_set_bandwidth(WIFI_IF_AP, WIFI_BW20));
  ESP_ERROR_CHECK(esp_wifi_start());
  ESP_ERROR_CHECK(esp_wifi_set_max_tx_power(78)); // 19.5 dBm, quarter-dBm units
  ESP_ERROR_CHECK(esp_wifi_set_ps(WIFI_PS_NONE));
  ESP_LOGI(kTag, "Wi-Fi: %s | open network, no password | http://192.168.4.1",
           kSsid);
}

// Factory/support diagnostics over CH343; not required by the browser UI.
void serial_diagnostics(void *) {
  ESP_ERROR_CHECK(uart_driver_install(UART_NUM_0, 1024, 0, 0, nullptr, 0));
  char line[80] = {};
  size_t used = 0;
  for (;;) {
    uint8_t value;
    if (uart_read_bytes(UART_NUM_0, &value, 1, pdMS_TO_TICKS(250)) != 1)
      continue;
    if (value == '\n' || value == '\r') {
      line[used] = 0;
      used = 0;
      if (strcmp(line, "opendot:status") == 0) {
        char json[1024];
        status_json(json, sizeof(json));
        printf("@OPENDOT_AP %s\n", json);
      } else if (strncmp(line, "opendot:bench", 13) == 0) {
        benchmarking = true;
        while (streaming)
          vTaskDelay(pdMS_TO_TICKS(10));
        unsigned requested = 1200;
        unsigned repeats_before = repeated_timestamps.load();
        uint64_t cap_before = capture_us.load(), enc_before = encode_us.load();
        int64_t start = esp_timer_get_time();
        unsigned good = 0;
        size_t bytes = 0;
        for (unsigned n = 0; n < requested; ++n) {
          uint8_t *jpeg = nullptr;
          size_t length = 0;
          if (capture_jpeg(&jpeg, &length)) {
            ++good;
            bytes += length;
          }
          free(jpeg);
        }
        int64_t elapsed = esp_timer_get_time() - start;
        printf("@OPENDOT_BENCH "
               "{\"frames\":%u,\"elapsed_us\":%lld,\"capture_us\":%llu,"
               "\"encode_us\":%llu,\"bytes\":%u,\"repeated_timestamps\":%u}\n",
               good, elapsed, capture_us.load() - cap_before,
               encode_us.load() - enc_before, static_cast<unsigned>(bytes),
               repeated_timestamps.load() - repeats_before);
        benchmarking = false;
      } else if (strcmp(line, "opendot:streamtest") == 0) {
        esp_http_client_config_t config = {};
        config.url = "http://192.168.4.1:81/stream";
        config.timeout_ms = 3000;
        esp_http_client_handle_t client = esp_http_client_init(&config);
        unsigned frames = 0, bytes = 0;
        bool ok = client && esp_http_client_open(client, 0) == ESP_OK;
        if (ok) {
          esp_http_client_fetch_headers(client);
          ok = esp_http_client_get_status_code(client) == 200 &&
               esp_http_client_is_chunked_response(client);
        }
        int64_t start = esp_timer_get_time();
        uint8_t previous = 0;
        bool in_frame = false;
        while (ok && esp_timer_get_time() - start < 10000000) {
          char buffer[2048];
          int n = esp_http_client_read(client, buffer, sizeof(buffer));
          if (n <= 0) {
            ok = false;
            break;
          }
          bytes += n;
          for (int i = 0; i < n; ++i) {
            uint8_t value = static_cast<uint8_t>(buffer[i]);
            if (previous == 0xff && value == 0xd8)
              in_frame = true;
            if (in_frame && previous == 0xff && value == 0xd9) {
              ++frames;
              in_frame = false;
            }
            previous = value;
          }
        }
        int64_t elapsed = esp_timer_get_time() - start;
        if (client) {
          esp_http_client_close(client);
          esp_http_client_cleanup(client);
        }
        printf("@OPENDOT_STREAMTEST "
               "{\"ok\":%s,\"frames\":%u,\"bytes\":%u,\"elapsed_us\":%lld,"
               "\"transport\":\"on-board TCP loopback, not Wi-Fi\"}\n",
               ok ? "true" : "false", frames, bytes, elapsed);
      } else if (strcmp(line, "opendot:photo") == 0) {
        uint8_t *jpeg = nullptr;
        size_t length = 0;
        if (!capture_jpeg(&jpeg, &length))
          printf("@OPENDOT_PHOTO_ERROR\n");
        else {
          printf("@OPENDOT_PHOTO_BEGIN %zu\n", length);
          for (size_t offset = 0; offset < length; offset += 384) {
            unsigned char encoded[520] = {};
            size_t count = 0;
            size_t n = length - offset < 384 ? length - offset : 384;
            mbedtls_base64_encode(encoded, sizeof(encoded), &count,
                                  jpeg + offset, n);
            printf("@OPENDOT_PHOTO_DATA %.*s\n", static_cast<int>(count),
                   encoded);
          }
          printf("@OPENDOT_PHOTO_END\n");
          free(jpeg);
        }
      }
    } else if (used < sizeof(line) - 1)
      line[used++] = static_cast<char>(value);
  }
}
} // namespace

extern "C" void app_main() {
  factory_led.Initialize(GPIO_NUM_48);
  esp_err_t error = nvs_flash_init();
  if (error == ESP_ERR_NVS_NO_FREE_PAGES ||
      error == ESP_ERR_NVS_NEW_VERSION_FOUND) {
    ESP_ERROR_CHECK(nvs_flash_erase());
    error = nvs_flash_init();
  }
  ESP_ERROR_CHECK(error);
  camera_mutex = xSemaphoreCreateMutex();
  assert(camera_mutex);
  error = initialize_camera();
  if (error != ESP_OK)
    ESP_LOGE(kTag, "Camera initialization: %s", esp_err_to_name(error));
  // Keep the hotspot and recovery page available even if the ribbon is loose.
  start_ap();
  start_web();
  web_ready = true;
  factory_led.SetNetworkReady(ap_started.load());
  // Blue means the AP/web application is up. Purple additionally confirms a
  // real captured/encoded GC0308 frame; a missing camera must still allow blue.
  uint8_t *probe = nullptr;
  size_t probe_size = 0;
  const bool frame_ok = capture_jpeg(&probe, &probe_size);
  free(probe);
  factory_led.SetCameraReady(frame_ok);
  factory_led.SetHardwareReady(true);
  ESP_LOGI(kTag, "Factory probe: camera=%s; AP/HTTP=%s",
           frame_ok ? "PASS" : "FAIL", ap_started.load() ? "PASS" : "WAIT");
  if (xTaskCreate(serial_diagnostics, "ap_diagnostics", 8192, nullptr, 3,
                  nullptr) != pdPASS)
    ESP_LOGE(kTag, "Could not start serial diagnostics");
  ESP_LOGI(kTag, "Ready: camera=%s, %dx%d; no LCD/audio peripherals required",
           camera_ready ? "yes" : "no", kWidth, kHeight);
}
