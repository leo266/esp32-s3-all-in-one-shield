// SPDX-License-Identifier: MIT
#pragma once
#include "driver/gpio.h"
#include "esp_check.h"
#include "esp_log.h"
#include "esp_timer.h"
#include "factory_heartbeat.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "led_strip.h"
#include <atomic>
#include <cstdlib>
#include <mutex>

// One owner per GPIO. The 11-item application borrows its existing eight-pixel
// driver and mutex; it must never create a second RMT device on GPIO48.
// Objects live for the application lifetime. No work runs in an ISR/timer task.
class FactoryStatusLed {
public:
  void Initialize(gpio_num_t gpio) {
    led_strip_config_t cfg = {};
    cfg.strip_gpio_num = gpio;
    cfg.max_leds = 1;
    cfg.led_model = LED_MODEL_WS2812;
    cfg.color_component_format = LED_STRIP_COLOR_COMPONENT_FMT_GRB;
    led_strip_rmt_config_t rmt = {};
    rmt.resolution_hz = 10000000;
    ESP_ERROR_CHECK(led_strip_new_rmt_device(&cfg, &rmt, &strip_));
    ESP_ERROR_CHECK(led_strip_clear(strip_));
    StartWorker();
  }

  void Attach(led_strip_handle_t strip, std::mutex *mutex) {
    strip_ = strip;
    mutex_ = mutex;
    StartWorker();
  }

  void SetHardwareReady(bool ok) { hardware_ok_.store(ok); }
  void SetNetworkReady(bool ok) { network_ok_.store(ok); }
  void SetCameraReady(bool ok) { camera_ok_.store(ok); }

  // Caller already holds the borrowed strip mutex. On this physical board,
  // onboard RGB mirrors external strip pixel zero, so MCP gets priority.
  void SuspendLocked() {
    if (!manual_control_.exchange(true)) {
      // Remove the temporary factory color before a single-pixel MCP command.
      // The caller refreshes the same strip after applying its requested color.
      ESP_ERROR_CHECK(led_strip_set_pixel(strip_, 0, 0, 0, 0));
      ESP_LOGI("FactoryStatus",
               "MCP/strip control: heartbeat suspended until restart");
    }
  }

  void SetManualColor(uint8_t r, uint8_t g, uint8_t b) {
    std::lock_guard<std::mutex> guard(*mutex_);
    manual_control_.store(true);
    ESP_ERROR_CHECK(led_strip_set_pixel(strip_, 0, r, g, b));
    ESP_ERROR_CHECK(led_strip_refresh(strip_));
  }

  void ClearManualColor() {
    std::lock_guard<std::mutex> guard(*mutex_);
    manual_control_.store(false);
    last_blue_ = -1;
  }

private:
  led_strip_handle_t strip_ = nullptr;
  std::mutex own_mutex_;
  std::mutex *mutex_ = &own_mutex_;
  std::atomic<bool> hardware_ok_{false}, network_ok_{false}, camera_ok_{false},
      manual_control_{false};
  int last_blue_ = -1;
  int last_red_ = -1;
  bool was_camera_ok_ = false;
  bool was_ready_ = false;
  int64_t ready_since_us_ = 0;

  void StartWorker() {
    if (!strip_ ||
        xTaskCreate(Worker, "factory-led", 3072, this, 1, nullptr) != pdPASS)
      abort();
  }

  static void Worker(void *arg) {
    auto *self = static_cast<FactoryStatusLed *>(arg);
    for (;;) {
      self->Tick();
      vTaskDelay(pdMS_TO_TICKS(100));
    }
  }

  void Tick() {
    std::lock_guard<std::mutex> guard(*mutex_);
    if (manual_control_.load()) {
      last_blue_ = -1;
      return;
    }
    const bool ready = hardware_ok_.load() && network_ok_.load();
    const int64_t now = esp_timer_get_time();
    const bool camera_ok = camera_ok_.load();
    if (ready != was_ready_ || (ready && camera_ok != was_camera_ok_)) {
      was_ready_ = ready;
      was_camera_ok_ = camera_ok;
      ready_since_us_ = now;
      ESP_LOGI("FactoryStatus",
               "%s: %s R=%d G=0 B=128/255, 1000 ms on / 1000 ms off",
               ready ? "READY" : "NOT READY", camera_ok ? "PURPLE" : "BLUE",
               camera_ok ? 128 : 0);
    }
    const auto color = opendot::FactoryHeartbeat(ready, true, camera_ok, false,
                                                 now - ready_since_us_);
    if (color.blue != last_blue_ || color.red != last_red_) {
      ESP_ERROR_CHECK(
          led_strip_set_pixel(strip_, 0, color.red, color.green, color.blue));
      ESP_ERROR_CHECK(led_strip_refresh(strip_));
      last_blue_ = color.blue;
      last_red_ = color.red;
    }
  }
};
