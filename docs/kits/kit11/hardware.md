# Step 1 — Know your Shield and ESP32-S3 CAM

This is the complete hardware manual for your 11-item kit. Identify the parts and read the power and connector details before connecting anything.

```{figure} ../../_static/approved/kit11/主图.png
:alt: Your 11-item kit. Match these parts with the package you received.
:width: 760px
:align: center

Your 11-item kit. Match these parts with the package you received.
```

**Included parts:** All-in-One Shield, ESP32-S3 CAM with GC0308, ST7789 display, INMP441 microphone, MAX98357A amplifier, speaker, USB-C data cable, SG90 servo, DHT11, HC-SR04 and eight-pixel WS2812 strip.

The camera and mainboard count as one supplied assembly. Module leads belong to their modules. Extra hookup wires and suitable external power/level-conversion parts may be needed for the peripheral activities.

## All-in-One Shield V1.0 user manual

The Shield is an expansion and power-distribution board. The ESP32-S3 mainboard runs the program; the Shield brings its signals to convenient connectors. It has no separate Wi-Fi processor, camera or USB socket.


```{figure} ../../_static/approved/kit11/09_Board_Map.png
:alt: Shield connector map. Match the actual signal labels before connecting a module.
:width: 760px
:align: center

Shield connector map. Match the actual signal labels before connecting a module.
```


### Specifications

| Item | Specification and use |
|---|---|
| Overall size | 92 × 60 × 13 mm, including connectors; height is not PCB thickness |
| Compatible controller | Supplied ESP32-S3 CAM N16R8 board, aligned to its matching sockets |
| External DC input | 7–12 V DC, as specified in the local approved product notes; use a suitable regulated adapter |
| 5 V regulator | LM1085S-5.0/TR |
| 3.3 V regulator | 1117-3.3 |
| USB power | Through the mainboard USB-C interface |
| GPIO headers | 34 physically exposed signals, 17 per side, with Signal / 3.3 V / GND rows |
| Microphone interface | INMP441 I²S, 3.3 V |
| Amplifier interface | MAX98357A I²S, 3.3 V at the Shield module connector |
| Display interfaces | Two 8-pin SPI connector groups; shared data/control signals, different backlight pins |
| I²C header | SDA GPIO8, SCL GPIO9; these are already camera data pins in this kit |
| UART expansion header | RX GPIO18, TX GPIO17, 3.3 V TTL; these are already camera data pins |

The regulator's chip rating does not establish the board's continuous usable output current. Keep external loads within the actual supply and thermal capability. This kit's illustrated peripheral tests use the supplied modules on Shield 3V3 and common ground, with an unloaded servo and limited strip brightness. This does not establish a torque or continuous-current rating.


```{figure} ../../_static/approved/kit11/02_Dimensions.png
:alt: Shield size: 92 × 60 × 13 mm, including the connectors.
:width: 760px
:align: center

Shield size: 92 × 60 × 13 mm, including the connectors.
```

```{figure} ../../_static/approved/kit11/10_Specifications.png
:alt: Shield specification overview. The detailed tables explain the limits and occupied signals.
:width: 760px
:align: center

Shield specification overview. The detailed tables explain the limits and occupied signals.
```

### Connector pin reference

| Connector signal | GPIO / supply |
|---|---|
| MIC WS / SCK / SD | 1 / 2 / 42 |
| MIC VDD / GND / L-R | 3.3 V / GND / GND (left channel) |
| AMP LRC / BCLK / DIN | 41 / 40 / 39 |
| AMP VDD / GND | 3.3 V / GND on the dedicated Shield header |
| LCD SCL / SDA | 19 / 20 (SPI clock / MOSI) |
| LCD CS / DC / RST | 45 / 47 / 21 |
| LCD VCC / GND | 3.3 V / GND |
| LCD BL, connector group 1 | 48; not used for these supplied firmware images |
| LCD BL, connector group 2 | **38; use this connector for these tutorials** |

Match each signal name before insertion. Do not assume that a module can be reversed because both rows have the same number of pins. On this SPI display, labels SCL/SDA do not mean I²C.


```{figure} ../../_static/approved/kit11/05_Regulation_Expansion.png
:alt: Power regulation and expansion headers. Signal / 3.3 V / GND rows expose existing mainboard nets.
:width: 760px
:align: center

Power regulation and expansion headers. Signal / 3.3 V / GND rows expose existing mainboard nets.
```

### Assembly and power

1. Disconnect USB and the DC adapter. Place both boards on a nonconductive surface.
2. Align the mainboard 5V, 3V3 and GND labels with the Shield sockets. Check both rows for a one-pin offset before pushing down evenly.
3. Leave the PCB antenna clear of metal and cables. Do not bend or pull the camera ribbon.
4. For initial setup, use the mainboard **CH343 USB-UART** USB-C port with a data cable.
5. Use one supply path for initial testing. Do not connect USB and an external DC supply together unless the specific board's power-isolation arrangement has been verified.
6. For external DC use, verify connector polarity against the actual board and adapter with a meter. The available documents do not establish a barrel-plug size or universal polarity rule.

```{warning}
7–12 V belongs only at the Shield DC input. Do not apply it to the mainboard USB, 5V, 3V3, sensor supply or any GPIO. ESP32 GPIO signals use 3.3 V logic.
```


```{figure} ../../_static/approved/kit11/06_DC_USB_Power_Options.png
:alt: USB and DC power paths. Use USB alone for the first setup; check DC polarity before any adapter connection.
:width: 760px
:align: center

USB and DC power paths. Use USB alone for the first setup; check DC polarity before any adapter connection.
```

### Pin conflicts to understand

Headers expose existing electrical nets; they do not create extra GPIO. GPIO4–18 are largely occupied by the camera. GPIO19/20 are used by the display and cannot simultaneously provide native USB. GPIO35–37 are reserved by Octal PSRAM on this N16R8 configuration. Remove the TF card for the display and audio lessons: its GPIO38/39/40 overlap with backlight and audio.

The “Shield only / modules sold separately” footer in individual Shield reference images describes that separate listing. Your kit includes the parts shown on its own package picture.


## ESP32-S3 CAM N16R8 and GC0308 user manual


```{figure} ../../_static/approved/kit11/12_ESP32S3_CAM_Development_Board.png
:alt: ESP32-S3 CAM N16R8 development board with GC0308.
:width: 760px
:align: center

ESP32-S3 CAM N16R8 development board with GC0308.
```


### Mainboard specifications

| Item | Specification |
|---|---|
| MCU | ESP32-S3, dual-core Xtensa LX7, up to 240 MHz |
| Flash / PSRAM | 16 MB Flash / 8 MB Octal PSRAM; N16R8 configuration |
| Wireless | 2.4 GHz 802.11b/g/n Wi-Fi and Bluetooth 5 LE |
| Camera interface | 8-bit parallel DVP plus SCCB control |
| USB ports | CH343 USB-UART for flashing/logging, and a separate native USB port |
| Native USB signals | GPIO19 D−, GPIO20 D+; occupied by LCD in these projects |
| Storage slot | MicroSD/TF; not used with the supplied LCD/audio firmware |
| User controls | BOOT GPIO0, RESET |
| Onboard RGB | WS2812 on GPIO48; shared with the external strip in the 11-item firmware |
| Supply regulation | 3.3 V main supply, dedicated 1.5 V / 2.8 V camera rails according to supplied board material |
| Development | Supplied projects use ESP-IDF 6.1.x; Arduino requires separately compatible board and library settings |

Use a known data cable, identify the CH343 serial port in Device Manager and install the manufacturer's CH343 driver if required. On this hardware the two USB-C sockets have different functions. A charge-only cable may power the board while exposing no serial port.

### GC0308 camera specifications and operating modes

| Item | Specification / project setting |
|---|---|
| Sensor | GC0308 color CMOS, VGA class |
| Maximum array/output resolution in driver | 640 × 480 pixels, about 0.3 MP |
| Optical format in driver reference | 1/6.5 inch |
| Output formats in Espressif driver | YUV/YCbCr422, raw Bayer, RGB565, grayscale |
| Sensor ID in the local validated unit | PID 0x009b |
| External clock configured by projects | 20 MHz |
| 4-item preview application | RGB565 240 × 240, two PSRAM framebuffers |
| XiaoZhi voice/vision application | RGB565 640 × 480, one PSRAM framebuffer; software JPEG encoding for vision |
| JPEG | GC0308 is used in RGB565 mode here; JPEG is produced in software when needed |

These operating modes come from the supplied code. They are not a guarantee that any camera with a similar ribbon connector is interchangeable. Lens field of view, focus distance and complete sensor electrical limits are not specified in the supplied board material and are not invented here. For chip-level electrical limits use the [ESP32-S3 datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf); camera support is documented by the [Espressif camera driver](https://components.espressif.com/components/espressif/esp32-camera/versions/2.1.8/readme).


```{figure} ../../_static/approved/kit3/ESP32-S3_完整丝印_俯视图.png
:alt: Mainboard silkscreen reference: locate the buttons, USB ports and header labels.
:width: 760px
:align: center

Mainboard silkscreen reference: locate the buttons, USB ports and header labels.
```

### Camera pin map

| Signal | GPIO |
|---|---|
| D0 / D1 / D2 / D3 | 11 / 9 / 8 / 10 |
| D4 / D5 / D6 / D7 | 12 / 18 / 17 / 16 |
| XCLK / PCLK | 15 / 13 |
| VSYNC / HREF | 6 / 7 |
| SCCB SDA / SCL | 4 / 5 |
| PWDN / RESET | No GPIO assigned; board-level connection |

The camera ribbon normally arrives connected. If reseating is needed, disconnect power, release the latch, align the ribbon contacts to the connector contacts, insert straight and close the latch. Do not force an inverted ribbon.

### Buttons and first recovery

RESET restarts the board. BOOT has two roles: holding it during reset enters the ROM downloader; during normal operation it performs the application's function. In live preview a short press switches RGB565 byte order. In XiaoZhi it starts/stops conversation; pressing while the application is starting enters Wi-Fi configuration. Do not hold BOOT during every normal power-up.


## Display specifications

The supplied ST7789 display is a 1.54-inch, 240 × 240 RGB565 SPI module. VCC is 3.3 V. The firmware uses SPI clock GPIO19, MOSI20, RST21, DC47, CS45 and **BL38 on LCD2**. The preview application uses 40 MHz SPI, a 180-degree image rotation and an 80-row controller offset matched to this panel.

```{figure} ../../_static/approved/kit11/08_Camera_LCD.png
:alt: Camera and LCD application reference. The supplied firmware uses LCD2 / BL38.
:width: 760px
:align: center

Camera and LCD application reference. The supplied firmware uses LCD2 / BL38.
```
## Audio module specifications

INMP441 is a 3.3 V digital I²S microphone, using WS1, SCK2 and SD42, with L/R grounded for the left channel. MAX98357A converts I²S audio to speaker output, using LRC41, BCLK40 and DIN39. Its dedicated Shield supply is 3.3 V. The supplied speaker is labeled 8 Ω / 3 W; that label does not establish 3 W output from this supply. The speaker connects across amplifier + and −.

```{figure} ../../_static/approved/kit11/04_Audio_Display.png
:alt: Microphone, amplifier and LCD interfaces. The modules are included in this kit; the footer describes a separately sold Shield.
:width: 760px
:align: center

Microphone, amplifier and LCD interfaces. The modules are included in this kit; the footer describes a separately sold Shield.
```

## Peripheral specifications and operating limits

| Peripheral | Used for | Application configuration |
|---|---|---|
| SG90 | Move a lightweight horn | Projects 2, 3 and 5: 3.3 V supplied-unit unloaded test; GPIO14, 50 Hz PWM; 0–180 degree commands map to 500–2500 µs; begin unloaded at 60/90/120 degrees |
| DHT11 carrier | Room temperature and relative humidity | Project 5 integrated firmware: 3.3 V; DATA GPIO3; one sample about every 3 seconds; checksum and freshness checks |
| Ultrasonic module, 3.3–5 V-compatible variant | Distance to a flat target | Project 4: 3.3 V; TRIG48 / ECHO46 direct; software accepts 2–400 cm; echo wait at most 50 ms |
| Eight-pixel WS2812 strip | All-pixel or single-pixel color | Projects 1 and 5: 3.3 V; DIN48; indices 0–7; RGB arguments 0–255 scaled to a maximum 64/255 per channel |

These are application settings, rather than a guarantee of accuracy, mechanical travel or supply current for every module variant. Step 2 shows the Project 5 factory wiring; Project 1–4 diagrams appear with their tests in Step 3. **GPIO48 has one peripheral owner per firmware; GPIO0 remains the BOOT listening button.** All supplied peripherals use Shield 3V3 and common ground in this guide.

**Continue:** [Step 2 — Connect your hardware](connections.md).
