# Step 3 — Check power and the USB connection

This starter kit has the Shield, ESP32-S3 CAM and USB cable. It does not include an LCD, microphone or speaker. These checks establish a reliable power/data connection without claiming an unavailable display or voice function.

## 3.1 Check power

After Step 2, connect CH343 USB-C with a data cable and look for the board power indicator. If it stays dark, disconnect and check the cable and USB supply. A power indicator alone does not verify the camera.

```{figure} ../../_static/approved/kit3/主图.png
:alt: The three supplied items. A display or audio application requires additional modules.
:width: 760px
:align: center

The three supplied items. A display or audio application requires additional modules.
```

## 3.2 Identify the real serial port

On Windows, open Device Manager → Ports (COM & LPT). Note the CH343 port that appears when this board is plugged in. Unplug and reconnect once if several ports are present. A COM number such as COM9 belongs to this computer and can change.

If no port appears, use a known data cable, try another USB socket and install the official CH343 driver if necessary. Close any serial monitor before later programming.

## 3.3 Understand what the camera needs

The GC0308 produces image data for the running application. A connected USB cable does not make it a USB webcam. To see a moving image on a panel, add the supported ST7789 display and use its matched preview application. Voice conversation also needs the microphone/amplifier/speaker and assistant application.

The camera source flow is configure pins → initialize the sensor → obtain an RGB565 framebuffer → use the pixels → return the framebuffer. Step 4 explains the source package and the additional hardware its demonstration needs.

**Continue:** [Step 4 — Programming options and source](firmware.md).
