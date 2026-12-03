# Assemble and prepare your 3-item kit

## Goal

Identify the boards, assemble the mainboard on the Shield and establish a reliable USB download connection. A display, audio modules and sensors are not included in this kit.


```{figure} ../../_static/approved/kit3/11_GPIO_Sensor_Expansion.png
:alt: Identify Signal / 3.3 V / GND before adding any external module. Many camera pins are already occupied.
:width: 760px
:align: center

Identify Signal / 3.3 V / GND before adding any external module. Many camera pins are already occupied.
```

## First power-on

Follow the illustrated [assembly and USB steps](../../guides/assembly.md), then make these checks:

1. Read the power and orientation sections of the [hardware manual](hardware.md).
2. With power off, insert the mainboard into the matching Shield sockets and check both rows.
3. Connect the data cable to the mainboard CH343 USB-C port and then to the computer.
4. In Windows Device Manager, open **Ports (COM & LPT)** and note the new COM number. Unplug/replug once if you need to identify it.
5. Check that the power indicator lights. An indicator alone does not verify the camera or any firmware feature.

The factory behavior of a 3-item kit depends on its supplied application. The 4-item live-preview image requires a display, and the XiaoZhi image requires audio and a display; use those images after fitting their required hardware.

## Online installer and optional extensions

[Open the 3-item selection](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit3). This basic kit has no LCD or audio modules, so the site directs you to the hardware lesson. Add the matching display for the live-preview demo, or the full audio/display assembly for the assistant demo. The installer does not treat an unsupported combination as a working demonstration.

## Prepare for source development

Install [ESP-IDF 6.1 for ESP32-S3](https://docs.espressif.com/projects/esp-idf/en/v6.1/esp32s3/get-started/index.html). Open its activated terminal and check:

```text
idf.py --version
```

The delivered projects target 16 MB Flash and 8 MB Octal PSRAM. Use the complete [project download](../../downloads.md), including dependencies, rather than copying a single source file into a new project. Keep the extracted path short, for example `C:\esp\camera-preview`.

## Understand a camera application

The real preview source `main/main.cc` in the Camera Live Preview package shows the entire flow: configure the camera pins, call `esp_camera_init`, obtain a framebuffer with `esp_camera_fb_get`, consume its RGB565 pixels and return it with `esp_camera_fb_return`. Returning every framebuffer prevents capture from stopping after the available buffers are exhausted.

For a visible camera result, add the matching ST7789 display and follow the [4-item lesson](../kit4/preview.md). TF-card photography is a separate development project and is not claimed as a validated feature of this tutorial's default firmware.
