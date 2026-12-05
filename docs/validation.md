---
orphan: true
---

# Validation and physical test record

## Three-item AP Camera, 2026-12-05

**1.3.0-apcam** is a separate ESP-IDF 6.1 application for the supplied N16R8 / GC0308 board. It uses the three kit items, with no display or audio modules. Its 2.4 GHz network is **ESP32S3 CAM**, open authentication with no password, at **http://192.168.4.1**. It uses Wi-Fi channel 9 and 19.5 dBm transmit power to match the user-tested camera reference settings.

| Check | Evidence and result |
|---|---|
| Build and delivery | ESP-IDF 6.1 build succeeded. The merged 0x0 image is 1,136,128 bytes, SHA-256 `3a66b7a748543bcb4d5d4c73a85414bda6449b35908e0b572758a131d06390ed`. Its NVS region is blank. |
| Actual GC0308 capture | COM9 diagnostics confirmed GC0308, 320 × 240 YUV422 input, camera ready and DHCP running. A real JPEG decoded at 320 × 240 with zero capture failures. The board no longer converts a 160 × 120 RGB565 frame before encoding. |
| Capture and encode benchmark | 1,200 frames completed in 39,188,397 µs (30.6 fps), with 19,018,044 µs capture time, 20,141,598 µs encode time and zero repeated timestamps. |
| Stream transport benchmark | An on-board TCP loopback received 262 MJPEG frames in 10,006,167 µs (26.2 fps) with no stream error. This routes through the board's HTTP and TCP stack but is not a phone Wi-Fi measurement. |
| Prior phone result | The owner tested 1.2.0 over the phone and reported stuttering and poor detail at 160 × 120. That result is not counted as a pass. |
| Wireless acceptance | The owner retested 1.3.0 on a phone and confirmed the picture is noticeably smoother and 320 × 240 detail is acceptable. The exact phone FPS and signal conditions were not provided, so no numeric Wi-Fi rate is recorded. |
| Installation screenshots | The AP Camera online/offline screenshots currently document the actual v1.0.0 installation flows. The latest v1.3.0 image has been written by esptool on COM9; no v1.3.0 browser or offline-tool write is claimed. |

The complete source package passed CRC validation and a clean ESP-IDF 6.1 build from its extracted source. It includes the application, embedded English page, camera/JPEG components, original licenses, build/flash scripts and the same merged BIN. Private settings backups, raw serial logs and the USB bridge are not published. Installation screenshots still show the historical v1.0.0 installer flow, as recorded above.

## Previous two integrated configurations, 2026-12-04–05

Version **2.5.3-aiot11.3** provides two separate peripheral configurations. Both preserve the display, microphone, amplifier, camera and physical BOOT click-to-talk button. GPIO0 is dedicated to BOOT.

| Configuration | Tested peripheral signals | Supply used |
|---|---|---|
| RGB | Strip DIN48, servo14, DHT11 DATA3 | Shield 3V3 and common GND |
| Ultrasonic | TRIG48, ECHO46, servo14, DHT11 DATA3; strip disconnected | Shield 3V3 and common GND |

The product owner confirmed the ultrasonic module is a 3.3–5 V-compatible variant, wired directly without an ECHO divider at 3.3 V. These results apply to the supplied hardware and this setup.

The ESP32-S3 was physically connected through CH343 on the development computer's **COM9**. Each application's write completed with esptool hash verification. The development procedure preserved this device's private NVS locally; public merged BINs have blank NVS and contain no Wi-Fi credentials or activation data.

| Check | Evidence and result |
|---|---|
| BOOT conversation | Both profiles recorded a real physical BOOT click followed by `listening`. The owner confirmed normal listening and conversation in both. |
| Audio | Real speech recognition and `speaking` states were observed; the owner confirmed conversation. This is a functional check, not an acoustic benchmark. |
| Camera | Two actual captures returned success in each profile; the display initialized after each controlled reset. Cloud vision accuracy is a separate model/service question. |
| Servo | 60° → 90° → 120° → 90° commands were exercised in each profile, with an unloaded servo. The owner confirmed movement. The reported angle is a command, not shaft feedback. |
| RGB strip | Red, green and blue on all eight pixels, off, and endpoint pixels 0 and 7 were exercised. The owner confirmed the lights and servo behaved correctly. |
| DHT11 | Successful samples were about 26.8–27.1°C and 68–69% RH. RGB idle/actuator tests had no failed samples in the recorded interval. Some reads failed during longer voice tests; the firmware reports unavailable and supports retry instead of inventing a value. No calibrated reference comparison was supplied. |
| Ultrasonic | Actual pulses produced changing distances, including a stable approximately 49.4 cm interval. Out-of-range approximately 47 ms pulses were rejected. The owner confirmed operation; no ruler value was recorded, so this is not a calibrated full-range accuracy claim. |
| Restart recovery | **Five controlled CH343/EN resets per profile** produced five distinct boot IDs. The application and sensor reading recovered, with no panic/brownout events detected in these controlled reset records. |
| Exclusive GPIO48 ownership | The RGB image registers strip tools and no ultrasonic tool. The ultrasonic image registers the distance tool and no strip tools; strip commands are unavailable in that profile. Both expose servo and DHT11 tools. |

Local physical tests used the UART diagnostic interface to exercise the same sensor cache and actuator methods used by the registered MCP tools. The owner also confirmed the voice path. A separately recorded cloud round trip for every individual MCP command was not collected; follow each illustrated function test with your selected account and role. A local command acknowledgment alone is not proof of visible motion or light, which is why operator observations are listed separately.

## Five 11-item projects, 2026-12-05

The 11-item tutorial and firmware selector now list five focused builds. Projects 1–5 compile from the named board definitions with ESP-IDF 6.1.x. Projects 1–4 are narrowed to the modules named in their separate lesson sections; Project 5 keeps the integrated factory wiring and behavior.

| Project | Feature configuration | Verification status |
|---|---|---|
| 1 — RGB strip only | GPIO48 strip MCP tools; no servo, DHT11, camera or ultrasonic MCP | Build-verified; no separate Project 1 device write or visual check claimed |
| 2 — Servo only | GPIO14 servo MCP tools; no strip, DHT11, camera or ultrasonic MCP | Build-verified; no separate Project 2 device write or motion observation claimed |
| 3 — Camera conversation + servo | GC0308 camera and GPIO14 servo; no strip, DHT11 or ultrasonic MCP | Build-verified; no separate Project 3 device write or camera dialogue claimed |
| 4 — Ultrasonic only | GPIO48 TRIG and GPIO46 ECHO distance tool; no strip, servo or DHT11 MCP | Build-verified; no separate Project 4 device write or sensor observation claimed |
| 5 — Integrated factory application | Strip48, servo14, DHT11 DATA3, GC0308, normal XiaoZhi conversation and MCP | Factory image version 2.5.3-aiot11.3 is the physically tested RGB/servo/DHT11 firmware documented above and remains the shipped image. The new source rebuild is compile-verified. |

The four focused builds share the unchanged BOOT GPIO0, display, microphone, amplifier and speaker setup. Only their project-specific external wiring is shown beside each test in Step 3. The conventional Step 2 diagram intentionally shows only Project 5 factory wiring: strip, servo and DHT11.

## Source and build checks

The previously tested combined RGB and ultrasonic variants build through the canonical XiaoZhi board entry with ESP-IDF **6.1.x**, English UI and **Hi ESP** wake word. The new Project 1–5 source builds use board identities `gotry-shield-aiot11-project1` through `gotry-shield-aiot11-project5`.

The host suite reported **127 tests, OK, with 10 skips**. Skips cover missing executable host C++ toolchains and optional prerequisites; they are not passes. ESP32-S3 compile-time decoder checks cover a valid DHT11 frame, checksum failure, incomplete/invalid pulses, distance conversion, timeout/range rejection and the strip brightness cap. Compile-time pin checks reject overlap with BOOT, LCD, audio, camera, PSRAM or UART and enforce one owner for GPIO48. Touched C/C++ files use the repository's clang-format rules.

The 4-item v1.0.0 and 7-item v2.5.3 source packages retain their historical 2026-11-07 records. Those records are not substituted for the new 11-item tests.

## Illustrations and publishing checks

Each of the four kit tutorials contains its own hardware manual, connections, factory function tests and online/offline firmware restoration steps. Kits 4, 7 and 11 are described as factory programmed, as confirmed by the product owner. The account and binding pictures reuse the reference tutorial selected by the owner, with source attribution; product scenes remain illustrations rather than measurement evidence.

Seven new Kit 11 wiring figures cover physical header locations, separate RGB/ultrasonic maps and individual DHT11, servo, strip and ultrasonic connections. Source photos are preserved. Figures are rendered from SVG to PNG and visually reviewed for pin targets, voltage labels and unobstructed text. The earlier annotation generator checks its arrow routes against text-card rectangles.

Documentation is built with Sphinx warnings treated as errors and checked for local HTML destinations. The opendot catalog validator checks kit/demo references, firmware paths, ESP32-S3 manifests, merged offset 0, byte counts and SHA-256. Installer tests use controlled serial substitutes to verify chip/capacity checks, failed-write handling, data verification, reset recovery and operation locking. They complement the physical record above.

Online/offline software screenshots are labeled according to the state actually captured. Configuration screenshots alone do not establish a successful firmware write.

The published opendot website physically wrote and verified three applications on COM9: 4-item camera preview v1.0.0, 7-item voice/vision v2.5.3, and 11-item RGB v2.5.3-aiot11.3. Matched completion screenshots show each selected application and its verified result. The 67% progress detail is a real RGB transfer, cropped to the common progress area. The ultrasonic selection screenshot is a configuration example; no ultrasonic web write was attempted with RGB wiring connected. The ultrasonic image had already passed the separate physical application-write and functional checks above.

The official offline tool v3.9.11 was configured for all four downloadable images, using merged address 0x0 and actual COM9 at 460800. A final RGB transfer completed with FINISH; that shared status detail is identified as an RGB example wherever reused. The board was then left with the RGB application and its original private Wi-Fi configuration restored locally.
