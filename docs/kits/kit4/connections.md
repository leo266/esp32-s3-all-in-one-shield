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

```{figure} ../../_static/approved/kit4/08_Camera_LCD.png
:alt: Check the LCD connection before applying power. The preview scene illustrates the camera display function.
:width: 760px
:align: center

Check the LCD connection before applying power. The preview scene illustrates the camera display function.
```

## Final connection check and USB power

1. Confirm there are no shifted headers, loose power leads or exposed connections touching metal.
2. Connect the mainboard's **CH343 USB-C** socket to the computer using a data cable.
3. For the initial board setup, use USB alone. The Shield DC input is 7–12 V; verify the actual adapter polarity before any later DC use. Do not assume USB/DC power isolation.
4. On Windows, note the newly appearing CH343 port under Device Manager → Ports (COM & LPT). A charge-only cable can supply power without creating a serial port.

**The factory firmware is already installed. Continue with Step 3 to use it; do not reinstall firmware for a normal first start.**

**Continue:** [Step 3 — Use and test your kit](functions.md).
