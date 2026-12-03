# Demo 4: control the eight-pixel RGB strip

Use the AIoT11 application. The strip has **eight addressable WS2812 pixels**, numbered **0–7**. You can change the whole strip, one pixel, or switch it off without reinstalling firmware.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_RGB灯带_英文应用场景_v1.png
:alt: Illustrated strip commands. The firmware controls eight pixels and limits channel brightness.
:width: 760px
:align: center

Illustrated strip commands. The firmware controls eight pixels and limits channel brightness.
```

## 1. Connect power and the data input

With all power off, connect the strip 5V to a suitable external regulated **5 V** supply, GND to common ground and **DIN to GPIO48**. Read DIN/DOUT or the strip arrows: send data into DIN. The Signal / 3.3 V / GND rows are not the strip's 5 V power source.

Use a suitable 3.3 V to 5 V logic buffer if needed for reliable data recognition; a 74AHCT125 powered at 5 V is one example. Keep wires short and use appropriate supply decoupling and a small series data resistor where needed. Do not connect an external output to the same data line.

## 2. Set all pixels

Power on and wait for standby. Say “Set all eight strip LEDs to red.” The agent should call **`self.strip.set_color`** with red=255, green=0, blue=0. Then try green and blue. Check all eight pixels rather than only the first one.

## 3. Change one pixel

Say “Set strip pixel index 3 to blue.” The tool **`self.strip.set_pixel`** should change the **fourth** LED, leaving the other seven at their previous color. Repeat with index 0 and index 7 to check both ends.

## 4. Switch the strip off

Say “Turn the LED strip off.” The tool **`self.strip.off`** should darken all eight LEDs. The strip also starts off after a restart.

## What to expect

RGB tool arguments run from 0–255, but the firmware scales output to a maximum 64/255 per channel to reduce load. That limit does not establish a guaranteed power-supply current. Pixels use GRB on the data wire; tool arguments remain RGB.

GPIO48 also feeds the mainboard's RGB LED, which mirrors strip pixel 0. The old automatic status LED driver is disabled so it cannot compete with your strip commands. The display remains on **BL38**, so strip changes do not need to change the LCD wiring.

If colors flicker or only part of the strip responds, power off and check DIN orientation, shared ground, data-level buffering, supply quality and that exactly eight pixels are connected. End the test with the strip off.

[Next: combine voice, vision and hardware](combined.md)
