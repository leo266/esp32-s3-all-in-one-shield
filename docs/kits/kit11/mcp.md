# Connect and control all four AIoT peripherals

This lesson uses the **AIoT11** firmware (`gotry-shield-aiot11` source variant), built specifically for the 11-item kit. It preserves the microphone, amplifier, camera and LCD wiring. All four extra peripherals have device-side MCP tools. You need extra hookup wires, an appropriate regulated 5 V supply and level-conversion parts in addition to the pictured kit.


```{figure} ../../_static/approved/kit11/11_GPIO_Sensor_Expansion.png
:alt: Peripheral expansion reference. Use the unified pin allocation below rather than inferred artwork wire positions.
:width: 760px
:align: center

Peripheral expansion reference. Use the unified pin allocation below rather than inferred artwork wire positions.
```

## 1. Use the unified pin allocation

| Hardware | Signal | GPIO | Supply |
|---|---|---|---|
| SG90 servo | Signal | 14 | External regulated 5 V |
| DHT11 module | DATA / OUT | 3 | 3.3 V |
| HC-SR04 | TRIG | 43 / TX0 on the mainboard | External regulated 5 V |
| HC-SR04 | ECHO | 46 through a 5 V → 3.3 V divider | Common ground |
| 8-LED WS2812 strip | DIN | 48 through a suitable logic-level buffer when needed | External regulated 5 V |

**All grounds must be connected.** The side Signal / 3.3 V / GND headers provide 3.3 V, not a 5 V servo/strip supply. Identify wires from module labels, not color alone.

GPIO43 is the mainboard's **TX0** pin at the mainboard header/socket, not the Shield UART expansion TX17. Use an accessible TX0 connection or an appropriate header breakout. GPIO46 is input-only and is used only for ECHO. Do not substitute GPIO35–37 because they belong to Octal PSRAM.

The display stays at SCL19, SDA20, RST21, DC47, CS45 and BL38. The microphone stays at WS1, SCK2, SD42; the amplifier stays at LRC41, BCLK40, DIN39.

### Two deliberate shared-pin choices

GPIO48 drives the external strip and the mainboard's existing WS2812 input. The onboard RGB mirrors external pixel 0; the firmware disables the old automatic RGB status driver so that two drivers never compete. Use the LCD for conversation state. Connect the strip to **DIN**, not DOUT.

GPIO43 normally transmits UART0 logs to the CH343. In this variant it becomes HC-SR04 TRIG. **The application UART console and bootloader logs are disabled**, preserving flashing through CH343 without continuously triggering the sensor. ROM download/boot traffic can still pulse TX0 before the application takes control. This is harmless to the sensor, but is not a distance measurement. Do not enable UART0 logging without re-planning TRIG. Do not attach a second output driver to TX0.

## 2. Connect the DHT11

Disconnect all power. Read the module's **+ / OUT / −** or **VCC / DATA / GND** labels. Connect VCC to 3.3 V, DATA to GPIO3 and GND to GND. The three-pin carrier normally includes a DATA pull-up; verify it. If absent, add approximately 4.7–10 kΩ from DATA to 3.3 V. Do not pull DATA to 5 V.


```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_温湿度与舵机_英文应用场景_v1.png
:alt: Illustrated temperature/humidity and servo use. Use the pin table above for actual connections.
:width: 760px
:align: center

Illustrated temperature/humidity and servo use. Use the pin table above for actual connections.
```


GPIO3 is a strapping-related pin. The DHT pull-up can affect the JTAG source selection, so this allocation is for the supplied application, not a promise of simultaneous external JTAG use. The firmware waits at startup, samples every three seconds, checks all 40 bits and the checksum, and reports errors instead of a fabricated value.

## 3. Connect HC-SR04 with an ECHO divider

Connect VCC to regulated 5 V, GND to common GND and TRIG to GPIO43. A classic HC-SR04 ECHO is a 5 V output and must not be connected directly to the ESP32 input.


```{figure} ../../_static/diagrams/echo-divider.svg
:alt: Connect the 1 kΩ upper resistor and 2 kΩ lower resistor as shown. All grounds join.
:width: 760px
:align: center

Connect the 1 kΩ upper resistor and 2 kΩ lower resistor as shown. All grounds join.
```


This divider gives approximately 3.33 V from a 5 V ECHO. Place the lower resistor between the junction and ground. Use a level shifter instead if preferred. If a particular module does not accept 3.3 V on TRIG, use a suitable 3.3 V → 5 V logic buffer there too.

The firmware sends a 10 µs trigger, waits at most 35 ms in its sensor task and converts pulse duration to centimeters using a nominal 343 m/s sound speed. The accepted demonstration range is 2–400 cm; target shape, alignment and ambient temperature affect the result. A timeout or out-of-range result is an error, not 0 cm.

## 4. Connect the SG90

Connect the servo signal to GPIO14, power to the external 5 V supply and ground to the common ground. Do not power the servo from 3.3 V. The firmware uses a 50 Hz PWM command, mapping 0–180 degrees to 500–2500 µs and starting at 90 degrees. Mechanical clones differ; begin unloaded with 60°, 90° and 120°, and avoid forcing the end stops.

The returned angle is the **last commanded angle**, not a measured shaft position. An obstructed servo can fail to reach it even when the tool call returns successfully.

## 5. Connect the eight-LED strip

Connect strip 5V and GND to the external supply and DIN to GPIO48. A 74AHCT125 powered at 5 V is a suitable example of a 3.3 V → 5 V data buffer; use it if the strip does not reliably recognize the ESP32 signal. A small series data resistor near the buffer and suitable supply decoupling can improve wiring robustness.

Exactly eight pixels are configured, in GRB wire order. The public tool arguments are RGB 0–255, scaled internally to a maximum of 64/255 per channel to reduce load. For example, asking for red 255 produces a limited red output of 64, not maximum electrical brightness. Do not infer a guaranteed supply current from this software limit. The strip starts off and keeps the last commanded color until another command or restart.

## 6. Flash and activate

Open [opendot Web Flasher — 11-item AIoT](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11), read its engineering-build notice and follow the [online installation steps](../../guides/web-flash.md). The site checks the firmware hash before installation. Reset when installation completes. The matching merged BIN and complete source are also in [Downloads](../../downloads.md). Do not use the older v2.5.3 peripheral-control image for this lesson; it lacks DHT11, HC-SR04 and external strip tools.

Complete [XiaoZhi registration and binding](../../guides/xiaozhi.md), then test a greeting and [camera conversation](../../guides/vision.md). These are device-side tools carried through the existing XiaoZhi connection. You do not need to register a separate internet MCP endpoint or paste an external MCP access token for the supplied peripherals.

## 7. Try one tool at a time

Start with the dedicated [servo](servo.md), [temperature/humidity](environment.md), [distance](distance.md) and [RGB](rgb.md) lessons. These are four demonstrations in the same AIoT11 image, so you do not reflash between them. Then try the [combined lesson](combined.md).

| Ask the assistant | Device tool | Expected observation |
|---|---|---|
| “Move the servo to 60 degrees.” | self.servo.set_angle, angle 0–180 | Servo moves toward that position |
| “What angle did you command?” | self.servo.get_angle | Last commanded number |
| “Read the real room temperature and humidity.” | self.environment.read | Celsius, relative humidity %, age_ms, or explicit error |
| “Measure the distance in centimeters.” | self.ultrasonic.read_distance | distance_cm and age_ms, or explicit error |
| “Set all eight strip LEDs to red.” | self.strip.set_color | red=255, green=0, blue=0; eight red LEDs |
| “Set strip pixel index 3 to blue.” | self.strip.set_pixel | The fourth LED changes; others keep their color |
| “Turn the strip off.” | self.strip.off | Eight LEDs off |
| “Look at the object in front of you.” | self.camera.take_photo | Capture and cloud visual response |

Pixel numbering is **0–7**. Ask explicitly for a device sensor reading so that the agent does not answer from weather information or general knowledge. DHT11 samples older than six seconds and ultrasonic samples older than 1.5 seconds are rejected. A failed latest sample also produces an error even if an older successful value exists.

If the model describes an action without calling the tool, update the role instruction to require device tools, check device association and reconnect so the server refreshes its tool list. A tool appearing in a list proves registration only; compare every command with actual hardware.

## 8. Build the dedicated source

In the complete AIoT source package, open an ESP-IDF 6.1 terminal and run:

```powershell
.\build.cmd
.\flash.cmd COM9
```

The canonical variant command is:

```text
python scripts/build.py gotry-shield-aiot11 --name gotry-shield-aiot11 --language en-US --wake-word hiesp
```

The new board is in `main/boards/gotry-shield-aiot11/`. `config.h` owns the pin map; `aiot_peripherals.h/.cc` own sensor sampling and the new MCP tools; `sensor_decode.h` holds checksum/range/brightness logic. `compact_wifi_board_s3cam.cc` preserves camera, display and audio and retains the servo tools. The original board implementation remains available separately.

## Acceptance and release scope

This variant is supplied with its build record and decoder checks in [Validation](../../validation.md). A successful compiler run is not a physical acceptance test. Before customer shipment, check all four peripherals, voice and camera together with the exact wiring above, unplugged-sensor error cases, restart, and repeated sampling while the device speaks. Record the physical result for your production batch.
