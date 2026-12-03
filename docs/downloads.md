# Firmware and complete source downloads

Use the files for your exact application. Every listed BIN is a **merged image at 0x0** for ESP32-S3 N16R8. Firmware packages include resources but no customer Wi-Fi or account backup. For customer installation, use [opendot Web Flasher](https://leo266.github.io/opendot-web-flasher/) and its [step-by-step guide](guides/web-flash.md). The downloads below support offline flashing and source development.

| Kit / application | Firmware | Complete standalone source |
|---|---|---|
| 4-item offline live preview, v1.0.0 | {download}`camera-live-preview.bin <_static/downloads/camera-live-preview.bin>` | [Camera preview source ZIP](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.0.0/ESP32S3_Camera_Live_Preview_v1.0.0.zip) |
| 7-item GC0308 voice and vision, v2.5.3 | {download}`xiaozhi-peripheral-control.bin <_static/downloads/xiaozhi-peripheral-control.bin>` | [GC0308 XiaoZhi source ZIP](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.0.0/ESP32S3_Xiaozhi_MCP_Control_v2.5.3.zip) |
| 11-item full peripheral MCP, v2.5.3-aiot11.1 | {download}`gotry-shield-aiot11.bin <_static/downloads/gotry-shield-aiot11.bin>` | [Complete AIoT11 source ZIP](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.0.0/ESP32S3_AIoT11_Full_Source.zip) |

Download the {download}`SHA-256 manifest <_static/downloads/SHA256SUMS.txt>`. On Windows:

```powershell
Get-FileHash .\gotry-shield-aiot11.bin -Algorithm SHA256
```

Compare the entire hash. The source packages include fixed local project dependencies; ESP-IDF 6.1.x and its compiler are installed separately. The XiaoZhi source archives are large because they include speech models, fonts and vendored components. The 11-item source is a different board variant from the 7-item source.

The 3-item kit's first lessons need no firmware download. Add the required display/audio before using their respective images.

[Validation and hardware acceptance scope](validation.md) · [All GitHub release assets](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/tag/v1.0.0)

The reusable online installer has its own [GitHub source repository](https://github.com/leo266/opendot-web-flasher). The firmware and source archives keep their existing upstream project names so they remain reproducible.
