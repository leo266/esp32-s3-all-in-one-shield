# Step 3 — Test the factory live camera preview

**This kit ships with the live-preview firmware already installed. Start here after connecting the hardware. No Wi-Fi, account or flashing is needed for normal first use.** If the program is absent, or the board was used for another application, [go to Step 4](firmware.md) to restore it, then return here.

## 3.1 Power on and find the live picture

1. Check the LCD is on LCD2 / BL38 and the TF card is removed.
2. Connect the assembled kit through CH343 USB-C using the data cable.
3. Allow startup to finish. Point the lens at a book, toy or your hand under good room lighting.
4. Look for that object on the 240 × 240 display.

```{figure} ../../_static/approved/kit4/08_Camera_LCD.png
:alt: Expected factory use: the display continuously shows the camera view.
:width: 760px
:align: center

Expected factory use: the display continuously shows the camera view.
```

## 3.2 Check that capture is continuous

1. Move your hand slowly from one side of the camera view to the other.
2. Move the object closer and farther away without touching the lens.
3. Cover the lens briefly, then uncover it and allow exposure to recover.

**Expected:** the screen follows movement and responds to the light change. A single frozen frame is not a successful live-preview test.

## 3.3 Check color and orientation

Point the camera at red, green and blue objects. If the byte order produces incorrect colors, short-press BOOT once and compare again. The byte-order choice resets at restart. The supplied panel configuration rotates the view 180 degrees; orient the assembled display accordingly.

## 3.4 Restart and check again

Press RESET once with BOOT released. Confirm that moving images return without an internet connection. Do not hold BOOT during a normal restart because that requests the ROM downloader.

| What you see | What to check |
|---|---|
| Backlight is off | LCD2 / BL38, 3.3 V and GND |
| White screen | SPI pin names, connector orientation and matched application |
| Screen works but capture fails | With power disconnected, inspect the camera ribbon and latch |
| Image stops or board resets | USB data cable, power stability and loose connections |
| Different application starts | Restore the live-preview image in Step 4 |

An optional serial monitor at 115200 can show frame/error counters. This program displays locally; it does not stream to a phone or save to TF.

**Continue:** [Step 4 — Restore firmware or inspect the source](firmware.md).
