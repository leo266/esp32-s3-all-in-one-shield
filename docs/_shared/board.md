## ESP32-S3 CAM N16R8 and GC0308 user manual


```{figure} ../../_static/approved/kit3/12_ESP32S3_CAM_Development_Board.png
:alt: ESP32-S3 CAM N16R8 development board with GC0308.
:width: 760px
:align: center

ESP32-S3 CAM N16R8 development board with GC0308.
```


### Mainboard specifications

| Item | Specification |
|---|---|
| MCU | ESP32-S3, dual-core Xtensa LX7, up to 240 MHz |
| Flash / PSRAM | 16 MB Flash / 8 MB Octal PSRAM; N16R8 configuration |
| Wireless | 2.4 GHz 802.11b/g/n Wi-Fi and Bluetooth 5 LE |
| Camera interface | 8-bit parallel DVP plus SCCB control |
| USB ports | CH343 USB-UART for flashing/logging, and a separate native USB port |
| Native USB signals | GPIO19 D−, GPIO20 D+; occupied by LCD in these projects |
| Storage slot | MicroSD/TF; not used with the supplied LCD/audio firmware |
| User controls | BOOT GPIO0, RESET |
| Onboard RGB | WS2812 on GPIO48; shared with the external strip in the 11-item firmware |
| Supply regulation | 3.3 V main supply, dedicated 1.5 V / 2.8 V camera rails according to supplied board material |
| Development | Supplied projects use ESP-IDF 6.1.x; Arduino requires separately compatible board and library settings |

Use a known data cable, identify the CH343 serial port in Device Manager and install the manufacturer's CH343 driver if required. On this hardware the two USB-C sockets have different functions. A charge-only cable may power the board while exposing no serial port.

### GC0308 camera specifications and operating modes

| Item | Specification / project setting |
|---|---|
| Sensor | GC0308 color CMOS, VGA class |
| Maximum array/output resolution in driver | 640 × 480 pixels, about 0.3 MP |
| Optical format in driver reference | 1/6.5 inch |
| Output formats in Espressif driver | YUV/YCbCr422, raw Bayer, RGB565, grayscale |
| Sensor ID in the local validated unit | PID 0x009b |
| External clock configured by projects | 20 MHz |
| 4-item preview application | RGB565 240 × 240, two PSRAM framebuffers |
| XiaoZhi voice/vision application | RGB565 640 × 480, one PSRAM framebuffer; software JPEG encoding for vision |
| JPEG | GC0308 is used in RGB565 mode here; JPEG is produced in software when needed |

These operating modes come from the supplied code. They are not a guarantee that any camera with a similar ribbon connector is interchangeable. Lens field of view, focus distance and complete sensor electrical limits are not specified in the supplied board material and are not invented here. For chip-level electrical limits use the [ESP32-S3 datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf); camera support is documented by the [Espressif camera driver](https://components.espressif.com/components/espressif/esp32-camera/versions/2.1.8/readme).


```{figure} ../../_static/approved/kit3/ESP32-S3_完整丝印_俯视图.png
:alt: Mainboard silkscreen reference: locate the buttons, USB ports and header labels.
:width: 760px
:align: center

Mainboard silkscreen reference: locate the buttons, USB ports and header labels.
```

### Camera pin map

| Signal | GPIO |
|---|---|
| D0 / D1 / D2 / D3 | 11 / 9 / 8 / 10 |
| D4 / D5 / D6 / D7 | 12 / 18 / 17 / 16 |
| XCLK / PCLK | 15 / 13 |
| VSYNC / HREF | 6 / 7 |
| SCCB SDA / SCL | 4 / 5 |
| PWDN / RESET | No GPIO assigned; board-level connection |

The camera ribbon normally arrives connected. If reseating is needed, disconnect power, release the latch, align the ribbon contacts to the connector contacts, insert straight and close the latch. Do not force an inverted ribbon.

### Buttons and first recovery

RESET restarts the board. BOOT has two roles: holding it during reset enters the ROM downloader; during normal operation it performs the application's function. In live preview a short press switches RGB565 byte order. In XiaoZhi it starts/stops conversation; pressing while the application is starting enters Wi-Fi configuration. Do not hold BOOT during every normal power-up.
