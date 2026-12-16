# opendot ESP32-S3 CAM Kit Tutorials

Open your package, choose its picture below and follow the lessons in order. Each kit has its own complete **All-in-One Shield and ESP32-S3 CAM GC0308 hardware manual**. Complete tutorials are available in English, Russian and Portuguese.

Each kit has its own complete four-step path: **1. Hardware specifications → 2. Hardware connections → 3. Function tests → 4. Firmware restoration and source**. Kits 4, 7 and 11 ship with firmware already installed. Use Steps 1–3 first; Step 4 is for recovery or development.

::::{grid} 1 2 2 2
:gutter: 4

:::{grid-item-card} 3-item · CAM Starter Kit
:link: kits/kit3/index
:link-type: doc
:img-top: _static/approved/kit3/主图.png

Connect to ESP32S3 CAM and view the camera at 192.168.4.1, with pause/resume and photo download.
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

Start with the preinstalled Project 5: voice, camera, RGB strip, servo and DHT11. Explore four standalone projects when you want to learn each function.
+++
Open the 11-item tutorial →
:::

::::

| What you can use | 3 items | 4 items | 7 items | 11 items |
|---|---|---|---|---|
| Shield + S3 CAM + USB data cable | Yes | Yes | Yes | Yes |
| Camera live view on ST7789 | Add a display | Yes | Separate preview firmware | Separate preview firmware |
| Microphone, amplifier and speaker | — | — | Yes | Yes |
| Local Wi-Fi browser camera | Yes, AP Camera | Separate AP Camera application | Separate AP Camera application | Separate AP Camera application |
| Cloud conversation and camera questions | — | — | Yes | Yes |
| Servo, temperature/humidity, distance and RGB tools | — | — | — | Five selectable project firmwares |

The 3-item AP Camera program creates **ESP32S3 CAM** with **no password**. Join its Wi-Fi and open **http://192.168.4.1**; install the matched program from its Step 4 if needed.

Each kit includes its own online/offline flashing instructions and matched source downloads in Step 4. Select the package above and follow that tutorial in order.

The 11-item kit ships with integrated **Project 5**. Its optional Projects 1–4 let you test individual functions with their own wiring and source code. GPIO48 is used for strip DIN in Projects 1 and 5, or ultrasonic TRIG in Project 4; connect only the peripherals listed for your selected project. BOOT remains available. The live-preview and cloud-assistant programs are separate applications. Installing one replaces the other. In the assistant, a camera question takes a still image for analysis; the assistant screen does not continuously show the preview application.

```{toctree}
:maxdepth: 2
:caption: Choose your kit

kits/kit3/index
kits/kit4/index
kits/kit7/index
kits/kit11/index
```
