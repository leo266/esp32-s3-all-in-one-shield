// SPDX-License-Identifier: MIT
#pragma once
#include "esp_camera.h"
#include "esp_log.h"

// Do not retain a framebuffer or use the cloud/vision path during the factory
// startup probe. Missing/incorrect sensors must not produce a pass indication.
inline bool FactoryCameraProbe() {
  auto *sensor = esp_camera_sensor_get();
  if (!sensor || sensor->id.PID != GC0308_PID) {
    ESP_LOGI("FactoryStatus",
             "GC0308 unavailable: use BLUE after Wi-Fi is ready");
    return false;
  }
  camera_fb_t *frame = esp_camera_fb_get();
  const bool valid = frame && frame->buf && frame->len > 0 &&
                     frame->width == 640 && frame->height == 480 &&
                     frame->format == PIXFORMAT_RGB565 &&
                     frame->len >= 640U * 480U * 2U;
  if (frame)
    esp_camera_fb_return(frame);
  ESP_LOGI("FactoryStatus", "GC0308 startup frame: %s",
           valid ? "PASS" : "FAIL");
  return valid;
}
