# Step 4 — Restore firmware and download the source

This basic kit does not include the LCD/audio hardware needed by the released panel and assistant applications. Its first hardware checks require no firmware installation. Do not install a display or voice image and expect a complete demonstration without those modules.

## 4.1 Open the opendot device selector

Open [opendot Web Flasher — 3-item kit](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit3). Confirm the three-item package picture. This selection explains the hardware lesson and deliberately offers no application needing absent modules.


```{figure} ../../_static/annotated/opendot-device-kit3.svg
:alt: Choose the three-item starter package; the kit needs no firmware for its initial USB checks.
:width: 760px
:align: center

Choose the three-item starter package; the kit needs no firmware for its initial USB checks.
```

## 4.2 Download and understand the camera source

The [complete camera preview source](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.0.0/ESP32S3_Camera_Live_Preview_v1.0.0.zip) is available for development. Its default program additionally requires the matching ST7789 display; it is not a validated screen-free factory image for this starter kit.

In main/main.cc, InitializeCamera defines the GC0308 DVP pins and RGB565 buffers; app_main obtains and returns framebuffers. InitializeDisplay and DisplayFrame drive the optional panel. Install ESP-IDF 6.1.x separately and retain all bundled components when opening the complete project. The source archive's build.cmd and flash.cmd use the supplied N16R8 settings.

## 4.3 Offline programming after adding the required hardware

If you add the matching LCD and choose the preview project, use its merged camera-live-preview.bin at address 0x0 in the official Espressif Flash Download Tool: ESP32-S3, Develop, UART, CH343 port and 460800 baud. Keep DoNotChgBin enabled where available, select only the merged file, and wait for successful completion before RESET. The file's hardware requirements still apply.


```{figure} ../../_static/annotated/esp-tool-chip.svg
:alt: Offline development after adding an LCD: select ESP32-S3, Develop and UART.
:width: 760px
:align: center

Offline development after adding an LCD: select ESP32-S3, Develop and UART.
```

```{figure} ../../_static/annotated/esp-tool-kit4.svg
:alt: Optional LCD preview project only: camera-live-preview.bin at 0x0. This is not a screen-free starter demonstration.
:width: 760px
:align: center

Optional LCD preview project only: camera-live-preview.bin at 0x0. This is not a screen-free starter demonstration.
```

For a normal three-item connection problem, return to [Step 2](connections.md) and [Step 3](functions.md) before changing firmware.
