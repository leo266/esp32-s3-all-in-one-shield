# opendot ESP32-S3 CAM: four complete kit tutorials

Complete English, Russian and Portuguese tutorials for ESP32-S3 N16R8 / GC0308 kits. Each kit has its own hardware manual, assembly steps, function tests, online/offline firmware installation and source downloads.

- [Tutorial entrance](https://esp32-s3-all-in-one-shield.readthedocs.io/en/latest/)
- [opendot online installer](https://leo266.github.io/opendot-web-flasher/)
- [Current release v1.7.0](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/tag/v1.7.0)

## Final firmware and complete source

| Kit | Application version | Complete buildable source |
|---|---|---|
| kit3 | 1.4.0-apcam | [ESP32S3_AP_Camera_v1.4.0.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_AP_Camera_v1.4.0.zip) |
| kit4 | 1.2.0 | [ESP32S3_Camera_Live_Preview_v1.2.0.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.7.0/ESP32S3_Camera_Live_Preview_v1.2.0.zip) |
| kit7 | 2.5.4-factory | [ESP32S3_Xiaozhi_MCP_Control_v2.5.4-factory.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_Xiaozhi_MCP_Control_v2.5.4-factory.zip) |
| kit11 | 2.5.3-aiot11.5 | [ESP32S3_AIoT11_Five_Project_Source_v2.5.3-aiot11.5.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_AIoT11_Five_Project_Source_v2.5.3-aiot11.5.zip) |

[Download all four source projects in one ZIP](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.7.0/ESP32S3_Four_Kits_Final_Source_v1.7.0.zip).

Kits 3, 7 and 11 Project 5 signal Wi-Fi readiness with a 50% blue blink when no usable camera is available, or a 50% purple blink after a valid camera capture. The period is one second on and one second off. Kit 4 uses the same blue/purple status after application startup and camera capture, without a Wi-Fi requirement. In Project 5, RGB strip commands take priority until restart; the onboard RGB and strip pixel 0 share GPIO48.

Kit 11 contains five selectable source builds. Project 5 is the integrated factory application: RGB DIN48, servo14, DHT11 DATA3, GC0308 camera and standard XiaoZhi dialogue. Optional Projects 1–4 retain their existing 2.5.3-aiot11.4 prebuilt images. GPIO48 is strip DIN in Projects 1/5 or ultrasonic TRIG in Project 4; ECHO is46. GPIO0 stays BOOT/click-to-talk. LCD, microphone and amplifier assignments are unchanged.

The `firmware/ap-camera`, `firmware/camera-preview`, `firmware/voice-vision` and `firmware/aiot11` directories provide application/board files for review. Use the complete source ZIP for each build; it includes required dependencies, resources and license notices. ESP-IDF 6.1.x and its compiler are installed separately. The release manifest is `firmware/releases/v1.7.0.json`.

## Build the three-language RTD project

```text
python -m pip install -r docs/requirements.txt
python tools/build_multilingual.py --output docs/_build/html
```

Root `.readthedocs.yaml` builds the English, Russian and Portuguese editions with prominent language buttons. Pushes to main trigger documentation CI and the connected Read the Docs build. Complete publishable RTD and standalone flasher project ZIPs are attached to the release.

All final applications were compiled. Kit 11 Project 5 was written and checked on COM9; camera, config AP, DHT11, strip-control priority and restart recovery passed serial checks, and the owner confirmed purple blinking and the displayed hotspot. Kit 3's prior equivalent build passed the no-camera AP/blue-light check. Kit 4 version **1.2.0** was written and tested on COM9: missing-camera blue, camera-ready purple and live LCD preview were owner-confirmed. Kit 7 was compile-verified for its existing revision. Private device backups and logs are excluded from published archives.
