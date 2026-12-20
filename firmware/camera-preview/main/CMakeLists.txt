idf_component_register(
    SRCS "main.cc"
    INCLUDE_DIRS "."
    REQUIRES esp_lcd esp_driver_gpio esp_driver_spi esp_timer esp32-camera led_strip
)
