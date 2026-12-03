# opendot ESP32-S3 CAM Kit Tutorials

Open your package, choose its picture below and follow the lessons in order. Each kit has its own complete **All-in-One Shield and ESP32-S3 CAM GC0308 hardware manual**. Customer instructions are in English.

Start with the hardware and assembly. Try the supplied application, use the online installer when you need to restore or change firmware, then follow the individual function lessons.

::::{grid} 1 2 2 2
:gutter: 4

:::{grid-item-card} 3-item · CAM Starter Kit
:link: kits/kit3/index
:link-type: doc
:img-top: _static/approved/kit3/主图.png

Assemble the boards, identify the connectors and establish a USB data connection.
+++
Open the 3-item tutorial →
:::

:::{grid-item-card} 4-item · Camera Display Kit
:link: kits/kit4/index
:link-type: doc
:img-top: _static/approved/kit4/主图.png

See a live camera picture on the display, then learn to reinstall the same application.
+++
Open the 4-item tutorial →
:::

:::{grid-item-card} 7-item · AI Voice & Vision Kit
:link: kits/kit7/index
:link-type: doc
:img-top: _static/approved/kit7/首图.png

Connect your assistant to Wi-Fi and XiaoZhi, talk to it and ask about real objects.
+++
Open the 7-item tutorial →
:::

:::{grid-item-card} 11-item · AIoT Control Kit
:link: kits/kit11/index
:link-type: doc
:img-top: _static/approved/kit11/主图.png

Use voice commands to move the servo, read two sensors and control eight RGB pixels.
+++
Open the 11-item tutorial →
:::

::::

| What you can use | 3 items | 4 items | 7 items | 11 items |
|---|---|---|---|---|
| Shield + S3 CAM + USB data cable | Yes | Yes | Yes | Yes |
| Camera live view on ST7789 | Add a display | Yes | Separate preview firmware | Separate preview firmware |
| Microphone, amplifier and speaker | — | — | Yes | Yes |
| Cloud conversation and camera questions | — | — | Yes | Yes |
| Servo, temperature/humidity, distance and RGB tools | — | — | — | Yes |

[Open the opendot Web Flasher](https://leo266.github.io/opendot-web-flasher/) · [Online installation steps](guides/web-flash.md) · [Firmware and complete project downloads](downloads.md)

The live-preview and cloud-assistant programs are separate applications. Installing one replaces the other. In the assistant, a camera question takes a still image for analysis; the assistant screen does not continuously show the preview application.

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
:caption: Shared step-by-step guides

guides/assembly
guides/web-flash
guides/xiaozhi
guides/vision
guides/flash
guides/troubleshooting
downloads
validation
references
```
