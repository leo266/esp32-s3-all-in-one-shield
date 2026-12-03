# 11-item AIoT Control Kit

Use voice commands to move the servo, read two sensors and control eight RGB pixels.

```{figure} ../../_static/approved/kit11/主图.png
:alt: The 11-item kit: check these parts against your package.
:width: 760px
:align: center

The 11-item kit: check these parts against your package.
```

**In the box:** Everything in the 7-item kit, plus SG90 servo, DHT11 module, HC-SR04 and eight-pixel RGB strip.

The camera and mainboard count as one assembly. Module pigtails belong to their modules. The picture defines the kit contents; extra jumper wires, a separate regulated 5 V supply and level-conversion parts for external loads may be required. You do not need to buy the smaller kits separately.

1. [Read the complete hardware manual](hardware.md).
2. [Connect the four peripherals and activate](mcp.md).
3. [Try the servo](servo.md).
4. [Read temperature and humidity](environment.md).
5. [Measure distance](distance.md).
6. [Control the RGB strip](rgb.md).
7. [Combine voice, vision and hardware](combined.md).

[Install the matched firmware online](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11) after checking the hardware. The installer downloads and verifies the image for you. Read the [installation steps](../../guides/web-flash.md) before connecting.

```{toctree}
:maxdepth: 1

hardware
mcp
servo
environment
distance
rgb
combined
```

[Complete source and firmware](../../downloads.md) · [Help with a problem](../../guides/troubleshooting.md)
