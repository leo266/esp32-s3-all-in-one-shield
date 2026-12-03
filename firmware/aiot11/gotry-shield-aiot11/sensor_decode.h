#pragma once
#include <cstddef>
#include <cstdint>

// Pure decoding helpers, also exercised by the host tests.
namespace aiot {
constexpr bool DecodeDht11(const uint16_t* high_us, size_t count, float& temperature,
                           float& humidity) {
    if (count != 40)
        return false;
    uint8_t data[5] = {};
    for (size_t i = 0; i < 40; ++i) {
        if (high_us[i] < 15 || high_us[i] > 100)
            return false;
        data[i / 8] = (data[i / 8] << 1) | (high_us[i] > 50);
    }
    if (static_cast<uint8_t>(data[0] + data[1] + data[2] + data[3]) != data[4])
        return false;
    humidity = data[0] + data[1] * 0.1f;
    temperature = (data[2] & 0x7f) + data[3] * 0.1f;
    if (data[2] & 0x80)
        temperature = -temperature;
    return humidity >= 0 && humidity <= 100 && temperature >= -20 && temperature <= 80;
}
constexpr bool EchoToCm(int64_t pulse_us, float& cm) {
    cm = static_cast<float>(pulse_us) * 0.0343f / 2.0f;
    return pulse_us > 0 && cm >= 2.0f && cm <= 400.0f;
}
constexpr uint8_t LimitChannel(int channel) { return static_cast<uint8_t>(channel * 64 / 255); }
}  // namespace aiot
