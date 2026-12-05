idf_component_register(SRCS "main.cc"
    INCLUDE_DIRS "."
    REQUIRES esp_wifi esp_netif esp_event esp_http_server esp_timer esp_psram nvs_flash
             esp32-camera esp_driver_uart mbedtls esp_app_format
    EMBED_FILES "index.html")
