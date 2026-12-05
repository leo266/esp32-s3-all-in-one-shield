# 11-item AIoT Control Kit

**Factory firmware is preinstalled:** voice, camera conversation and peripheral MCP control. Follow Steps 1–3 to start using your kit. Use Step 4 only if the firmware is missing, needs recovery/updating, or you want to inspect its source.

```{figure} ../../_static/approved/kit11/主图.png
:alt: The 11-item package. Identify your parts before connecting power.
:width: 760px
:align: center

The 11-item package. Identify your parts before connecting power.
```

**Five projects:** Project 1 tests the RGB strip; Project 2 tests the servo; Project 3 tests camera conversation with the servo; Project 4 tests the ultrasonic sensor; Project 5 combines the RGB strip, servo, DHT11, camera and regular XiaoZhi conversation. The kit ships with **Project 5 integrated firmware already installed**, so most customers can start at {ref}`Project 5 in Step 3 <kit11-project5>`. Step 2 shows Project 5 wiring; each other project's own wiring appears beside its test in Step 3.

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
