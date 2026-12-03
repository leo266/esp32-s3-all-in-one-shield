## All-in-One Shield V1.0 user manual

The Shield is an expansion and power-distribution board. The ESP32-S3 mainboard runs the program; the Shield brings its signals to convenient connectors. It has no separate Wi-Fi processor, camera or USB socket.

![Shield connector overview](../../_static/images/shield-map.jpg)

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

The regulator's chip rating does not establish the board's continuous usable output current. Keep external loads within the actual supply and thermal capability. Use a separate regulated 5 V supply for the SG90 and RGB strip, with common ground.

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

### Pin conflicts to understand

Headers expose existing electrical nets; they do not create extra GPIO. GPIO4–18 are largely occupied by the camera. GPIO19/20 are used by the display and cannot simultaneously provide native USB. GPIO35–37 are reserved by Octal PSRAM on this N16R8 configuration. Remove the TF card for the display and audio lessons: its GPIO38/39/40 overlap with backlight and audio.
