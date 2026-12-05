---
orphan: true
---

# Sources, provenance and limits

The instructions are based on local engineering files and rewritten for this hardware. Product cards and illustrated lessons use the user-approved high-resolution kit image set; some product artwork was AI-assisted and is not an electrical wiring authority. Use the pin tables and source configuration for wiring.

| Source | Use |
|---|---|
| Local Shield schematic preview, BOM and approved specification notes | Connector nets, regulator identities, 92 × 60 × 13 mm, approved 7–12 V DC input |
| Local mainboard specification and photos | N16R8, CH343, power rails and actual board identity |
| ESP32S3_Camera_Live_Preview v1.0.0 main/main.cc | Camera/LCD pins, RGB565 240 × 240, byte-swap key, SPI settings and counters |
| ESP32S3_Xiaozhi_MCP_Control v2.5.3 | GC0308 voice/vision, English resources, Hi ESP, audio pins and existing servo control |
| New gotry-shield-aiot11 board | Two peripheral profiles, retained BOOT, DHT11, ultrasonic and WS2812 tools |
| New opendot AP Camera main/main.cc and main/index.html | Kit 3 GC0308 capture, open ESP32S3 CAM hotspot, DHCP, local browser UI and photo download |
| [AP camera sample firmware ZIP](https://lafvin-smart-robot-car-with-camera.readthedocs.io/en/latest/_static/ESP32S3_Cam_Main_V1.zip) supplied by the product owner | Compared its OV3660 JPEG-output pipeline and tested 2.4 GHz AP settings. The kit uses GC0308, which supports YUV422/RGB565 but not JPEG sensor output, so its capture and encoding path is adapted to GC0308 rather than copied from the OV3660 example. |

The old schematic preview contains a “6–9 V to 5 V” block title. The later approved product notes specify 7–12 V DC, which this manual follows. They do not establish a universal barrel connector size, polarity or board continuous-current rating.

Primary online references:

- [Espressif ESP32-S3 datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf)
- [Espressif camera driver 2.1.8, including GC0308 format/resolution table](https://components.espressif.com/components/espressif/esp32-camera/versions/2.1.8/readme)
- [ESP-IDF 6.1 installation](https://docs.espressif.com/projects/esp-idf/en/v6.1/esp32s3/get-started/index.html)
- [ESP-IDF HTTP server](https://docs.espressif.com/projects/esp-idf/en/v6.1/esp32s3/api-reference/protocols/esp_http_server.html)
- [esptool flash commands](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/esptool/basic-commands.html)
- [XiaoZhi upstream source and license](https://github.com/78/xiaozhi-esp32)
- [XiaoZhi MCP usage](https://github.com/78/xiaozhi-esp32/blob/main/docs/mcp-usage.md)
- [Read the Docs configuration v2](https://docs.readthedocs.com/platform/stable/config-file/v2.html)

The [KS5028 setup guide](https://docs.keyestudio.com/projects/KS5028/en/latest/index.html) was consulted at the user's request for Wi-Fi, console and device-binding sequence. Its breadboard wiring, firmware links and product claims are not substituted for the Shield's engineering files. Its prose and screenshots have not been copied into this project.

Firmware source packages preserve upstream licenses, third-party notices and component licenses. The new code does not embed customer Wi-Fi credentials, activation codes or device NVS backups.

## Illustrated tutorial and web installer edition

The [desktop robot introduction](https://lafvin-desktop-ai-gimbal-robot.readthedocs.io/en/latest/Introduction.html) and its [XiaoZhi setup sequence](https://lafvin-desktop-ai-gimbal-robot.readthedocs.io/en/latest/ConfigureXiaozhi.html) were selected by the product owner. At the owner's request, the existing XiaoZhi registration, Wi-Fi, device-binding and role-configuration screenshots are reused, with their original markings. Additional callouts are SVG overlays. The source image URLs are recorded in `_static/reference/xiaozhi/sources.json`. Third-party robot wiring and firmware do not apply to this kit.

The [official XiaoZhi Wi-Fi/binding guide](https://docs.xiaozhi.me/en/getting-started/wifi-and-binding.html) and [console guide](https://docs.xiaozhi.me/en/console/) were used to check the sequence. The reference screenshots illustrate the common platform; they do not claim a newly activated local device. Application scenes in the approved product art are illustrations, not proof of firmware acceptance or actual sensor measurements.

The current opendot installer uses [Espressif esptool-js](https://github.com/espressif/esptool-js) 0.7.1 and noble-hashes 2.0.1 with their license notices. Its interface is independently implemented around the device / firmware / version and shared-actions layout of the [selected reference installer](https://lafvintech.github.io/Lafvin_Web_Flasher/). It is hosted from [leo266/opendot-web-flasher](https://github.com/leo266/opendot-web-flasher). Catalog entries use matching local firmware images and SHA-256 values. GitHub Pages serves the HTTPS application; Read the Docs serves this tutorial.

The offline instructions were checked against [Espressif's ESP32-S3 Flash Download Tool guide](https://docs.espressif.com/projects/esp-test-tools/en/latest/esp32s3/production_stage/tools/flash_download_tool.html). Configuration screenshots were captured from the vendor's official Windows tool, version 3.9.11, with the actual kit BIN names at merged address 0x0. Separate FINISH details record actual completed writes, identified by application in their captions. Kit 3 AP Camera installer captures use the local release candidate and a real COM9 write; the earlier application captures use the published installer. Browser chrome and unrelated desktop content are excluded from published images.

The Kit 3 connection map is code-drawn from the firmware's SSID, open authentication and local URL; it is not an operating-system Wi-Fi screenshot. Its browser interface screenshots show the unmodified embedded UI and real GC0308 JPEGs, transported through a development-only COM9 USB diagnostic bridge because the test computer had no wireless adapter. They establish the visible UI and camera capture behavior. Wireless association, DHCP and page access require the separate phone test described in the validation record. The bridge is not part of customer setup or the downloadable firmware project.

The seven Kit 11 wiring figures are code-drawn from the two firmware pin profiles: common servo14/DHT11 DATA3, RGB DIN48, or ultrasonic TRIG48/ECHO46. GPIO0 remains BOOT. The product owner confirmed the supplied ultrasonic variant supports 3.3–5 V, requested 3.3 V peripheral power, and confirmed the tested wiring. These figures apply to that supplied hardware at 3.3 V; they are not a wiring specification for every replacement module.

The approved board/product images are preserved and embedded for identification. The side-bank G/3V3/S order and GPIO rings follow the local silkscreen reference. Diagram terminal positions are symbolic; read the module labels. Physical COM9 tests and operator observations are described in the validation record.
