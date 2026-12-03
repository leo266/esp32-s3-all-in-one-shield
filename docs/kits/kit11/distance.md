# Demo 3: measure distance with HC-SR04

Use the AIoT11 application and a large, flat target facing the sensor. This is a demonstration of distance measurement, with practical limits from target shape, direction and ambient conditions.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_超声波测距_英文应用场景_v1.png
:alt: Illustrated distance query. Compare your own result with a ruler; artwork numbers are examples.
:width: 760px
:align: center

Illustrated distance query. Compare your own result with a ruler; artwork numbers are examples.
```

## 1. Connect TRIG and protect ECHO

With all power off, connect HC-SR04 VCC to regulated **5 V**, GND to common ground, and TRIG to **GPIO43 / TX0 at the mainboard**. The Shield UART header marked TX is GPIO17 and is already used by the camera, so it is not this connection.

Connect ECHO to **GPIO46 through a voltage divider**, as shown. A classic HC-SR04 ECHO output is 5 V; the ESP32 input uses 3.3 V logic.

```{figure} ../../_static/diagrams/echo-divider.svg
:alt: ECHO divider: 1 kΩ between sensor ECHO and input junction, 2 kΩ from junction to ground.
:width: 760px
:align: center

ECHO divider: 1 kΩ between sensor ECHO and input junction, 2 kΩ from junction to ground.
```

The divider gives approximately 3.33 V from a 5 V ECHO. A suitable level shifter is an alternative. If your HC-SR04 variant does not recognize 3.3 V TRIG, add an appropriate 3.3 V to 5 V trigger buffer. GPIO46 is input-only, which fits ECHO.

## 2. Place a target and ask

Power on and wait for standby. Put a flat book or board approximately 20–30 cm in front of the two transducers, facing them squarely. Say “Use the ultrasonic sensor to measure the distance in centimeters.” The agent should call **`self.ultrasonic.read_distance`**.

Move the target farther away, measure its position with a ruler and request another reading. The reported distance should change in the same direction. Do not use an angled cloth or tiny object for the first check; these can return a poor echo.

## 3. Understand limits and errors

The software uses a nominal 343 m/s sound speed and accepts 2–400 cm. These bounds are not a guarantee of accuracy throughout that range. Its worker pauses 250 ms between cycles, bounds its echo wait at 35 ms and rejects samples older than 1.5 seconds. Missing/out-of-range echoes return errors rather than 0 cm.

Move the target away or to an angle and repeat. An explicit missing-echo error is preferable to an invented distance. Power off before changing or disconnecting ECHO wiring.

The AIoT11 application disables UART0 logs because GPIO43 is TRIG. CH343 still supports ROM flashing. Boot/download traffic may briefly pulse TRIG before the application starts; it is not a measurement. Do not re-enable UART0 logs while using this pin plan.

[Next: eight-pixel RGB strip](rgb.md)
