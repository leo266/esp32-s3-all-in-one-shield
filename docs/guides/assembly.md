# Assemble the hardware and connect USB

Use this guide after reading your kit's hardware manual. Work on a clean, nonconductive surface. Unplug USB, DC and the external peripheral supply whenever you move a wire.

## 1. Identify the two boards

The large board is the All-in-One Shield. The narrow board carries the ESP32-S3, camera, two USB-C sockets and buttons. The Shield expands the mainboard connections; it does not run firmware on its own.

```{figure} ../_static/approved/kit3/主图.png
:alt: Find the Shield, camera mainboard and USB data cable.
:width: 760px
:align: center

Find the Shield, camera mainboard and USB data cable.
```

## 2. Fit the mainboard with power off

Align the matching 5V, 3V3 and GND labels on the mainboard and Shield. Check both rows from the side: every pin must enter its corresponding socket, with no one-pin shift. Press evenly, keeping the antenna area clear. Leave the supplied camera ribbon connected.

```{figure} ../_static/annotated/hardware-connect.svg
:alt: Use the CH343 USB-C connection. The arrows also identify RESET, BOOT and the LCD2 row.
:width: 760px
:align: center

Use the CH343 USB-C connection. The arrows also identify RESET, BOOT and the LCD2 row.
```

The illustrated USB connection is a location reference. Verify the actual CH343 port label on your board. Do not judge a USB socket's function from left/right position after turning the board around.

## 3. Add the display on kits 4, 7 and 11

Use **LCD2**, whose BL signal is GPIO38. Connect GND, 3.3 V, SCL19, SDA20, RST21, DC47, CS45 and BL38 by name. LCD1 uses BL48 and is unsuitable for these supplied images. Remove any TF card; it conflicts with the display and audio signals.

```{figure} ../_static/approved/kit4/08_Camera_LCD.png
:alt: The supplied display shows the camera image when the live-preview application is installed.
:width: 760px
:align: center

The supplied display shows the camera image when the live-preview application is installed.
```

## 4. Add audio on kits 7 and 11

Match the microphone's WS/SCK/SD to 1/2/42 and its VDD to 3.3 V; L/R goes to ground. Match amplifier LRC/BCLK/DIN to 41/40/39 and use the dedicated Shield 3.3 V connector. Connect the speaker across amplifier + and −.

```{figure} ../_static/annotated/audio-headers.svg
:alt: Locate each dedicated connector before attaching microphone, amplifier or display.
:width: 760px
:align: center

Locate each dedicated connector before attaching microphone, amplifier or display.
```

Keep the microphone opening unobstructed. Keep it away from the speaker, and begin with a low speaker volume. Never connect a speaker terminal to ESP32 ground or a GPIO.

## 5. Connect the data cable

Connect **CH343 USB-UART** to your computer using a known USB data cable. For the first test, use USB alone. Check that the board powers on. On Windows, identify its entry under **Device Manager → Ports (COM & LPT)**; unplug and reconnect once if several ports are listed. The COM number belongs to your computer and may change.

Power lighting confirms that power is present. It does not confirm camera operation or a working USB data connection. If no port appears, try another data cable and USB port, then install the official CH343 driver if required. Close any serial monitor before using the web installer.

## 6. Continue with your kit

| Your kit | Next action |
|---|---|
| 3 items | [First USB connection and development basics](../kits/kit3/basics.md) |
| 4 items | [Try the preinstalled live camera picture](../kits/kit4/preview.md) |
| 7 items | [Install and use the voice assistant](../kits/kit7/conversation.md) |
| 11 items | [Wire the four peripherals before installation](../kits/kit11/mcp.md) |

When you need a different application or a recovery image, follow [online firmware installation](web-flash.md).
