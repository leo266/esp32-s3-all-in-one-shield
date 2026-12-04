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
## 2.4 Locate the GPIO pins and connect the four peripherals

The pictures below show the exact signal assignments used by the preinstalled **AIoT11** application. Keep the LCD, microphone and amplifier connections from Sections 2.2–2.3 in place. **Turn off USB, DC and external power before inserting any wire.**

Have individual jumper leads, a suitable regulated external **5 V** supply, **1 kΩ and 2 kΩ resistors** for ECHO, and a suitable pass-through/stacking breakout for the mainboard **TX0** connection ready. A 3.3 V → 5 V strip-data buffer may also be needed. Check which wiring accessories are supplied with your package before starting.

### Find the physical pins first

Orient the Shield with **LCD1/LCD2 at the top** and the **DC socket at the bottom**. Locate the numbered row, then use the pin in its **S** column. The diagram highlights the actual header positions in the approved board reference image.

```{figure} ../../_static/diagrams/kit11-gpio-locations.png
:alt: Physical positions of GPIO3, GPIO46 and GPIO14 on the left signal bank, GPIO48 on the right, and mainboard TX0 GPIO43.
:width: 1000px
:align: center

Find the circled pin by its printed row number. GPIO43 is at the mainboard TX0 connection, not the bottom UART TX17 header.
```

{download}`Open the GPIO location diagram as a scalable SVG <../../_static/diagrams/kit11-gpio-locations.svg>`.

The left GPIO bank is **G / 3V3 / S** from left to right. The right bank is **S / 3V3 / G**. In these side rows, black is **GND**, red is **3.3 V**, and blue is the numbered **GPIO signal**. The wire colors in the diagrams are visual aids; identify the real module leads by their labels.

### Match each peripheral to its signal

```{figure} ../../_static/diagrams/kit11-wiring-overview.png
:alt: Signal map linking SG90 to GPIO14, DHT11 to GPIO3, HC-SR04 TRIG to GPIO43 and divided ECHO to GPIO46, and RGB DIN to GPIO48.
:width: 1000px
:align: center

The complete signal map. The four detailed diagrams below also show every module's power and ground connections.
```

{download}`Open the complete connection map as a scalable SVG <../../_static/diagrams/kit11-wiring-overview.svg>`.

| Hardware | Signal | GPIO | Supply |
|---|---|---|---|
| SG90 servo | Signal | 14 | External regulated 5 V |
| DHT11 module | DATA / OUT | 3 | 3.3 V |
| HC-SR04 | TRIG | 43 / TX0 on the mainboard | External regulated 5 V |
| HC-SR04 | ECHO | 46 through a 5 V → 3.3 V divider | Common ground |
| 8-LED WS2812 strip | DIN | 48 through a suitable logic-level buffer when needed | External regulated 5 V |

**All grounds must be connected.** The side Signal / 3.3 V / GND headers provide 3.3 V, not a 5 V servo/strip supply. Identify wires from module labels, not color alone.

GPIO43 is the mainboard's **TX0** pin at the mainboard header/socket, not the Shield UART expansion TX17. If the installed mainboard covers this socket, use a properly wired pass-through/stacking breakout that keeps every mainboard connection intact. Do not force a second wire beside a pin already occupying a socket. GPIO46 is input-only and is used only for ECHO. Do not substitute GPIO35–37 because they belong to Octal PSRAM.

The display stays at SCL19, SDA20, RST21, DC47, CS45 and BL38. The microphone stays at WS1, SCK2, SD42; the amplifier stays at LRC41, BCLK40, DIN39.

### Two deliberate shared-pin choices

GPIO48 drives the external strip and the mainboard's existing WS2812 input. The onboard RGB mirrors external pixel 0; the firmware disables the old automatic RGB status driver so that two drivers never compete. Use the LCD for conversation state. Connect the strip to **DIN**, not DOUT.

GPIO43 normally transmits UART0 logs to the CH343. In this variant it becomes HC-SR04 TRIG. **The application UART console and bootloader logs are disabled**, preserving flashing through CH343 without continuously triggering the sensor. ROM download/boot traffic can still pulse TX0 before the application takes control. This is harmless to the sensor, but is not a distance measurement. Do not enable UART0 logging without re-planning TRIG. Do not attach a second output driver to TX0.

## 2.5 Connect DHT11 at 3.3 V

```{figure} ../../_static/diagrams/kit11-wire-dht11.png
:alt: DHT11 DATA OUT to the S pin in Shield row 3, VCC to that row's 3V3 pin, and GND to its G pin.
:width: 1000px
:align: center

DHT11 uses all three named connections in GPIO3's side row. Use individual jumpers to match DATA, VCC and GND; the module's connector order can differ from the Shield row.
```

{download}`Download the DHT11 wiring SVG <../../_static/diagrams/kit11-wire-dht11.svg>`.

1. Find **row 3** on the left GPIO bank. Connect its blue **S** pin to DHT11 **DATA / OUT**.
2. Connect the red **3V3** pin in that row to DHT11 **VCC / +**.
3. Connect the black **G** pin in that row to DHT11 **GND / −**.
4. Check the module's printed labels again before powering it. Do not press a three-pin module straight onto a row with a different terminal order.

Disconnect all power. Read the module's **+ / OUT / −** or **VCC / DATA / GND** labels. Connect VCC to 3.3 V, DATA to GPIO3 and GND to GND. The three-pin carrier normally includes a DATA pull-up; verify it. If absent, add approximately 4.7–10 kΩ from DATA to 3.3 V. Do not pull DATA to 5 V.


```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_温湿度与舵机_英文应用场景_v1.png
:alt: Illustrated temperature/humidity and servo use. Use the pin table above for actual connections.
:width: 760px
:align: center

Illustrated temperature/humidity and servo use. Use the pin table above for actual connections.
```


GPIO3 is a strapping-related pin. The DHT pull-up can affect the JTAG source selection, so this allocation is for the supplied application, not a promise of simultaneous external JTAG use. The firmware waits at startup, samples every three seconds, checks all 40 bits and the checksum, and reports errors instead of a fabricated value.

## 2.6 Connect HC-SR04 through an ECHO divider

```{figure} ../../_static/diagrams/kit11-wire-ultrasonic.png
:alt: HC-SR04 TRIG to mainboard TX0 GPIO43, ECHO through 1 kohm to a GPIO46 junction with 2 kohm to common ground, VCC to external 5 V.
:width: 1000px
:align: center

Follow the complete HC-SR04 circuit. GPIO46 connects to the divider junction; it does not connect to the unconverted 5 V ECHO output.
```

{download}`Download the HC-SR04 wiring SVG <../../_static/diagrams/kit11-wire-ultrasonic.svg>`.

1. Connect HC-SR04 **VCC** to external regulated **+5 V** and **GND** to the shared ground.
2. Connect **TRIG** to mainboard **TX0 / GPIO43**, using the accessible breakout described above. The bottom Shield UART **TX17** is a different signal.
3. Connect HC-SR04 **ECHO** to one end of the **1 kΩ** resistor.
4. The other end of that resistor is the **junction**. Connect the junction to the blue **S** pin in the Shield's left **row 46**.
5. Connect a **2 kΩ** resistor from the same junction to **GND**. Connect external supply **−**, the sensor GND and an ESP32/Shield **G** pin together.
6. With power still off, trace ECHO → 1 kΩ → junction and junction → 2 kΩ → GND. Confirm the GPIO46 wire joins the junction.

Connect VCC to regulated 5 V, GND to common GND and TRIG to GPIO43. A classic HC-SR04 ECHO is a 5 V output and must not be connected directly to the ESP32 input.


```{figure} ../../_static/diagrams/echo-divider.svg
:alt: Connect the 1 kΩ upper resistor and 2 kΩ lower resistor as shown. All grounds join.
:width: 760px
:align: center

Connect the 1 kΩ upper resistor and 2 kΩ lower resistor as shown. All grounds join.
```


This divider gives approximately 3.33 V from a 5 V ECHO. Place the lower resistor between the junction and ground. Use a level shifter instead if preferred. If a particular module does not accept 3.3 V on TRIG, use a suitable 3.3 V → 5 V logic buffer there too.

The firmware sends a 10 µs trigger, waits at most 35 ms in its sensor task and converts pulse duration to centimeters using a nominal 343 m/s sound speed. The accepted demonstration range is 2–400 cm; target shape, alignment and ambient temperature affect the result. A timeout or out-of-range result is an error, not 0 cm.

## 2.7 Supply the servo from external 5 V

```{figure} ../../_static/diagrams/kit11-wire-servo.png
:alt: SG90 signal to the blue S pin in left row 14, power to external regulated 5 V, and ground joined to both supply negative and ESP32 GND.
:width: 1000px
:align: center

Only the servo signal uses S14. Split out the power lead to external 5 V and join the servo, supply and ESP32 grounds.
```

{download}`Download the SG90 wiring SVG <../../_static/diagrams/kit11-wire-servo.svg>`.

1. Use three individual jumper extensions to split the servo's three-position connector into separate signal, power and ground connections.
2. Connect its **signal** lead to the blue **S** pin in the Shield's left **row 14**.
3. Connect its **power / V+** lead to the external regulated **+5 V** supply.
4. Connect servo **GND**, external supply **−** and any Shield **G** pin together. The black G pin in row 14 is suitable.
5. Keep the shaft unloaded for the first test. **Do not plug the servo's entire connector onto S / 3V3 / G**, because the middle pin in that side row is 3.3 V.

Connect the servo signal to GPIO14, power to the external 5 V supply and ground to the common ground. Do not power the servo from 3.3 V. The firmware uses a 50 Hz PWM command, mapping 0–180 degrees to 500–2500 µs and starting at 90 degrees. Mechanical clones differ; begin unloaded with 60°, 90° and 120°, and avoid forcing the end stops.

The returned angle is the **last commanded angle**, not a measured shaft position. An obstructed servo can fail to reach it even when the tool call returns successfully.

## 2.8 Connect the strip DIN and external 5 V

```{figure} ../../_static/diagrams/kit11-wire-rgb.png
:alt: RGB strip DIN receives GPIO48 through a 3.3 V to 5 V data buffer where needed; strip power uses external 5 V and all grounds are joined.
:width: 1000px
:align: center

Use the input end marked DIN. The buffer is a functional block: connect its VCC and GND as labeled, and follow the pinout/enable instructions for the actual buffer you use.
```

{download}`Download the RGB strip wiring SVG <../../_static/diagrams/kit11-wire-rgb.svg>`.

1. Find **row 48** on the Shield's right GPIO bank. Its blue **S** pin is the strip-data source.
2. For the level-shifted connection shown, connect **S48 → buffer IN**, then **buffer OUT → strip DIN**. Connect the buffer **VCC to external +5 V** and **GND to common ground**. An AHCT125 gate must be enabled with **/OE low**; follow the actual board/chip pinout.
3. Connect strip **5V / VCC** to external regulated **+5 V**.
4. Connect strip **GND**, buffer GND, external supply **−** and an ESP32/Shield **G** pin together. The black G pin in right row 48 is suitable.
5. Check the **DIN** pad and the strip's printed direction before powering it. Do not identify DIN from the wire color alone. Do not use the row's red 3V3 pin to power this 5 V strip.

Connect strip 5V and GND to the external supply and DIN to GPIO48. A 74AHCT125 powered at 5 V is a suitable example of a 3.3 V → 5 V data buffer; use it if the strip does not reliably recognize the ESP32 signal. A small series data resistor near the buffer and suitable supply decoupling can improve wiring robustness.

Exactly eight pixels are configured, in GRB wire order. The public tool arguments are RGB 0–255, scaled internally to a maximum of 64/255 per channel to reduce load. For example, asking for red 255 produces a limited red output of 64, not maximum electrical brightness. Do not infer a guaranteed supply current from this software limit. The strip starts off and keeps the last commanded color until another command or restart.


## Final connection check and USB power

1. Confirm there are no shifted headers, loose power leads or exposed connections touching metal.
2. Connect the mainboard's **CH343 USB-C** socket to the computer using a data cable.
3. For the peripheral tests, power SG90, HC-SR04 and the strip from the external regulated **5 V** supply, with the shared ground already connected. DHT11 continues to use Shield **3.3 V**. Keep the external +5 V rail separate from the Shield 3V3 rail.
4. The Shield DC jack is a separate **7–12 V** input, not the external peripheral 5 V connection in these diagrams. Verify adapter polarity before any later DC use; do not assume USB/DC power isolation.
5. On Windows, note the newly appearing CH343 port under Device Manager → Ports (COM & LPT). A charge-only cable can supply power without creating a serial port.

**The factory firmware is already installed. Continue with Step 3 to use it; do not reinstall firmware for a normal first start.**

**Continue:** [Step 3 — Use and test your kit](functions.md).
