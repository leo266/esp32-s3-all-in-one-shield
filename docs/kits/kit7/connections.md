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

(connect-the-display-to-lcd2)=

(connect-microphone-amplifier-and-speaker)=

## 2.2 Connect the display, microphone, amplifier and speaker

Use the connector row marked **LCD2**, whose backlight pin is **GPIO38**. Match each signal name instead of relying on wire color or reversing an eight-pin connector.

Fit the microphone and amplifier to their named headers. Insert the speaker's white plug into the amplifier socket. Connect USB after all modules are fitted.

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

```{figure} ../../_static/assembly/kit7-step22-display-audio-usb-v1.gif
:alt: Connect the LCD, microphone, amplifier and white speaker plug, then insert the CH343 USB-C cable.
:width: 1000px
:align: center

Connect the LCD, microphone, amplifier and white speaker plug, then insert the CH343 USB-C cable.
```

[Open the animation with playback controls](../../_static/assembly/kit7-step22-display-audio-usb-v1.mp4).

### Final connection check and USB power
1. Confirm there are no shifted headers, loose power leads or exposed connections touching metal.
2. Connect the mainboard's **CH343 USB-C** socket to the computer using a data cable.
3. For the initial board setup, use USB alone. The Shield DC input is 7–12 V; verify the actual adapter polarity before any later DC use. Do not assume USB/DC power isolation.
4. On Windows, note the newly appearing CH343 port under Device Manager → Ports (COM & LPT). A charge-only cable can supply power without creating a serial port.

**The factory firmware is already installed. Continue with Step 3 to use it; do not reinstall firmware for a normal first start.**

```{figure} ../../_static/screenshots/xiaozhi-setup/hardware-connect-new.png
:alt: After connecting USB, the display shows the XiaoZhi Wi-Fi hotspot name. Use the name shown on your own device.
:width: 760px
:align: center

After connecting USB, the display shows the XiaoZhi Wi-Fi hotspot name. Use the name shown on your own device.
```

**Continue:** [Step 3 — Use and test your kit](functions.md).
