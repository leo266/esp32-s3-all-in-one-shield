# Step 2 — Connect your hardware

Disconnect USB, the DC adapter and external peripheral power before moving a module or wire. Work on a clean, nonconductive surface.

## 2.1 Fit the mainboard onto the Shield

1. Locate the mainboard sockets on the Shield.
2. Match the mainboard 5V, 3V3 and GND labels with their corresponding sockets.
3. Check both rows from the side for any one-pin offset.
4. Press down evenly and keep the PCB antenna clear of metal. Leave the camera ribbon seated; do not pull it while powered.

```{figure} ../../_static/annotated/hardware-connect.svg
:alt: Locate CH343 USB-C, RESET, BOOT and the LCD2 / BL38 position.
:width: 760px
:align: center

Locate CH343 USB-C, RESET, BOOT and the LCD2 / BL38 position.
```

(connect-the-display-to-lcd2)=

(connect-microphone-amplifier-and-speaker)=

## 2.2 Connect the display, microphone, amplifier and speaker

Use the connector row marked **LCD2**, whose backlight pin is **GPIO38**. Match each signal name instead of relying on wire color or reversing an eight-pin connector.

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

```{figure} ../../_static/screenshots/xiaozhi-setup/hardware-connect-new.png
:alt: The assembled 7-item kit with the display, microphone, amplifier and speaker connected.
:width: 760px
:align: center

Assembled kit with the display, microphone, amplifier and speaker connected.
```

## Final connection check and USB power

1. Confirm there are no shifted headers, loose power leads or exposed connections touching metal.
2. Connect the mainboard's **CH343 USB-C** socket to the computer using a data cable.
3. For the initial board setup, use USB alone. The Shield DC input is 7–12 V; verify the actual adapter polarity before any later DC use. Do not assume USB/DC power isolation.
4. On Windows, note the newly appearing CH343 port under Device Manager → Ports (COM & LPT). A charge-only cable can supply power without creating a serial port.

**The factory firmware is already installed. Continue with Step 3 to use it; do not reinstall firmware for a normal first start.**

**Continue:** [Step 3 — Use and test your kit](functions.md).
