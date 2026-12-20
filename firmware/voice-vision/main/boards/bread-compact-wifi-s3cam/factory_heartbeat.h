// SPDX-License-Identifier: MIT
#pragma once
#include <cstdint>

namespace opendot {
// 128/255 is the nearest eight-bit setting to 50% brightness.
constexpr uint8_t kFactoryBlue = 128;
constexpr int64_t kFactoryHalfPeriodUs = 1000000;
struct FactoryColor {
  uint8_t red, green, blue;
};

constexpr FactoryColor FactoryHeartbeat(bool application_ok, bool network_ok,
                                        bool camera_ok, bool manual_control,
                                        int64_t elapsed_us) {
  const bool on = application_ok && network_ok && !manual_control &&
                  elapsed_us >= 0 &&
                  (elapsed_us / kFactoryHalfPeriodUs) % 2 == 0;
  return {static_cast<uint8_t>(on && camera_ok ? 128 : 0), 0,
          static_cast<uint8_t>(on ? 128 : 0)};
}

} // namespace opendot
