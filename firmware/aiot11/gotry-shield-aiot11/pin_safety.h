#pragma once
#include "config.h"

namespace aiot {
constexpr int kPeripheralPins[] = {
    SERVO_GPIO,      AIOT_DHT_GPIO,
#if AIOT_HAS_ULTRASONIC
    AIOT_TRIG_GPIO,  AIOT_ECHO_GPIO,
#endif
#if AIOT_HAS_STRIP
    AIOT_STRIP_GPIO,
#endif
};
constexpr int kFixedPins[] = {
    AUDIO_I2S_MIC_GPIO_WS,
    AUDIO_I2S_MIC_GPIO_SCK,
    AUDIO_I2S_MIC_GPIO_DIN,
    AUDIO_I2S_SPK_GPIO_DOUT,
    AUDIO_I2S_SPK_GPIO_BCLK,
    AUDIO_I2S_SPK_GPIO_LRCK,
    CAMERA_PIN_D0,
    CAMERA_PIN_D1,
    CAMERA_PIN_D2,
    CAMERA_PIN_D3,
    CAMERA_PIN_D4,
    CAMERA_PIN_D5,
    CAMERA_PIN_D6,
    CAMERA_PIN_D7,
    CAMERA_PIN_XCLK,
    CAMERA_PIN_PCLK,
    CAMERA_PIN_VSYNC,
    CAMERA_PIN_HREF,
    CAMERA_PIN_SIOC,
    CAMERA_PIN_SIOD,
    DISPLAY_BACKLIGHT_PIN,
    DISPLAY_MOSI_PIN,
    DISPLAY_CLK_PIN,
    DISPLAY_DC_PIN,
    DISPLAY_RST_PIN,
    DISPLAY_CS_PIN,
    BOOT_BUTTON_GPIO,
    35,
    36,
    37,
    43,
    44,  // BOOT, PSRAM and CH343 UART
};
constexpr bool PinsAreIndependent() {
    for (unsigned i = 0; i < sizeof(kPeripheralPins) / sizeof(int); ++i) {
        for (unsigned j = i + 1; j < sizeof(kPeripheralPins) / sizeof(int); ++j)
            if (kPeripheralPins[i] == kPeripheralPins[j])
                return false;
        for (int fixed : kFixedPins)
            if (kPeripheralPins[i] == fixed)
                return false;
    }
    return true;
}
static_assert(PinsAreIndependent(),
              "AIoT peripherals overlap each other, LCD, audio, camera, PSRAM or UART");
static_assert(BOOT_BUTTON_GPIO == GPIO_NUM_0, "Both profiles must retain BOOT click-to-talk");
static_assert(AIOT_HAS_STRIP + AIOT_HAS_ULTRASONIC == 1,
              "GPIO48 must have exactly one peripheral owner per firmware");
static_assert(SERVO_GPIO != GPIO_NUM_46 && AIOT_DHT_GPIO != GPIO_NUM_46 &&
                  AIOT_TRIG_GPIO != GPIO_NUM_46 && AIOT_STRIP_GPIO != GPIO_NUM_46,
              "GPIO46 is input only; use it for ECHO, never an output");
}  // namespace aiot
