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

(kit11-display-wiring)=

(kit11-audio-wiring)=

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
:alt: The 11-item kit base assembly with the display, microphone, amplifier and speaker connected.
:width: 760px
:align: center

Base assembly with the display, microphone, amplifier and speaker connected. Add the Project 5 peripherals in Section 2.3.
```

(kit11-peripheral-wiring)=
## 2.3 Connect the Project 5 factory peripherals

The 11-item kit is shipped with **Project 5 integrated firmware installed**. Connect the **RGB strip, SG90 servo and DHT11** as shown in the complete wiring diagram below. Keep the camera ribbon, display, microphone, amplifier and speaker fitted as shown in Sections 2.1–2.2.

```{figure} ../../_static/diagrams/kit11-project5-wiring.png
:alt: Complete Project 5 factory wiring: DHT11 DATA to GPIO3, SG90 servo signal to GPIO14 and RGB strip DIN to GPIO48. All three modules use Shield 3V3 and GND. The camera, display, microphone, amplifier and speaker remain fitted.
:width: 1000px
:align: center

Complete Project 5 factory wiring, including module pinouts and individual signal, 3V3 and ground connections.
```

{download}`Open the full-resolution Project 5 wiring diagram <../../_static/diagrams/kit11-project5-wiring.png>`.

```{tip}
**Try all factory functions first.** After completing all the connections in Step 2, go straight to {ref}`3.1 — Connect Wi-Fi and activate the factory Project 5 application <kit11-wifi-setup>`, then follow {ref}`Project 5 — Quick start: test all integrated functions <kit11-project5>`.

You can **skip Projects 1–4** for this first experience. Projects 1–4 are optional standalone tests for individual peripherals and camera/servo functions. We provide their source code so you can learn how each function works and modify it for your own projects; see [Step 4 — firmware and source downloads](firmware.md).
```

| Project 5 module | Shield signal | Power | Ground |
|---|---:|---:|---:|
| Eight-pixel RGB strip DIN | **GPIO48** | 3V3 | G |
| SG90 servo signal | **GPIO14** | 3V3 | G |
| DHT11 DATA / OUT | **GPIO3** | 3V3 | G |

All three peripheral power terminals use Shield **3V3**, and grounds connect to **G**. GPIO48 is assigned to the strip in the factory firmware.

### Locate GPIO3, GPIO14 and GPIO48

Orient the Shield with LCD1/LCD2 at the top and the DC socket at the bottom. In the **left** bank, columns run **G / 3V3 / S** from left to right. In the **right** bank, columns run **S / 3V3 / G**. Blue identifies the numbered signal, red is 3.3 V, and black is ground. Read the printed row and pin labels before inserting jumpers.
