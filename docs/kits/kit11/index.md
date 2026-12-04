# 11-item AIoT Control Kit

**Factory firmware is preinstalled:** voice, camera conversation and peripheral MCP control. Follow Steps 1–3 to start using your kit. Use Step 4 only if the firmware is missing, needs recovery/updating, or you want to inspect its source.

```{figure} ../../_static/approved/kit11/主图.png
:alt: The 11-item package. Identify your parts before connecting power.
:width: 760px
:align: center

The 11-item package. Identify your parts before connecting power.
```

**Two peripheral applications:** RGB firmware uses RGB48 + servo14 + DHT11 DATA3; ultrasonic firmware uses TRIG48/ECHO46 + servo14 + DHT11 DATA3. Both keep BOOT listening, voice and camera conversation. Follow the matching wiring and tests; switch images in Step 4 to use the other GPIO48 device.

**In the box:** All-in-One Shield, ESP32-S3 CAM with GC0308, ST7789 display, INMP441 microphone, MAX98357A amplifier, speaker, USB-C data cable, SG90 servo, DHT11, HC-SR04 and eight-pixel WS2812 strip.

1. [Step 1 — Know the Shield and ESP32-S3 CAM](hardware.md).
2. [Step 2 — Connect the hardware](connections.md).
3. [Step 3 — Use and test the kit](functions.md).
4. [Step 4 — Restore firmware and download source](firmware.md).

```{toctree}
:maxdepth: 1

hardware
connections
functions
firmware
```
