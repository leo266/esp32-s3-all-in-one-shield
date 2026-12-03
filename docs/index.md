# ESP32-S3 CAM Kit Tutorials

Welcome to your All-in-One Shield learning hub. Choose the kit pictured on your package, then follow its lessons in order. Every kit uses the **ESP32-S3 N16R8 mainboard and GC0308 camera**.

::::{grid} 1 2 2 2
:gutter: 4

:::{grid-item-card} 3-item · CAM Starter Kit
:link: kits/kit3/index
:link-type: doc
:img-top: _static/images/kit3.jpg

Meet the Shield and camera mainboard. Assemble, power and prepare your development environment.
+++
Start with the hardware →
:::

:::{grid-item-card} 4-item · Camera Display Kit
:link: kits/kit4/index
:link-type: doc
:img-top: _static/images/kit4.jpg

Add a 1.54-inch display. Power on to see a live camera image, then learn to restore and build the firmware.
+++
See the camera on screen →
:::

:::{grid-item-card} 7-item · AI Voice & Vision Kit
:link: kits/kit7/index
:link-type: doc
:img-top: _static/images/kit7.jpg

Add microphone, amplifier and speaker. Register with XiaoZhi, connect Wi-Fi and ask about objects in view.
+++
Build your AI assistant →
:::

:::{grid-item-card} 11-item · AIoT Control Kit
:link: kits/kit11/index
:link-type: doc
:img-top: _static/images/kit11.jpg

Add SG90, DHT11, HC-SR04 and eight RGB LEDs. Use device-side MCP tools to control and read real hardware.
+++
Control your hardware →
:::
::::

| Feature | 3 items | 4 items | 7 items | 11 items |
|---|---|---|---|---|
| Shield + S3 CAM + USB data cable | Yes | Yes | Yes | Yes |
| ST7789 display | — | Yes | Yes | Yes |
| Microphone + amplifier + speaker | — | — | Yes | Yes |
| SG90 + DHT11 + HC-SR04 + 8-LED strip | — | — | — | Yes |
| Main learning project | Hardware basics | Offline live preview | Cloud voice and vision | Cloud MCP hardware tools |

Firmware selection matters: the live-preview application and the XiaoZhi application are separate programs. Flashing one replaces the other. Camera-based conversation captures a still image on request; it does not imply continuous live video in the XiaoZhi interface.

```{toctree}
:maxdepth: 2
:caption: Choose your kit

kits/kit3/index
kits/kit4/index
kits/kit7/index
kits/kit11/index
```

```{toctree}
:maxdepth: 1
:caption: Reference & downloads

guides/flash
guides/xiaozhi
guides/vision
guides/troubleshooting
downloads
validation
references
```
