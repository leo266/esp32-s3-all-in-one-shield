# Firmware and complete source downloads

Choose the program for your kit. Each source ZIP contains the complete project, required components, license notices, build scripts and its matching prebuilt firmware.

| Kit | Current version | Firmware, merged BIN at 0x0 | Complete source |
|---|---|---|---|
| [3-item kit](kits/kit3/firmware.md) | 1.4.0-apcam | {download}`opendot-ap-camera.bin <_static/downloads/opendot-ap-camera.bin>` | [ESP32S3_AP_Camera_v1.4.0.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_AP_Camera_v1.4.0.zip) |
| [4-item kit](kits/kit4/firmware.md) | 1.1.0 | {download}`camera-live-preview.bin <_static/downloads/camera-live-preview.bin>` | [ESP32S3_Camera_Live_Preview_v1.1.0.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_Camera_Live_Preview_v1.1.0.zip) |
| [7-item kit](kits/kit7/firmware.md) | 2.5.4-factory | {download}`xiaozhi-peripheral-control.bin <_static/downloads/xiaozhi-peripheral-control.bin>` | [ESP32S3_Xiaozhi_MCP_Control_v2.5.4-factory.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_Xiaozhi_MCP_Control_v2.5.4-factory.zip) |
| [11-item kit — Project 5](kits/kit11/firmware.md) | 2.5.3-aiot11.5 | {download}`opendot-aiot11-project5.bin <_static/downloads/opendot-aiot11-project5.bin>` | [ESP32S3_AIoT11_Five_Project_Source_v2.5.3-aiot11.5.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_AIoT11_Five_Project_Source_v2.5.3-aiot11.5.zip) |

## Download all four complete source projects

[ESP32S3_Four_Kits_Final_Source_v1.6.0.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_Four_Kits_Final_Source_v1.6.0.zip)

The combined ZIP contains the four individual source archives listed above. Extract the selected project completely, then follow that kit’s Step 4 to build it with ESP-IDF 6.1.x. Flash each merged BIN at **0x0** using the online or offline steps in its tutorial.

## Optional 11-item learning projects

The integrated factory application is Project 5. The separate Project 1–4 firmware remains version **2.5.3-aiot11.4**. Their source is included in the current five-project archive. Choose the matching wiring and firmware in [11-item Step 3](kits/kit11/functions.md) and [Step 4](kits/kit11/firmware.md).

## Check the startup light

After Wi-Fi is ready, the onboard RGB slowly blinks **blue** if no usable camera is detected, or **purple** after the camera captures a valid frame. Both colors use **50% brightness**, **1 second on / 1 second off**.

After the camera captures a valid frame and sends it to the LCD, the onboard RGB slowly blinks **blue** at **50% brightness**, **1 second on / 1 second off**. This application does not need Wi-Fi.

The onboard RGB and the strip’s first pixel share GPIO48 and blink together. Your first RGB strip command takes priority and stops the status blink until the next restart.

## Check file integrity

{download}`SHA256SUMS.txt <_static/downloads/SHA256SUMS.txt>` lists the firmware and source archive checksums for this release. The online installer checks the selected firmware’s byte length and SHA-256 before writing.

[Open the opendot online installer](https://leo266.github.io/opendot-web-flasher/).
