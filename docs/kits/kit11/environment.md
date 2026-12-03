# Demo 2: read DHT11 temperature and humidity

Use the same AIoT11 application. The DHT11 measures conditions near the module, while an online weather answer describes information from a backend service. Ask explicitly for the physical device sensor.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_温湿度与舵机_英文应用场景_v1.png
:alt: Illustrated local sensor query. Values in the artwork are examples, not recorded measurements.
:width: 760px
:align: center

Illustrated local sensor query. Values in the artwork are examples, not recorded measurements.
```

## 1. Wire the carrier with power off

Read the carrier's **VCC / DATA / GND** or **+ / OUT / −** labels. Connect VCC to **3.3 V**, DATA to **GPIO3** and GND to common ground. A three-pin carrier normally has a pull-up; verify it, and add about 4.7–10 kΩ from DATA to 3.3 V if absent. Never pull this ESP32 signal up to 5 V.

## 2. Request a fresh reading

Power on, wait for the assistant to reach standby and allow several seconds for the first sample. Say “Read the real device's DHT11 temperature and humidity.” The agent should call **`self.environment.read`** and report degrees Celsius and relative humidity percent from its result.

Read the reported `age_ms` if the interface exposes the tool result. The firmware samples every three seconds and rejects successful values older than six seconds. It checks the full 40-bit frame and checksum. A failed latest sample returns an error even when an earlier sample succeeded.

## 3. Compare and repeat

Place the module away from the ESP32, regulator and direct breath. Let it settle, compare with a nearby room thermometer/hygrometer if available, and repeat after several seconds. It is a room-condition demonstration; brief warm breath or handling can change the local reading.

## 4. Check a disconnected-sensor error

Turn all power off, disconnect DATA, then power back on. After the startup period, repeat the query. Expect an explicit unavailable/read error rather than a new plausible number. Power off before reconnecting. If the assistant gives a weather forecast instead, change the request to require the device tool and review the agent role.

GPIO3 has a strapping-related role affecting JTAG selection. This allocation belongs to the supplied application and does not establish simultaneous external JTAG compatibility.

[Next: ultrasonic distance](distance.md)
