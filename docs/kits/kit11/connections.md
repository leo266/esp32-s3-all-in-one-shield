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

## 2.2 Connect the display to LCD2

Use the connector row marked **LCD2**, whose backlight pin is **GPIO38**. Match each signal name instead of relying on wire color or reversing an eight-pin connector.

| Display signal | Shield connection |
|---|---|
| GND | GND |
| VCC | 3.3 V |
| SCL / SCK | GPIO19, SPI clock |
| SDA / MOSI | GPIO20, SPI data |
| RST / RES | GPIO21 |
| DC | GPIO47 |
| CS | GPIO45 |
| BL / BLK | **GPIO38, LCD2** |

The labels SCL/SDA are SPI signals on this display. Remove the TF card because GPIO38/39/40 overlap with the display/audio projects. Do not use the mainboard's native USB port: GPIO19/20 are occupied by the LCD. Use CH343 USB-UART.

```{figure} ../../_static/approved/kit11/08_Camera_LCD.png
:alt: Check the LCD connection before applying power. The preview scene illustrates the camera display function.
:width: 760px
:align: center

Check the LCD connection before applying power. The preview scene illustrates the camera display function.
```

## 2.3 Connect microphone, amplifier and speaker

| Module | Signal | Connection |
|---|---|---|
| INMP441 | VDD / GND | 3.3 V / GND |
| INMP441 | WS / SCK / SD | GPIO1 / GPIO2 / GPIO42 |
| INMP441 | L/R | GND, left channel |
| MAX98357A | VDD / GND | Dedicated Shield 3.3 V / GND |
| MAX98357A | LRC / BCLK / DIN | GPIO41 / GPIO40 / GPIO39 |
| Speaker | Two speaker leads | Amplifier speaker + and − |

Check every label before inserting a module. Keep the microphone opening unobstructed and away from the speaker. Start with low volume. Neither speaker output connects to ESP32 ground or GPIO; the two outputs form a bridge.

```{figure} ../../_static/annotated/audio-headers.svg
:alt: Use the named microphone and amplifier headers. Keep the display on LCD2 / BL38.
:width: 760px
:align: center

Use the named microphone and amplifier headers. Keep the display on LCD2 / BL38.
```

(kit11-peripheral-wiring)=
## 2.4 Connect the Project 5 factory peripherals

The 11-item kit is shipped with **Project 5 integrated firmware installed**. Connect the **RGB strip, SG90 servo and DHT11** as shown in the complete wiring diagram below. Keep the camera ribbon, display, microphone, amplifier and speaker fitted as shown in Sections 2.1–2.3.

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

```{figure} ../../_static/diagrams/kit11-gpio-locations.png
:alt: Find GPIO3, GPIO14 and GPIO48 by the printed row and signal pin. GPIO0 remains free for the BOOT listening button.
:width: 1000px
:align: center

Find the blue signal pins for DHT11 DATA3, servo14 and strip DIN48. GPIO0 stays free for BOOT.
```

{download}`Open this pin-location diagram as a scalable SVG <../../_static/diagrams/kit11-gpio-locations.svg>`.

### Connect all Project 5 peripherals

Power off before moving any jumper. Follow the complete diagram at the start of Section 2.4, then check each module's labeled signal and power input against the individual diagrams below.

#### 1. Connect the RGB strip

```{figure} ../../_static/diagrams/kit11-wire-rgb.png
:alt: RGB strip only: connect DIN to S48, power to 3V3 and ground to G.
:width: 900px
:align: center

RGB strip: connect the input marked DIN to the Shield signal pin.
```

Connect strip **DIN → S48**, **power → 3V3**, and **GND → G**. Use the strip input marked DIN; do not connect DOUT as the input. The supplied strip has eight addressable pixels.

#### 2. Connect the SG90 servo

```{figure} ../../_static/diagrams/kit11-wire-servo.png
:alt: Servo: connect signal to S14, power to 3V3 and ground to G.
:width: 900px
:align: center

SG90 servo: connect the signal, 3V3 and ground leads to their labeled pins.
```

Connect servo **signal → S14**, **V+ → 3V3**, and **GND → G**. Verify lead labels or the supplied cable pinout rather than assuming wire colors. Leave the horn unloaded for the first test.

#### 3. Connect the DHT11

```{figure} ../../_static/diagrams/kit11-wire-dht11.png
:alt: DHT11: connect DATA to S3, VCC to 3V3 and GND to G.
:width: 900px
:align: center

DHT11: connect DATA3, 3V3 power and common ground.
```

Connect **DATA / OUT → S3**, **VCC → 3V3**, and **GND → G**. Match the sensor carrier's terminal labels with individual jumper wires; the order may differ between carriers. The supplied carrier has a data pull-up. If a replacement carrier lacks one, add **4.7–10 kΩ** between DATA and 3.3 V. Never pull this ESP32 signal up to 5 V.

### Check the fixed display and audio wiring

The external modules above do not change the LCD or audio connections from Sections 2.2–2.3. The LCD remains on LCD2/BL38: SCL19, SDA/MOSI20, RST21, DC47 and CS45. The INMP441 microphone remains WS1/SCK2/SD42; the amplifier remains LRC41/BCLK40/DIN39. Remove the TF card and use the CH343 USB-C connector because display signals occupy GPIO19/20.

### Power on the factory setup

1. Confirm **DIN48**, **servo signal14** and **DHT11 DATA3** are connected to the intended blue signal pins.
2. Check that each peripheral power line is on **3V3**, every ground is on **G**, and no bare conductor can touch a neighboring pin.
3. Keep the camera ribbon seated and make sure the antenna is clear of metal.
4. Connect a USB data cable to the mainboard's **CH343 USB-C** port. Leave BOOT released and press RESET if the application does not start.
5. Go to {ref}`3.1 — Connect Wi-Fi and activate the factory Project 5 application <kit11-wifi-setup>`, then test all integrated functions in {ref}`Project 5 <kit11-project5>`. You can skip the optional standalone Projects 1–4.

The Shield DC jack remains a separate 7–12 V input and is not used for this USB-powered first-use setup. If you later select Projects 1–4, follow only that project's external connection diagram in Step 3 before installing its firmware in Step 4.
