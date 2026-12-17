# Step 2 — Connect your hardware

Disconnect USB, the DC adapter and external peripheral power before moving a module or wire. Work on a clean, nonconductive surface.

## 2.1 Install the camera and fit the ESP32 mainboard onto the Shield

If the camera is already fitted securely, leave it connected.

1. With power disconnected, open the camera connector latch.
2. Insert the ribbon end **fully and straight**, parallel to the board. Keep both edges at the same depth; do not leave a long contact section exposed or insert it at an angle.
3. Close the latch without shifting the ribbon.
4. Match **5V, 3V3 and GND** and align **both 20-pin rows**, then press the ESP32 mainboard evenly into the Shield.

```{figure} ../../_static/assembly/camera-and-shield-install-v3.gif
:alt: Camera ribbon with a black T-shaped end inserted straight, latch closed, then the ESP32 mainboard fitted onto the Shield.
:width: 1000px
:align: center

Insert fully. Keep both edges level. Then fit the mainboard onto the Shield.
```

[Open the animation with playback controls](../../_static/assembly/camera-and-shield-install-v3.mp4).

(kit11-display-wiring)=

(kit11-audio-wiring)=

## 2.2 Connect the display, microphone, amplifier and speaker

Use the connector row marked **LCD2**, whose backlight pin is **GPIO38**. Match each signal name instead of relying on wire color or reversing an eight-pin connector.

Fit the microphone and amplifier to their named headers. Insert the speaker's white plug into the amplifier socket. Keep USB disconnected until the Project 5 wiring in Section 2.3 is complete.

Use the following table to connect the LCD, microphone, amplifier and speaker.

| Module | Signal | Connection |
|---|---|---|
| ST7789 LCD | GND | GND |
| ST7789 LCD | VCC | 3.3 V |
| ST7789 LCD | SCL / SCK | GPIO19, SPI clock |
| ST7789 LCD | SDA / MOSI | GPIO20, SPI data |
| ST7789 LCD | RST / RES | GPIO21 |
| ST7789 LCD | DC | GPIO47 |
| ST7789 LCD | CS | GPIO45 |
| ST7789 LCD | BL / BLK | **GPIO38, LCD2** |
| INMP441 | VDD / GND | 3.3 V / GND |
| INMP441 | WS / SCK / SD | GPIO1 / GPIO2 / GPIO42 |
| INMP441 | L/R | GND, left channel |
| MAX98357A | VDD / GND | Dedicated Shield 3.3 V / GND |
| MAX98357A | LRC / BCLK / DIN | GPIO41 / GPIO40 / GPIO39 |
| Speaker | Two speaker leads | Amplifier speaker + and − |

```{figure} ../../_static/annotated/audio-headers.svg
:alt: Use the named microphone and amplifier headers. Keep the display on LCD2 / BL38.
:width: 760px
:align: center

Use the named microphone and amplifier headers. Keep the display on LCD2 / BL38.
```

```{figure} ../../_static/assembly/kit11-step22-display-audio-v1.gif
:alt: Connect the LCD, microphone, amplifier and white speaker plug. Keep USB disconnected until Section 2.3 is complete.
:width: 1000px
:align: center

Connect the LCD, microphone, amplifier and white speaker plug. Keep USB disconnected until Section 2.3 is complete.
```

[Open the animation with playback controls](../../_static/assembly/kit11-step22-display-audio-v1.mp4).

(kit11-peripheral-wiring)=
## 2.3 Connect the Project 5 factory peripherals

The 11-item kit is shipped with **Project 5 integrated firmware installed**. Connect the **RGB strip, SG90 servo and DHT11** as shown in the complete wiring diagram below. Keep the camera ribbon, display, microphone, amplifier and speaker fitted as shown in Sections 2.1–2.2.

Keep USB disconnected while adding these jumper wires. Connect USB only after checking all nine connections.

```{figure} ../../_static/assembly/kit11-step23-sensors-usb-v1.gif
:alt: Connect the DHT11 to GPIO3, servo signal to GPIO14 and RGB DIN to GPIO48. Use 3V3 and GND, then connect the CH343 USB-C cable.
:width: 1000px
:align: center

Connect the DHT11 to GPIO3, servo signal to GPIO14 and RGB DIN to GPIO48. Use 3V3 and GND, then connect the CH343 USB-C cable.
```

[Open the wiring animation with playback controls](../../_static/assembly/kit11-step23-sensors-usb-v1.mp4).

```{figure} ../../_static/diagrams/kit11-project5-wiring.png
:alt: Complete Project 5 factory wiring: DHT11 DATA to GPIO3, SG90 servo signal to GPIO14 and RGB strip DIN to GPIO48. All three modules use Shield 3V3 and GND. The camera, display, microphone, amplifier and speaker remain fitted.
:width: 1000px
:align: center

Complete Project 5 factory wiring, including module pinouts and individual signal, 3V3 and ground connections.
```

{download}`Open the full-resolution Project 5 wiring diagram <../../_static/diagrams/kit11-project5-wiring.png>`.

### Connect USB and check the Wi-Fi hotspot

Check all nine peripheral connections, then connect the **CH343 USB-C** data cable. The display should show the Wi-Fi setup screen, as illustrated below.

```{figure} ../../_static/assembly/kit11-project5-powered-hotspot.png
:alt: Project 5 peripherals connected and USB power applied. The display shows the XiaoZhi Wi-Fi hotspot name.
:width: 1000px
:align: center

Project 5 peripherals connected and USB power applied. The display shows the XiaoZhi Wi-Fi hotspot name.
```

```{tip}
**Try all factory functions first.** After completing all the connections in Step 2, go straight to {ref}`3.1 — Connect Wi-Fi and activate the factory Project 5 application <kit11-wifi-setup>`, then follow {ref}`Project 5 — Quick start: test all integrated functions <kit11-project5>`.

You can **skip Projects 1–4** for this first experience. Projects 1–4 are optional standalone tests for individual peripherals and camera/servo functions. We provide their source code so you can learn how each function works and modify it for your own projects; see [Step 4 — firmware and source downloads](firmware.md).
```
