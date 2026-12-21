#include <algorithm>
#include <cstdint>
#include <cstring>

#include "driver/gpio.h"
#include "driver/spi_master.h"
#include "esp_camera.h"
#include "esp_err.h"
#include "esp_heap_caps.h"
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_ops.h"
#include "esp_lcd_panel_vendor.h"
#include "esp_log.h"
#include "esp_timer.h"
#include "factory_status_led.h"
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "freertos/task.h"

namespace {

constexpr char kTag[] = "CameraPreview";
FactoryStatusLed factory_led;

constexpr int kDisplayWidth = 240;
constexpr int kDisplayHeight = 240;
constexpr int kDisplayGapY = 80;
constexpr int kStripLines = 20;

constexpr gpio_num_t kTftMosi = GPIO_NUM_20;
constexpr gpio_num_t kTftClock = GPIO_NUM_19;
constexpr gpio_num_t kTftChipSelect = GPIO_NUM_45;
constexpr gpio_num_t kTftDataCommand = GPIO_NUM_47;
constexpr gpio_num_t kTftReset = GPIO_NUM_21;
constexpr gpio_num_t kTftBacklight = GPIO_NUM_38;
constexpr gpio_num_t kBootButton = GPIO_NUM_0;

constexpr gpio_num_t kCameraD0 = GPIO_NUM_11;
constexpr gpio_num_t kCameraD1 = GPIO_NUM_9;
constexpr gpio_num_t kCameraD2 = GPIO_NUM_8;
constexpr gpio_num_t kCameraD3 = GPIO_NUM_10;
constexpr gpio_num_t kCameraD4 = GPIO_NUM_12;
constexpr gpio_num_t kCameraD5 = GPIO_NUM_18;
constexpr gpio_num_t kCameraD6 = GPIO_NUM_17;
constexpr gpio_num_t kCameraD7 = GPIO_NUM_16;
constexpr gpio_num_t kCameraXclk = GPIO_NUM_15;
constexpr gpio_num_t kCameraPclk = GPIO_NUM_13;
constexpr gpio_num_t kCameraVsync = GPIO_NUM_6;
constexpr gpio_num_t kCameraHref = GPIO_NUM_7;
constexpr gpio_num_t kCameraScl = GPIO_NUM_5;
constexpr gpio_num_t kCameraSda = GPIO_NUM_4;

SemaphoreHandle_t s_lcd_transfer_done = nullptr;
esp_lcd_panel_handle_t s_panel = nullptr;
uint16_t *s_strip_buffer = nullptr;
bool s_swap_color_bytes = false;

bool IRAM_ATTR OnLcdColorTransferDone(esp_lcd_panel_io_handle_t,
                                      esp_lcd_panel_io_event_data_t *, void *) {
  BaseType_t task_woken = pdFALSE;
  xSemaphoreGiveFromISR(s_lcd_transfer_done, &task_woken);
  return task_woken == pdTRUE;
}

void InitializeBacklight() {
  gpio_config_t config = {};
  config.pin_bit_mask = 1ULL << kTftBacklight;
  config.mode = GPIO_MODE_OUTPUT;
  ESP_ERROR_CHECK(gpio_config(&config));
  ESP_ERROR_CHECK(gpio_set_level(kTftBacklight, 0));
}

void SetBacklight(bool enabled) {
  ESP_ERROR_CHECK(gpio_set_level(kTftBacklight, enabled ? 1 : 0));
}

void ConfigureBootButton() {
  gpio_config_t config = {};
  config.pin_bit_mask = 1ULL << kBootButton;
  config.mode = GPIO_MODE_INPUT;
  config.pull_up_en = GPIO_PULLUP_ENABLE;
  ESP_ERROR_CHECK(gpio_config(&config));
}

esp_err_t SendStrip(int y, int lines) {
  xSemaphoreTake(s_lcd_transfer_done, 0);
  esp_err_t result = esp_lcd_panel_draw_bitmap(s_panel, 0, y, kDisplayWidth,
                                               y + lines, s_strip_buffer);
  if (result != ESP_OK) {
    return result;
  }
  if (xSemaphoreTake(s_lcd_transfer_done, pdMS_TO_TICKS(1000)) != pdTRUE) {
    ESP_LOGE(kTag, "LCD transfer timed out at row %d", y);
    return ESP_ERR_TIMEOUT;
  }
  return ESP_OK;
}

void InitializeDisplay() {
  InitializeBacklight();

  s_lcd_transfer_done = xSemaphoreCreateBinary();
  if (s_lcd_transfer_done == nullptr) {
    ESP_LOGE(kTag, "Failed to create LCD transfer semaphore");
    abort();
  }

  spi_bus_config_t bus_config = {};
  bus_config.mosi_io_num = kTftMosi;
  bus_config.miso_io_num = GPIO_NUM_NC;
  bus_config.sclk_io_num = kTftClock;
  bus_config.quadwp_io_num = GPIO_NUM_NC;
  bus_config.quadhd_io_num = GPIO_NUM_NC;
  bus_config.max_transfer_sz =
      kDisplayWidth * kStripLines * sizeof(uint16_t) + 8;
  ESP_ERROR_CHECK(spi_bus_initialize(SPI3_HOST, &bus_config, SPI_DMA_CH_AUTO));

  esp_lcd_panel_io_spi_config_t io_config = {};
  io_config.cs_gpio_num = kTftChipSelect;
  io_config.dc_gpio_num = kTftDataCommand;
  io_config.spi_mode = 0;
  io_config.pclk_hz = 40 * 1000 * 1000;
  io_config.trans_queue_depth = 1;
  io_config.on_color_trans_done = OnLcdColorTransferDone;
  io_config.lcd_cmd_bits = 8;
  io_config.lcd_param_bits = 8;

  esp_lcd_panel_io_handle_t panel_io = nullptr;
  ESP_ERROR_CHECK(esp_lcd_new_panel_io_spi(SPI3_HOST, &io_config, &panel_io));

  esp_lcd_panel_dev_config_t panel_config = {};
  panel_config.reset_gpio_num = kTftReset;
  panel_config.rgb_ele_order = LCD_RGB_ELEMENT_ORDER_RGB;
  panel_config.bits_per_pixel = 16;
  ESP_ERROR_CHECK(esp_lcd_new_panel_st7789(panel_io, &panel_config, &s_panel));
  ESP_ERROR_CHECK(esp_lcd_panel_reset(s_panel));
  ESP_ERROR_CHECK(esp_lcd_panel_init(s_panel));
  ESP_ERROR_CHECK(esp_lcd_panel_invert_color(s_panel, true));
  ESP_ERROR_CHECK(esp_lcd_panel_swap_xy(s_panel, false));
  ESP_ERROR_CHECK(esp_lcd_panel_mirror(s_panel, true, true));
  ESP_ERROR_CHECK(esp_lcd_panel_set_gap(s_panel, 0, kDisplayGapY));

  s_strip_buffer = static_cast<uint16_t *>(
      heap_caps_malloc(kDisplayWidth * kStripLines * sizeof(uint16_t),
                       MALLOC_CAP_DMA | MALLOC_CAP_INTERNAL));
  if (s_strip_buffer == nullptr) {
    ESP_LOGE(kTag, "Failed to allocate LCD DMA strip buffer");
    abort();
  }

  std::memset(s_strip_buffer, 0,
              kDisplayWidth * kStripLines * sizeof(uint16_t));
  for (int y = 0; y < kDisplayHeight; y += kStripLines) {
    ESP_ERROR_CHECK(SendStrip(y, std::min(kStripLines, kDisplayHeight - y)));
  }

  esp_err_t display_on_result = esp_lcd_panel_disp_on_off(s_panel, true);
  if (display_on_result != ESP_OK &&
      display_on_result != ESP_ERR_NOT_SUPPORTED) {
    ESP_ERROR_CHECK(display_on_result);
  }
  SetBacklight(true);
  ESP_LOGI(kTag, "ST7789 ready: 240x240, rotation=180, y_gap=%d", kDisplayGapY);
}

bool InitializeCamera() {
  camera_config_t config = {};
  config.pin_d0 = kCameraD0;
  config.pin_d1 = kCameraD1;
  config.pin_d2 = kCameraD2;
  config.pin_d3 = kCameraD3;
  config.pin_d4 = kCameraD4;
  config.pin_d5 = kCameraD5;
  config.pin_d6 = kCameraD6;
  config.pin_d7 = kCameraD7;
  config.pin_xclk = kCameraXclk;
  config.pin_pclk = kCameraPclk;
  config.pin_vsync = kCameraVsync;
  config.pin_href = kCameraHref;
  config.pin_sccb_sda = kCameraSda;
  config.pin_sccb_scl = kCameraScl;
  config.sccb_i2c_port = 0;
  config.pin_pwdn = GPIO_NUM_NC;
  config.pin_reset = GPIO_NUM_NC;
  config.xclk_freq_hz = 20 * 1000 * 1000;
  config.ledc_timer = LEDC_TIMER_0;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.pixel_format = PIXFORMAT_RGB565;
  config.frame_size = FRAMESIZE_240X240;
  config.jpeg_quality = 12;
  config.fb_count = 2;
  config.fb_location = CAMERA_FB_IN_PSRAM;
  config.grab_mode = CAMERA_GRAB_LATEST;

  const esp_err_t result = esp_camera_init(&config);
  if (result != ESP_OK) {
    ESP_LOGW(kTag,
             "Camera unavailable: %s. Application stays running with BLUE "
             "heartbeat.",
             esp_err_to_name(result));
    return false;
  }
  sensor_t *sensor = esp_camera_sensor_get();
  if (sensor == nullptr) {
    ESP_LOGE(kTag, "Camera sensor handle is null");
    esp_camera_deinit();
    return false;
  }
  sensor->set_hmirror(sensor, 0);
  sensor->set_vflip(sensor, 0);
  ESP_LOGI(kTag, "Camera ready: PID=0x%04x, RGB565 240x240, two frame buffers",
           sensor->id.PID);
  return true;
}

bool IsUsableFrame(const camera_fb_t *frame) {
  return frame && frame->buf && frame->format == PIXFORMAT_RGB565 &&
         frame->width == kDisplayWidth && frame->height == kDisplayHeight &&
         frame->len >= static_cast<size_t>(kDisplayWidth * kDisplayHeight * 2);
}

bool DisplayFrame(const camera_fb_t *frame) {
  if (!IsUsableFrame(frame)) {
    return false;
  }

  const uint16_t *source = reinterpret_cast<const uint16_t *>(frame->buf);
  for (int y = 0; y < kDisplayHeight; y += kStripLines) {
    const int lines = std::min(kStripLines, kDisplayHeight - y);
    const size_t pixel_count = static_cast<size_t>(kDisplayWidth * lines);
    const uint16_t *source_strip =
        source + static_cast<size_t>(y * kDisplayWidth);
    if (s_swap_color_bytes) {
      for (size_t i = 0; i < pixel_count; ++i) {
        s_strip_buffer[i] = __builtin_bswap16(source_strip[i]);
      }
    } else {
      std::memcpy(s_strip_buffer, source_strip, pixel_count * sizeof(uint16_t));
    }
    if (SendStrip(y, lines) != ESP_OK) {
      return false;
    }
  }
  return true;
}

void CheckColorModeButton() {
  static bool was_pressed = false;
  static int64_t last_change_us = 0;
  const bool pressed = gpio_get_level(kBootButton) == 0;
  const int64_t now_us = esp_timer_get_time();
  if (pressed && !was_pressed && now_us - last_change_us > 300000) {
    s_swap_color_bytes = !s_swap_color_bytes;
    last_change_us = now_us;
    ESP_LOGI(kTag, "RGB565 byte swap %s",
             s_swap_color_bytes ? "enabled" : "disabled");
  }
  was_pressed = pressed;
}

} // namespace

extern "C" void app_main() {
  factory_led.Initialize(GPIO_NUM_48);
  // This offline preview has no Wi-Fi requirement.
  factory_led.SetNetworkReady(true);
  ESP_LOGI(kTag, "Requirement 02: camera live preview");
  ConfigureBootButton();
  InitializeDisplay();
  const bool camera_initialized = InitializeCamera();
  // No camera is a supported factory-test state. Application readiness is
  // independent of capture/display success; camera readiness selects the color.
  factory_led.SetHardwareReady(true);
  bool camera_frame_ready = false;

  uint32_t displayed_frames = 0;
  uint32_t capture_failures = 0;
  uint32_t display_failures = 0;
  uint32_t report_start_frames = 0;
  int64_t report_start_us = esp_timer_get_time();

  while (true) {
    CheckColorModeButton();
    if (camera_initialized) {
      camera_fb_t *frame = esp_camera_fb_get();
      camera_frame_ready = IsUsableFrame(frame);
      factory_led.SetCameraReady(camera_frame_ready);
      if (!camera_frame_ready) {
        ++capture_failures;
        ESP_LOGW(kTag, "Camera capture invalid or unavailable (%u)",
                 capture_failures);
        vTaskDelay(pdMS_TO_TICKS(10));
      } else if (DisplayFrame(frame)) {
        ++displayed_frames;
      } else {
        ++display_failures;
      }
      if (frame != nullptr) {
        esp_camera_fb_return(frame);
      }
    } else {
      // Do not call the camera driver after a failed initialization. The
      // application and status task remain alive until the next power cycle.
      vTaskDelay(pdMS_TO_TICKS(100));
    }

    const int64_t now_us = esp_timer_get_time();
    if (now_us - report_start_us >= 5000000) {
      const float seconds =
          static_cast<float>(now_us - report_start_us) / 1000000.0f;
      const float fps =
          static_cast<float>(displayed_frames - report_start_frames) / seconds;
      ESP_LOGI(kTag,
               "Live preview: %.1f FPS, frames=%u, capture_errors=%u, "
               "lcd_errors=%u, camera=%s",
               fps, displayed_frames, capture_failures, display_failures,
               camera_frame_ready ? "ready" : "unavailable");
      report_start_us = now_us;
      report_start_frames = displayed_frames;
    }
  }
}
