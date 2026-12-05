#pragma once
#include <cstdio>
#include <mutex>
#include <string>
#include "config.h"
#include "driver/gpio.h"
#include "esp_rom_sys.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "freertos/task.h"
#include "led_strip.h"
#include "mcp_server.h"
#include "pin_safety.h"
#include "sensor_decode.h"

// Sensor timing runs in its own task. Tools only read bounded, cached snapshots.
class AiotPeripherals {
    struct Sample {
        float temperature = 0, humidity = 0, cm = 0;
        int64_t dht_at = 0, echo_at = 0;
        bool dht_ok = false, echo_ok = false;
        bool trigger_high = false;
        bool echo_initial_high = false, echo_final_high = false;
        unsigned echo_edges = 0;
        bool echo_rise_seen = false;
        int dht_edges = 0;
        int64_t echo_pulse_us = 0;
        unsigned dht_pass = 0, dht_fail = 0, echo_pass = 0, echo_fail = 0;
    } sample_;
    portMUX_TYPE mux_ = portMUX_INITIALIZER_UNLOCKED;
    led_strip_handle_t strip_ = nullptr;
    std::mutex strip_mutex_;
    SemaphoreHandle_t echo_done_ = nullptr;
    volatile bool dht_capture_ = false;
    volatile int edge_count_ = 0;
    volatile int64_t edge_at_[90] = {};
    volatile int64_t echo_start_ = 0, echo_width_ = 0;
    volatile bool echo_active_ = false;
    volatile unsigned echo_edges_ = 0;

    static void IRAM_ATTR DhtEdge(void* arg);
#if AIOT_HAS_ULTRASONIC
    static void IRAM_ATTR EchoEdge(void* arg);
#endif
    void ReadDht() {
        gpio_intr_disable(AIOT_DHT_GPIO);
        gpio_set_level(AIOT_DHT_GPIO, 0);
        vTaskDelay(pdMS_TO_TICKS(20));
        edge_count_ = 0;
        dht_capture_ = true;
        gpio_intr_enable(AIOT_DHT_GPIO);
        gpio_set_level(AIOT_DHT_GPIO, 1);  // open drain release; pull-up is to 3.3 V
        vTaskDelay(pdMS_TO_TICKS(10));
        gpio_intr_disable(AIOT_DHT_GPIO);
        dht_capture_ = false;
        // Edges: release rise, response fall/rise/fall, then 40 data rise/fall pairs.
        uint16_t highs[40] = {};
        bool found = false;
        const int count = edge_count_;
        for (int i = 0; i + 82 < count; ++i) {
            const int64_t low = edge_at_[i + 1] - edge_at_[i];
            const int64_t high = edge_at_[i + 2] - edge_at_[i + 1];
            if (low < 60 || low > 110 || high < 60 || high > 110)
                continue;
            bool valid = true;
            for (int bit = 0; bit < 40; ++bit) {
                const int base = i + 2 + bit * 2;
                const int64_t bit_low = edge_at_[base + 1] - edge_at_[base];
                const int64_t bit_high = edge_at_[base + 2] - edge_at_[base + 1];
                if (bit_low < 30 || bit_low > 90) {
                    valid = false;
                    break;
                }
                highs[bit] = static_cast<uint16_t>(bit_high);
            }
            if (valid) {
                found = true;
                break;
            }
        }
        float t = 0, h = 0;
        const bool ok = found && aiot::DecodeDht11(highs, 40, t, h);
        portENTER_CRITICAL(&mux_);
        sample_.dht_ok = ok;
        sample_.dht_edges = count;
        if (ok)
            ++sample_.dht_pass;
        else
            ++sample_.dht_fail;
        if (ok) {
            sample_.temperature = t;
            sample_.humidity = h;
            sample_.dht_at = esp_timer_get_time();
        }
        portEXIT_CRITICAL(&mux_);
    }
#if AIOT_HAS_ULTRASONIC
    void ReadEcho() {
        echo_active_ = false;
        xSemaphoreTake(echo_done_, 0);
        echo_start_ = 0;
        echo_width_ = 0;
        echo_edges_ = 0;
        const bool echo_initial_high = gpio_get_level(AIOT_ECHO_GPIO) != 0;
        echo_active_ = true;
        // GPIO48 belongs exclusively to TRIG in this firmware profile.
        gpio_set_level(AIOT_TRIG_GPIO, 1);
        esp_rom_delay_us(10);
        const bool trigger_high = gpio_get_level(AIOT_TRIG_GPIO) != 0;
        esp_rom_delay_us(20);
        gpio_set_level(AIOT_TRIG_GPIO, 0);
        // Capture a typical no-target timeout pulse as well as valid distances;
        // EchoToCm still rejects readings outside the supported 2-400 cm range.
        const bool received =
            trigger_high && xSemaphoreTake(echo_done_, pdMS_TO_TICKS(50)) == pdTRUE;
        echo_active_ = false;
        const bool echo_final_high = gpio_get_level(AIOT_ECHO_GPIO) != 0;
        float cm = 0;
        const bool ok = received && aiot::EchoToCm(echo_width_, cm);
        portENTER_CRITICAL(&mux_);
        sample_.echo_ok = ok;
        sample_.trigger_high = trigger_high;
        sample_.echo_initial_high = echo_initial_high;
        sample_.echo_final_high = echo_final_high;
        sample_.echo_edges = echo_edges_;
        sample_.echo_rise_seen = echo_start_ > 0;
        sample_.echo_pulse_us = echo_width_;
        if (ok)
            ++sample_.echo_pass;
        else
            ++sample_.echo_fail;
        if (ok) {
            sample_.cm = cm;
            sample_.echo_at = esp_timer_get_time();
        }
        portEXIT_CRITICAL(&mux_);
    }
#endif
#if AIOT_HAS_DHT || AIOT_HAS_ULTRASONIC
    static void Worker(void* arg) {
        auto* self = static_cast<AiotPeripherals*>(arg);
        vTaskDelay(pdMS_TO_TICKS(2000));  // sensor power-up interval
#if AIOT_HAS_DHT
        int64_t last_dht = 0;
#endif
        for (;;) {
#if AIOT_HAS_DHT
            if (esp_timer_get_time() - last_dht >= 3000000) {
                self->ReadDht();
                last_dht = esp_timer_get_time();
            }
#endif
#if AIOT_HAS_ULTRASONIC
            self->ReadEcho();
#endif
            vTaskDelay(pdMS_TO_TICKS(250));
        }
    }
#endif
    Sample Snapshot() {
        portENTER_CRITICAL(&mux_);
        auto s = sample_;
        portEXIT_CRITICAL(&mux_);
        return s;
    }
    ToolResult Sensor(bool dht) {
        const auto s = Snapshot();
        const int64_t now = esp_timer_get_time();
        char out[200];
        if (dht) {
            if (!s.dht_ok || !s.dht_at || now - s.dht_at > 6000000)
                return std::unexpected(
                    "DHT11 unavailable: check 3.3 V, GPIO3, pull-up and wiring; retry in 3 "
                    "seconds.");
            snprintf(out, sizeof(out),
                     "{\"temperature_c\":%.1f,\"humidity_percent\":%.1f,\"age_ms\":%lld}",
                     s.temperature, s.humidity, (now - s.dht_at) / 1000);
        } else {
            if (!s.echo_ok || !s.echo_at || now - s.echo_at > 1500000)
                return std::unexpected(
                    "Ultrasonic unavailable or out of 2-400 cm range; check module supply, "
                    "TRIG48/ECHO46, signal levels and target.");
            snprintf(out, sizeof(out), "{\"distance_cm\":%.1f,\"age_ms\":%lld}", s.cm,
                     (now - s.echo_at) / 1000);
        }
        return ReturnValue(std::string(out));
    }
#if AIOT_HAS_STRIP
    void SetPixel(int index, int r, int g, int b) {
        ESP_ERROR_CHECK(led_strip_set_pixel(strip_, index, aiot::LimitChannel(r),
                                            aiot::LimitChannel(g), aiot::LimitChannel(b)));
    }
#endif

public:
    std::string DiagnosticSnapshot() {
#if AIOT_HAS_DHT || AIOT_HAS_ULTRASONIC
        const auto s = Snapshot();
        const auto now = esp_timer_get_time();
#endif
#if AIOT_HAS_DHT
        const bool dht_valid = s.dht_ok && s.dht_at && now - s.dht_at <= 6000000;
#endif
#if AIOT_HAS_ULTRASONIC
        const bool echo_valid = s.echo_ok && s.echo_at && now - s.echo_at <= 1500000;
#endif
        char dht[256];
#if AIOT_HAS_ULTRASONIC
        char echo[512];
#endif
        char result[900];
#if AIOT_HAS_DHT
        if (dht_valid)
            snprintf(dht, sizeof(dht),
                     "{\"ok\":true,\"temperature_c\":%.1f,\"humidity_percent\":%.1f,\"age_ms\":%"
                     "lld,\"edges\":%d,\"pass\":%u,\"fail\":%u}",
                     s.temperature, s.humidity, (now - s.dht_at) / 1000, s.dht_edges, s.dht_pass,
                     s.dht_fail);
        else
            snprintf(dht, sizeof(dht),
                     "{\"ok\":false,\"temperature_c\":null,\"humidity_percent\":null,\"edges\":%d,"
                     "\"pass\":%u,\"fail\":%u}",
                     s.dht_edges, s.dht_pass, s.dht_fail);
#else
        snprintf(dht, sizeof(dht), "{\"available\":false}");
#endif
#if AIOT_HAS_ULTRASONIC
        snprintf(echo, sizeof(echo),
                 "{\"ok\":%s,\"distance_cm\":%s,\"trigger_high\":%s,\"pulse_us\":%lld,\"pass\":%u,"
                 "\"fail\":%u}",
                 echo_valid ? "true" : "false", "null", s.trigger_high ? "true" : "false",
                 s.echo_pulse_us, s.echo_pass, s.echo_fail);
        if (echo_valid)
            snprintf(echo, sizeof(echo),
                     "{\"ok\":true,\"distance_cm\":%.2f,\"age_ms\":%lld,\"trigger_high\":%s,"
                     "\"pulse_us\":%lld,\"pass\":%u,\"fail\":%u}",
                     s.cm, (now - s.echo_at) / 1000, s.trigger_high ? "true" : "false",
                     s.echo_pulse_us, s.echo_pass, s.echo_fail);
        std::string echo_detail(echo);
        echo_detail.pop_back();
        char edges[200];
        snprintf(edges, sizeof(edges),
                 ",\"initial_high\":%s,\"final_high\":%s,\"edges\":%u,\"rise_seen\":%s}",
                 s.echo_initial_high ? "true" : "false", s.echo_final_high ? "true" : "false",
                 s.echo_edges, s.echo_rise_seen ? "true" : "false");
        echo_detail += edges;
        snprintf(result, sizeof(result), "{\"dht\":%s,\"ultrasonic\":%s,\"strip_available\":false}",
                 dht, echo_detail.c_str());
#else
        snprintf(result, sizeof(result),
                 "{\"dht\":%s,\"ultrasonic\":{\"available\":false},\"strip_available\":%s}",
                 dht, AIOT_HAS_STRIP ? "true" : "false");
#endif
        return result;
    }
#if AIOT_HAS_STRIP
    void SetStripColor(int r, int g, int b) {
        std::lock_guard<std::mutex> lock(strip_mutex_);
        for (int i = 0; i < 8; ++i)
            SetPixel(i, r, g, b);
        ESP_ERROR_CHECK(led_strip_refresh(strip_));
    }
    void SetStripPixel(int index, int r, int g, int b) {
        std::lock_guard<std::mutex> lock(strip_mutex_);
        SetPixel(index, r, g, b);
        ESP_ERROR_CHECK(led_strip_refresh(strip_));
    }
    void StripOff() {
        std::lock_guard<std::mutex> lock(strip_mutex_);
        ESP_ERROR_CHECK(led_strip_clear(strip_));
    }
#endif
    void Initialize() {
#if AIOT_HAS_ULTRASONIC
        echo_done_ = xSemaphoreCreateBinary();
        if (!echo_done_)
            abort();
#endif
#if AIOT_HAS_DHT
        gpio_config_t dht = {};
        dht.pin_bit_mask = 1ULL << AIOT_DHT_GPIO;
        dht.mode = GPIO_MODE_INPUT_OUTPUT_OD;
        dht.pull_up_en = GPIO_PULLUP_ENABLE;
        dht.intr_type = GPIO_INTR_ANYEDGE;
        ESP_ERROR_CHECK(gpio_config(&dht));
        gpio_set_level(AIOT_DHT_GPIO, 1);
#endif
#if AIOT_HAS_ULTRASONIC
        gpio_config_t echo = {};
        echo.pin_bit_mask = 1ULL << AIOT_ECHO_GPIO;
        echo.mode = GPIO_MODE_INPUT;
        echo.intr_type = GPIO_INTR_ANYEDGE;
        ESP_ERROR_CHECK(gpio_config(&echo));
        gpio_config_t trig = {};
        trig.pin_bit_mask = 1ULL << AIOT_TRIG_GPIO;
        trig.mode = GPIO_MODE_INPUT_OUTPUT;
        gpio_set_level(AIOT_TRIG_GPIO, 0);
        ESP_ERROR_CHECK(gpio_config(&trig));
        gpio_set_level(AIOT_TRIG_GPIO, 0);
#endif
#if AIOT_HAS_DHT || AIOT_HAS_ULTRASONIC
        const esp_err_t isr = gpio_install_isr_service(0);
        if (isr != ESP_OK && isr != ESP_ERR_INVALID_STATE)
            ESP_ERROR_CHECK(isr);
#if AIOT_HAS_DHT
        ESP_ERROR_CHECK(gpio_isr_handler_add(AIOT_DHT_GPIO, DhtEdge, this));
        gpio_intr_disable(AIOT_DHT_GPIO);
#endif
#if AIOT_HAS_ULTRASONIC
        ESP_ERROR_CHECK(gpio_isr_handler_add(AIOT_ECHO_GPIO, EchoEdge, this));
#endif
#endif
#if AIOT_HAS_STRIP
        led_strip_config_t led = {};
        led.strip_gpio_num = AIOT_STRIP_GPIO;
        led.max_leds = 8;
        led.led_model = LED_MODEL_WS2812;
        led.color_component_format = LED_STRIP_COLOR_COMPONENT_FMT_GRB;
        led_strip_rmt_config_t rmt = {};
        rmt.resolution_hz = 10000000;
        rmt.flags.with_dma = true;
        ESP_ERROR_CHECK(led_strip_new_rmt_device(&led, &rmt, &strip_));
        ESP_ERROR_CHECK(led_strip_clear(strip_));
#endif
#if AIOT_HAS_DHT || AIOT_HAS_ULTRASONIC
        if (xTaskCreatePinnedToCore(Worker, "aiot-sensors", 4096, this, 4, nullptr,
                                    xPortGetCoreID()) != pdPASS)
            abort();
#endif
#if AIOT_HAS_DHT || AIOT_HAS_ULTRASONIC || AIOT_HAS_STRIP
        auto& m = McpServer::GetInstance();
#endif
#if AIOT_HAS_DHT
        m.AddTool("self.environment.read",
                  "Read real DHT11 temperature in Celsius and relative humidity with sample age. "
                  "Report errors honestly.",
                  PropertyList(),
                  [this](const PropertyList&) -> ToolResult { return Sensor(true); });
#endif
#if AIOT_HAS_ULTRASONIC
        m.AddTool("self.ultrasonic.read_distance",
                  "Read real HC-SR04 distance in cm (2-400), with sample age. An error is not a "
                  "zero distance.",
                  PropertyList(),
                  [this](const PropertyList&) -> ToolResult { return Sensor(false); });
#endif
#if AIOT_HAS_STRIP
        auto colors = PropertyList({Property("red", kPropertyTypeInteger, 0, 255),
                                    Property("green", kPropertyTypeInteger, 0, 255),
                                    Property("blue", kPropertyTypeInteger, 0, 255)});
        m.AddTool("self.strip.set_color",
                  "Set all 8 external WS2812 LEDs. RGB 0-255 is scaled to a 25 percent maximum for "
                  "power.",
                  colors, [this](const PropertyList& p) -> ReturnValue {
                      SetStripColor(p["red"].value<int>(), p["green"].value<int>(),
                                    p["blue"].value<int>());
                      return true;
                  });
        m.AddTool("self.strip.set_pixel",
                  "Set one external LED, index 0-7. Other LEDs keep their color. RGB maximum is "
                  "power-limited.",
                  PropertyList({Property("index", kPropertyTypeInteger, 0, 7),
                                Property("red", kPropertyTypeInteger, 0, 255),
                                Property("green", kPropertyTypeInteger, 0, 255),
                                Property("blue", kPropertyTypeInteger, 0, 255)}),
                  [this](const PropertyList& p) -> ReturnValue {
                      SetStripPixel(p["index"].value<int>(), p["red"].value<int>(),
                                    p["green"].value<int>(), p["blue"].value<int>());
                      return true;
                  });
        m.AddTool("self.strip.off", "Turn off all 8 LEDs.", PropertyList(),
                  [this](const PropertyList&) -> ReturnValue {
                      StripOff();
                      return true;
                  });
#endif
    }
};
