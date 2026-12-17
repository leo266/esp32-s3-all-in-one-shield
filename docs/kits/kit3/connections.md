# Step 2 — Connect your hardware

Disconnect USB, the DC adapter and external peripheral power before moving a module or wire. Work on a clean, nonconductive surface.

## 2.1 Install the camera and fit the ESP32 mainboard onto the Shield

If the camera is already fitted securely, leave it connected.

1. With power disconnected, open the camera connector latch.
2. Insert the ribbon end **fully and straight**, parallel to the board. Keep both edges at the same depth; do not leave a long contact section exposed or insert it at an angle.
3. Close the latch without shifting the ribbon.
4. Match **5V, 3V3 and GND** and align **both 20-pin rows**, then press the ESP32 mainboard evenly into the Shield.

```{figure} ../../_static/assembly/kit3-assembly-v1.gif
:alt: Install the camera, fit the ESP32 mainboard onto the Shield, then insert the CH343 USB-C cable.
:width: 1000px
:align: center

Install the camera, fit the ESP32 mainboard onto the Shield, then insert the CH343 USB-C cable.
```

[Open the animation with playback controls](../../_static/assembly/kit3-assembly-v1.mp4).

```{figure} ../../_static/annotated/hardware-connect.svg
:alt: Locate CH343 USB-C, RESET, BOOT and the LCD2 / BL38 position.
:width: 760px
:align: center

Locate CH343 USB-C, RESET, BOOT and the LCD2 / BL38 position.
```

## Final connection check and USB power

1. Confirm there are no shifted headers, loose power leads or exposed connections touching metal.
2. Connect the mainboard's **CH343 USB-C** socket to the computer using a data cable.
3. For the initial board setup, use USB alone. The Shield DC input is 7–12 V; verify the actual adapter polarity before any later DC use. Do not assume USB/DC power isolation.
4. On Windows, note the newly appearing CH343 port under Device Manager → Ports (COM & LPT). A charge-only cable can supply power without creating a serial port.

**Continue:** [Step 3 — Use and test your kit](functions.md).
