# Demo 1: move the SG90 servo

Use the **AIoT11 firmware**, already connected to Wi-Fi and bound to your agent. Keep the horn unloaded for the first test. One tool command changes the target angle; this servo provides no shaft-position feedback to the ESP32.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_温湿度与舵机_英文应用场景_v1.png
:alt: Illustrated servo and room-sensor use. Begin with small unloaded movements.
:width: 760px
:align: center

Illustrated servo and room-sensor use. Begin with small unloaded movements.
```

## 1. Connect before applying power

Connect signal to **GPIO14**, servo power to a suitable external regulated **5 V**, and servo ground to the shared ESP32/external-supply ground. Read the servo labels or its verified cable pinout. Do not power it from a Signal / 3.3 V / GND row. Keep the display and audio connections unchanged.

## 2. Try three positions

Power the assembly and wait for standby. Say **Hi ESP**, then “Move the servo to 60 degrees.” Watch the horn, then ask for 90 degrees and 120 degrees. Allow each move to finish before the next command. Keep fingers and loose wires away from the horn.

| Spoken request | Device operation | Check yourself |
|---|---|---|
| Move the servo to 60 degrees | `self.servo.set_angle`, angle 60 | Horn changes direction toward the first position |
| Move the servo to 90 degrees | Same tool, angle 90 | Horn returns toward its center |
| Move the servo to 120 degrees | Same tool, angle 120 | Horn moves to the other side |
| What angle did you command? | `self.servo.get_angle` | Response matches the last command |

The firmware uses 50 Hz PWM and maps 0–180 to 500–2500 µs. Different SG90 clones can reach their mechanical stops before the commanded endpoint. Use the middle range first and stop if the horn is blocked or the servo strains.

## 3. Understand the result

The returned angle is the last **commanded** value. If it says 90 while the servo is disconnected, that value is still not a measured shaft angle. A text reply saying “done” also needs the visible movement check.

If nothing moves, disconnect power and check GPIO14, common ground, the 5 V supply and whether the agent actually called the servo tool. If the board resets when the servo starts, inspect the power arrangement rather than increasing software retries. End the test at 90 degrees and remove power before fitting a mechanism.

[Next: room temperature and humidity](environment.md)
