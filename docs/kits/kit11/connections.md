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
## 2.4 Choose the wiring for your firmware

The kit uses **two alternative peripheral firmwares**. Both retain voice conversation, camera questions, **BOOT click-to-talk**, the servo and DHT11. GPIO48 connects to **one** selected device:

| Firmware | Servo signal | DHT11 DATA | GPIO48 connection | ECHO |
|---|---|---|---|---|
| **RGB** | 14 | 3 | RGB strip **DIN** | Ultrasonic module disconnected |
| **Ultrasonic** | 14 | 3 | Ultrasonic **TRIG** | GPIO46, direct |

**All peripheral power terminals connect to Shield 3V3; all peripheral ground terminals connect to Shield G.** This setup uses the supplied strip and servo and the supplied **3.3–5 V-compatible ultrasonic module at 3.3 V**. No external 5 V rail, ECHO divider or strip-data buffer is used in these connections. A replacement module must support the same supply and signal levels.

Do not connect the strip DIN and ultrasonic TRIG to GPIO48 together. **Leave GPIO0 free:** it belongs to the BOOT listening button. The display and audio interfaces from Sections 2.2–2.3 remain connected.

### Find the physical signal and power pins

Orient the Shield with LCD1/LCD2 at the top and the DC socket at the bottom. In the **left** bank, columns run **G / 3V3 / S** from left to right. In the **right** bank, they run **S / 3V3 / G**. Blue is the numbered signal, red is 3.3 V, and black is ground. Read the printed labels before inserting a wire.

```{figure} ../../_static/diagrams/kit11-gpio-locations.png
:alt: Find GPIO3, GPIO14, GPIO46 and GPIO48 by the printed row and blue S pin. GPIO0 stays free for BOOT.
:width: 1000px
:align: center

Find GPIO3, GPIO14, GPIO46 and GPIO48 by the printed row and blue S pin. GPIO0 stays free for BOOT.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-gpio-locations.svg>`.

### RGB firmware connection map

Disconnect the ultrasonic module. Use the RGB image in Step 4 when restoring this configuration.

```{figure} ../../_static/diagrams/kit11-wiring-rgb.png
:alt: RGB firmware: servo14, DHT11 DATA3 and strip DIN48. Every module uses Shield 3V3 and G.
:width: 1000px
:align: center

RGB firmware: servo14, DHT11 DATA3 and strip DIN48. Every module uses Shield 3V3 and G.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wiring-rgb.svg>`.

### Ultrasonic firmware connection map

Disconnect the RGB strip. Use the ultrasonic image in Step 4 when restoring this configuration.

```{figure} ../../_static/diagrams/kit11-wiring-ultrasonic.png
:alt: Ultrasonic firmware: servo14, DHT11 DATA3, TRIG48 and ECHO46. Every module uses Shield 3V3 and G.
:width: 1000px
:align: center

Ultrasonic firmware: servo14, DHT11 DATA3, TRIG48 and ECHO46. Every module uses Shield 3V3 and G.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wiring-ultrasonic.svg>`.

## 2.5 Connect DHT11 for either firmware

```{figure} ../../_static/diagrams/kit11-wire-dht11.png
:alt: DHT11: DATA to the blue S pin in left row 3, VCC to 3V3, and GND to G.
:width: 1000px
:align: center

DHT11: DATA to the blue S pin in left row 3, VCC to 3V3, and GND to G.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wire-dht11.svg>`.

1. With power off, find **row 3** in the left GPIO bank.
2. Connect blue **S3 → DATA / OUT**, red **3V3 → VCC / +**, and black **G → GND / −**.
3. Match the module's terminal names using individual jumpers. Do not assume its three-pin order matches the Shield row.
4. The supplied carrier has a DATA pull-up. If using a replacement without one, add 4.7–10 kΩ from DATA to 3.3 V.

The firmware waits for sensor startup, samples about every three seconds and checks the complete 40-bit frame and checksum. An unsuccessful read is reported as unavailable; wait three seconds and retry. GPIO3 also has a strapping-related JTAG role; this pin plan is for the supplied application.

## 2.6 Connect the servo for either firmware

```{figure} ../../_static/diagrams/kit11-wire-servo.png
:alt: Servo: signal to S14, power to Shield 3V3, and ground to Shield G. Begin unloaded.
:width: 1000px
:align: center

Servo: signal to S14, power to Shield 3V3, and ground to Shield G. Begin unloaded.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wire-servo.svg>`.

1. Separate the servo's three leads with individual jumper extensions.
2. Connect **signal → blue S14**, **power / V+ → red 3V3**, and **GND → black G**.
3. Typical leads are orange/yellow for signal, red for power and brown/black for ground; verify the supplied part.
4. Keep the horn unloaded and free to move. Start with 60°, 90° and 120° before fitting a mechanism.

The supplied unit was checked at 3.3 V with no mechanical load. This does not establish its torque under load or the operating voltage of a replacement servo. The 50 Hz PWM command maps 0–180° to 500–2500 µs and starts at 90°. The returned angle is the last **commanded** angle; the board does not measure the shaft position.

## 2.7 Connect the strip for RGB firmware

```{figure} ../../_static/diagrams/kit11-wire-rgb.png
:alt: RGB profile only: strip DIN to S48, power to 3V3 and ground to G. Disconnect the ultrasonic module.
:width: 1000px
:align: center

RGB profile only: strip DIN to S48, power to 3V3 and ground to G. Disconnect the ultrasonic module.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wire-rgb.svg>`.

1. Disconnect power and remove the ultrasonic module's jumper connections.
2. Find the strip input marked **DIN**. Do not use DOUT.
3. Connect **DIN → blue S48** in the right GPIO bank.
4. Connect strip **power → red 3V3**, and **GND → black G**.
5. Check that only the strip DIN uses S48, then restore USB power.

The firmware controls eight pixels, indices 0–7, in GRB wire order. RGB arguments 0–255 are scaled to a maximum 64/255 per channel. The onboard RGB shares GPIO48 and mirrors external pixel 0. Automatic status-LED driving is disabled so it cannot compete with strip control; use the display for conversation state.

## 2.8 Connect the sensor for ultrasonic firmware

```{figure} ../../_static/diagrams/kit11-wire-ultrasonic.png
:alt: Ultrasonic profile only: TRIG to S48, ECHO directly to S46, VCC to 3V3 and GND to G.
:width: 1000px
:align: center

Ultrasonic profile only: TRIG to S48, ECHO directly to S46, VCC to 3V3 and GND to G.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wire-ultrasonic.svg>`.

1. Disconnect power and remove the RGB strip's jumper connections.
2. Confirm that this is the supplied **3.3–5 V-compatible** ultrasonic module.
3. Connect **TRIG → blue S48** on the right GPIO bank.
4. Connect **ECHO → blue S46** on the left GPIO bank, directly, without a divider in this 3.3 V setup.
5. Connect **VCC → red 3V3** and **GND → black G**.
6. Keep GPIO0 unconnected so BOOT remains available for listening and download entry.

The sensor task generates a 30 µs trigger pulse and waits at most 50 ms for ECHO. It converts the pulse using a nominal 343 m/s sound speed and accepts 2–400 cm. A timeout, an out-of-range pulse or an old sample returns an error, rather than a fabricated 0 cm. Use a broad, flat target facing both transducers for the first test.

## 2.9 Apply USB power and start the factory application

1. Confirm that the connected GPIO48 device matches the installed firmware.
2. Check every module's signal, 3V3 and G connection and remove loose/exposed jumpers.
3. Connect a data cable to the mainboard's **CH343 USB-C** port. Leave the TF card removed.
4. Release BOOT and press RESET if the application does not start automatically.
5. On Windows, note the CH343 COM port in Device Manager. The number varies between computers.

The Shield DC jack remains a separate approved 7–12 V input. It is not used for these USB-powered first-use tests. The LCD stays at SCL19, SDA20, RST21, DC47, CS45 and BL38; microphone WS1/SCK2/SD42 and amplifier LRC41/BCLK40/DIN39 also stay unchanged.

**Factory firmware is preinstalled. Continue with Step 3.** If it is missing or you want to switch between RGB and ultrasonic use, follow [Step 4](firmware.md), then return to the matching tests.

**Continue:** [Step 3 — Use and test your kit](functions.md).
