# Offline flashing and source compilation

For the normal customer installation, start with [opendot Web Flasher](web-flash.md). The methods below are alternatives for offline recovery and development.

First choose the correct application in [Downloads](../downloads.md). Flashing replaces the running application. If changing flash layouts, old settings may be lost or invalid; record any settings you need before proceeding. Never flash an unknown board's NVS dump.

## Flash a merged BIN without compiling

1. Disconnect power and check the kit's wiring. Remove the TF card.
2. Download the matching merged `.bin` and its SHA-256 manifest. On Windows, compare `Get-FileHash .\filename.bin -Algorithm SHA256` with the published value.
3. Install the official [Espressif Flash Download Tool](https://www.espressif.com/en/support/download/other-tools).
4. Select **ESP32-S3**, **Develop**, **UART**. Use the CH343 USB-C port and select its actual COM port.
5. Add only the merged BIN, enable its checkbox and set its address to **0x0**. Keep **DoNotChgBin** enabled to preserve the image's flash-header settings. The target board has 16 MB Flash.
6. Use 460800 baud initially. If the connection is unreliable, reduce the rate.
7. If auto-download fails, hold BOOT, press/release RESET, then release BOOT. Click START.
8. Wait for successful write verification, then press RESET with BOOT released.

Do not select both a merged BIN and its individual partition images in the same operation.

## Command-line alternative

With Python and [esptool v5](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/esptool/basic-commands.html):

```powershell
python -m pip install "esptool>=5,<6"
python -m esptool --chip esp32s3 --port COM9 --baud 460800 write-flash 0x0 camera-live-preview.bin
```

Replace both COM9 and the filename for your selected download. This command writes firmware only; it does not build source.

## Compile and flash the project

Install ESP-IDF **6.1.x** and open its activated terminal. Extract the entire source package into a short path, then run `build.cmd` or `flash.cmd COM9`. Standard `idf.py` operations also work after the board variant is selected by the supplied build script. Do not manually edit generated build files.

The preview image's app begins at 0x10000. The XiaoZhi layout uses app 0x20000, OTA metadata 0xd000 and assets 0x800000. These are different layouts. The merged image already includes the correct layout, bootloader and resources.

## What to check after reset

| Application | Expected result |
|---|---|
| Live preview | Moving camera image; optional serial reports at 115200 |
| XiaoZhi GC0308, 7-item | Wi-Fi setup or standby, English prompts, Hi ESP wake |
| AIoT 11-item | Wi-Fi setup or standby, all device MCP tools after activation; application UART console is disabled because GPIO43 is the ultrasonic trigger |

Closing a monitor before flashing avoids port-busy errors. The 11-item firmware intentionally produces no application serial logs; this is not evidence that flashing failed. Use the screen and actual MCP responses.
