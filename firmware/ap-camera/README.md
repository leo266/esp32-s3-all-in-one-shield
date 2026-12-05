# opendot AP Camera for the 3-item ESP32-S3 CAM kit

Standalone ESP-IDF 6.1.x application for the supplied ESP32-S3 N16R8 / GC0308 mainboard. No display, microphone, amplifier, speaker, router or cloud account is required.

1. Install `opendot-ap-camera.bin` as a merged image at `0x0`, then release BOOT and press RESET.
2. Join **ESP32S3 CAM**, **no password**, using a phone/tablet or Wi-Fi-equipped computer. Keep the local network when the operating system reports no Internet.
3. Type **http://192.168.4.1** into the browser address bar. The camera view starts automatically. Pause/resume, reconnect and save-photo controls are on the page.

Version: **1.0.0-apcam**. The GC0308 produces 320 × 240 RGB565 frames; the application converts them to JPEG at quality 70. Browser JavaScript requests fresh JPEGs sequentially with a short delay. The display rate depends on capture, encoding, signal and client performance; it is not a promised video frame rate. No external website resources are needed. Save photo downloads a fresh JPEG; it does not record video.

The AP is 2.4 GHz, channel 6, open authentication (no password), with up to four associated clients. Start with one active camera viewer. Its fixed local IP is 192.168.4.1/24. DHCP assigns client addresses. The application does not request or store a home Wi-Fi password.

## Hardware

| GC0308 signal | ESP32-S3 GPIO |
|---|---|
| D0 / D1 / D2 / D3 | 11 / 9 / 8 / 10 |
| D4 / D5 / D6 / D7 | 12 / 18 / 17 / 16 |
| XCLK / PCLK | 15 / 13 |
| VSYNC / HREF | 6 / 7 |
| SCCB SDA / SCL | 4 / 5 |

20 MHz XCLK, one framebuffer in Octal PSRAM, no PSRAM DMA. RGB565 is encoded as big endian, matching the supplied camera driver. The code verifies the sensor PID and frame dimensions. GPIO0, external sensor GPIOs, LCD and audio are not configured by this application. Power and flash through CH343 USB-C.

## Build and flash

Activate an ESP-IDF **6.1.x** terminal. Extract the complete source archive into a short folder. The release archive includes `components/esp32-camera` 2.1.8, `components/esp_jpeg` 1.3.1 and their licenses. Those folders are included in the source ZIP; the small review directory on GitHub uses the separate dependency notes in `THIRD_PARTY_NOTICES.md`.

```powershell
.\build.cmd
.\flash.cmd COM9
```

Use the actual serial port. `build.ps1` produces the merged BIN at the project root. The standard ESP-IDF `idf.py build`, `idf.py -p COM9 flash` workflow is also available. ESP-IDF and its compiler are installed separately. Flashing this merged image replaces the current application and can overwrite saved settings from another firmware; it does not preserve the XiaoZhi assistant configuration.

## Source map and diagnostics

- `main/main.cc`: GC0308 initialization, JPEG capture, SoftAP/DHCP, HTTP handlers and support diagnostics.
- `main/index.html`: fully local English UI; no CDN, framework or Internet dependency.
- `sdkconfig.defaults`: S3, 16 MB flash, 8 MB Octal PSRAM and camera settings.
- `partitions.csv`: NVS, PHY and a factory application. No OTA downloader is included.
- `tools/idf_common.ps1`: checked ESP-IDF environment discovery for Windows scripts.

HTTP GET `/` serves the UI; `/status` reports camera readiness and counters; `/capture` returns a fresh JPEG with no-store cache headers. A failed camera capture returns HTTP 503 and the UI retries. A disconnected client does not retain a camera framebuffer. Browser object URLs are released when replaced or the page closes. If camera initialization fails, the AP and recovery instructions remain available.

CH343 diagnostics at 115200 baud accept newline-terminated `opendot:status` and `opendot:photo`. Photos are base64-framed for factory/support inspection. Diagnostic capture uses the same mutex-protected framebuffer and JPEG conversion as HTTP, but a serial photo alone does not validate a wireless browser session. These commands are not needed for normal customer use.

The application code is Apache-2.0; third-party files retain their own notices. Physical acceptance and browser/Wi-Fi test scope are recorded in the published tutorial's validation page.
