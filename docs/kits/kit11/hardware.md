# 11-item kit hardware manual

Before connecting power, identify the parts and read the connector names. This page includes the full common hardware reference for this kit.

```{figure} ../../_static/approved/kit11/主图.png
:alt: Parts supplied with the 11-item kit.
:width: 760px
:align: center

Parts supplied with the 11-item kit.
```

```{include} ../../_shared/shield.md
```

```{include} ../../_shared/board.md
```

## Supplied display

The ST7789 module is a 1.54-inch, 240 × 240 color SPI display. Connect it to **LCD2, BL38**. The supplied projects use SCL19, SDA20, RST21, DC47, CS45 and BL38. VCC is 3.3 V. Labels SCL and SDA refer to SPI clock and data on this module.

```{figure} ../../_static/approved/kit11/08_Camera_LCD.png
:alt: Camera and display application reference. Use LCD2 / BL38 for the supplied firmware.
:width: 760px
:align: center

Camera and display application reference. Use LCD2 / BL38 for the supplied firmware.
```

## Supplied audio modules

The INMP441 is a digital I²S microphone. Use 3.3 V, WS1, SCK2, SD42 and ground L/R for the left channel. The MAX98357A amplifier uses the dedicated Shield 3.3 V connector, LRC41, BCLK40 and DIN39. Connect the speaker only across amplifier + and −. The speaker label is 8 Ω / 3 W; this does not specify the output power available from a 3.3 V supply. Start at low volume.

```{figure} ../../_static/approved/kit11/04_Audio_Display.png
:alt: Identify microphone, amplifier and display headers. The modules shown are included in this kit; the footer describes the Shield sold separately.
:width: 760px
:align: center

Identify microphone, amplifier and display headers. The modules shown are included in this kit; the footer describes the Shield sold separately.
```

## The four extra peripherals

| Part | What you will use it for | Interface in this firmware |
|---|---|---|
| SG90 micro servo | Move a lightweight unloaded horn | 50 Hz PWM, signal GPIO14, external 5 V |
| DHT11 carrier | Read room temperature and relative humidity | DATA GPIO3, 3.3 V supply and pull-up |
| HC-SR04 | Demonstrate distance to a large flat target | TRIG GPIO43 / TX0, ECHO GPIO46 via divider, 5 V supply |
| Eight-pixel WS2812 strip | Set all pixels, one pixel or off | DIN GPIO48, external 5 V; onboard RGB mirrors pixel 0 |

The [peripheral connection lesson](mcp.md) shows the exact supplies, ECHO divider and pin conflicts. Its pin table is the wiring authority for this firmware. Product application artwork illustrates use cases and may show a different wire routing.

Continue with [power-off assembly](../../guides/assembly.md), then return to your kit lesson.
