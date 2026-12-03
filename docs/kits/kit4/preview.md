# Show the camera image on the display

## What you will see

This kit's factory application continuously displays the GC0308 image on the TFT. **No Wi-Fi, phone, account or server is required.** First try the preinstalled firmware; flashing is a recovery or development step.


```{figure} ../../_static/approved/kit4/08_Camera_LCD.png
:alt: Expected use: point the camera at an object and watch the moving image on the display.
:width: 760px
:align: center

Expected use: point the camera at an object and watch the moving image on the display.
```

## Connect the 1.54-inch ST7789

Disconnect power and remove any TF card. Use the Shield LCD connector with **BL GPIO38**. Match the following names, including supply and ground:

| Display label | Connection |
|---|---|
| GND | GND |
| VCC | Shield LCD 3.3 V |
| SCL / SCK | GPIO19 |
| SDA / MOSI | GPIO20 |
| RES / RST | GPIO21 |
| DC | GPIO47 |
| CS | GPIO45 |
| BL / BLK | GPIO38 |

This is a 240 × 240, RGB565, 4-wire SPI panel. The application runs SPI at 40 MHz, rotates the image 180 degrees and uses a vertical controller-memory offset of 80. These settings match the supplied module, not every ST7789 module.


```{figure} ../../_static/annotated/hardware-connect.svg
:alt: Confirm LCD2 / BL38, then use CH343 for power and firmware installation.
:width: 760px
:align: center

Confirm LCD2 / BL38, then use CH343 for power and firmware installation.
```

## Run the factory demonstration

1. Connect the assembled kit through the CH343 USB-C port.
2. Wait for the camera image. Point the lens at an object under good room lighting.
3. Move the object and confirm that the on-screen image follows continuously.
4. Check orientation and red/green/blue objects. If colors are incorrect, short-press BOOT once to switch RGB565 byte order. The choice resets on restart.
5. If needed, open a serial monitor at 115200 baud. The application reports frame rate and error counts every five seconds.

```text
CameraPreview: ST7789 ready: 240x240, rotation=180, y_gap=80
CameraPreview: Camera ready: PID=0x009b, RGB565 240x240, two frame buffers
CameraPreview: Live preview: ... FPS, frames=..., capture_errors=0, lcd_errors=0
```

The archived 2026-11-07 local validation observed 23.6–23.8 FPS over a short serial capture. Exposure, lighting and hardware affect frame rate; this is a historical observation, not a new test or fixed performance guarantee.

## Restore the prebuilt firmware

Open [opendot Web Flasher — Camera live preview](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit4&demo=camera-preview) and follow the [online installation steps](../../guides/web-flash.md). Choose this demo, wait for Firmware verified, acknowledge the requirements and install through the CH343 port. After reset, repeat the moving-object and color checks above.

For offline use, download **camera-live-preview.bin** from [Downloads](../../downloads.md) and follow [offline flashing](../../guides/flash.md). It is a merged image written at **0x0**.

## Build from the complete source

Extract the **Camera Live Preview v1.0.0** source package. In an activated ESP-IDF 6.1 terminal:

```powershell
cd C:\esp\ESP32S3_Camera_Live_Preview
.\build.cmd
.\flash.cmd COM9
.\monitor.cmd COM9
```

Replace COM9 with your actual port. `flash.cmd` compiles the current source before flashing. Exit the monitor with Ctrl+].

| Source entry | What to learn |
|---|---|
| main/main.cc: InitializeCamera | DVP pin map, RGB565, PSRAM framebuffers |
| InitializeDisplay / SendStrip | ST7789 setup, DMA and 20-line strips |
| DisplayFrame | Copy/swap RGB565 pixels and send them to the LCD |
| app_main | Capture → display → return framebuffer → report errors |
| sdkconfig.defaults / partitions.csv | N16R8 configuration and flash layout |

The package includes esp32-camera 2.1.8 and esp_jpeg 1.3.1. ESP-IDF itself is installed separately. If the screen stays white, check BL38, SPI pin names and common ground before changing code.

## Try three simple camera checks

| Action | Expected visible result | If it differs |
|---|---|---|
| Move your hand slowly across the lens view | The screen follows the movement continuously | Check the preview image is installed, then inspect the camera ribbon with power off |
| Point at red, green and blue objects | The object colors are recognizable | Press BOOT once to switch byte order, then compare again |
| Cover and uncover the lens | The view darkens and recovers as exposure adapts | Give it time to adjust; improve lighting rather than pulling the camera ribbon while powered |

Keep the camera opening clear. This demonstration does not stream to a phone, save to TF or require a cloud account. To use voice and camera questions on a larger kit, reinstall its assistant firmware and complete the separate binding guide.
