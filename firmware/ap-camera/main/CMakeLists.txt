idf_component_register(SRCS "main.cc"
    INCLUDE_DIRS "."
    REQUIRES esp_wifi esp_netif esp_event esp_http_server esp_http_client esp_timer esp_psram nvs_flash
             esp32-camera esp_new_jpeg esp_driver_uart esp_driver_gpio mbedtls esp_app_format led_strip
    EMBED_FILES "index.html")
