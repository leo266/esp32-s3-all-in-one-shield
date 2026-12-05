# Validation and physical test record

## Three-item AP Camera, 2026-12-05

**1.0.0-apcam** is a separate ESP-IDF 6.1 application for the supplied N16R8 / GC0308 board. It uses the three kit items, with no display or audio modules. Its network is **ESP32S3 CAM**, open authentication with no password, at **http://192.168.4.1**.

| Check | Evidence and result |
|---|---|
| Build and delivery | ESP-IDF 6.1 build succeeded. The merged 0x0 image is 1,017,024 bytes, SHA-256 `19638e783f6442fca62dbe5e291e03341091592bfb41525a100209878ebbba4c`. The public image has blank NVS and matches the documentation download and installer catalog. |
| Actual GC0308 capture | The final build produced 484 real 320 × 240 JPEGs through its UART diagnostic path during the browser session, with zero capture failures in that recorded interval. Decoding confirmed the image dimensions. Free heap remained approximately 8.45 MB. This verifies the camera/capture path, not wireless throughput. |
| Browser controls | The built-in browser loaded the unmodified embedded HTML through a development-only COM9 USB bridge. Live view, pause/resume, reconnect and Save photo were exercised against real camera captures; the downloaded JPEG decoded at 320 × 240. Published interface screenshots come from this session. The bridge is absent from customer setup and the complete firmware archive. |
| Online installation | The local opendot release candidate physically wrote this exact image to COM9 through Chrome Web Serial at 460800. The 1,017,024-byte write completed with matching file/device MD5 and successful reset. The tutorial includes real progress and verified completion captures for the selected AP Camera application. |
| Offline installation | Espressif Flash Download Tool 3.9.11 wrote the same merged image at 0x0 on COM9 at 460800 and reached FINISH. A separate captured status detail records this AP Camera write. After leaving download mode, the application reported camera ready and DHCP running. |
| Hotspot connection correction | An earlier prototype allowed association but did not restart DHCP after setting the static AP address. The application now explicitly restarts the DHCP server. Post-reset diagnostics confirm `dhcp_running: true`; the previous failed phone connection is not counted as a pass. |
| Wireless acceptance | **Pending phone retest after the DHCP correction.** The development computer has no Wi-Fi adapter. USB camera/UI tests do not establish a working phone-to-board wireless session. This release candidate remains under validation until association, address assignment and changing browser pictures are confirmed. |

The complete source package includes the application, embedded English page, camera/JPEG components, original licenses, build/flash scripts and this same merged BIN. The source ZIP passed CRC and required-file checks. Private settings backups, raw serial logs and the USB bridge are not published.

## Two 11-item firmwares, 2026-12-04–05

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

## Source and build checks

Both named variants build through the canonical XiaoZhi board entry with ESP-IDF **6.1.x**, English UI and **Hi ESP** wake word. Their board identities are `gotry-shield-aiot11-rgb` and `gotry-shield-aiot11-ultrasonic`.

The host suite reported **127 tests, OK, with 10 skips**. Skips cover missing executable host C++ toolchains and optional prerequisites; they are not passes. ESP32-S3 compile-time decoder checks cover a valid DHT11 frame, checksum failure, incomplete/invalid pulses, distance conversion, timeout/range rejection and the strip brightness cap. Compile-time pin checks reject overlap with BOOT, LCD, audio, camera, PSRAM or UART and enforce one owner for GPIO48. Touched C/C++ files use the repository's clang-format rules.

The 4-item v1.0.0 and 7-item v2.5.3 source packages retain their historical 2026-11-07 records. Those records are not substituted for the new 11-item tests.

## Illustrations and publishing checks

Each of the four kit tutorials contains its own hardware manual, connections, factory function tests and online/offline firmware restoration steps. Kits 4, 7 and 11 are described as factory programmed, as confirmed by the product owner. The account and binding pictures reuse the reference tutorial selected by the owner, with source attribution; product scenes remain illustrations rather than measurement evidence.

Seven new Kit 11 wiring figures cover physical header locations, separate RGB/ultrasonic maps and individual DHT11, servo, strip and ultrasonic connections. Source photos are preserved. Figures are rendered from SVG to PNG and visually reviewed for pin targets, voltage labels and unobstructed text. The earlier annotation generator checks its arrow routes against text-card rectangles.

Documentation is built with Sphinx warnings treated as errors and checked for local HTML destinations. The opendot catalog validator checks kit/demo references, firmware paths, ESP32-S3 manifests, merged offset 0, byte counts and SHA-256. Installer tests use controlled serial substitutes to verify chip/capacity checks, failed-write handling, data verification, reset recovery and operation locking. They complement the physical record above.

Online/offline software screenshots are labeled according to the state actually captured. Configuration screenshots alone do not establish a successful firmware write.

The published opendot website physically wrote and verified three applications on COM9: 4-item camera preview v1.0.0, 7-item voice/vision v2.5.3, and 11-item RGB v2.5.3-aiot11.3. Matched completion screenshots show each selected application and its verified result. The 67% progress detail is a real RGB transfer, cropped to the common progress area. The ultrasonic selection screenshot is a configuration example; no ultrasonic web write was attempted with RGB wiring connected. The ultrasonic image had already passed the separate physical application-write and functional checks above.

The official offline tool v3.9.11 was configured for all four downloadable images, using merged address 0x0 and actual COM9 at 460800. A final RGB transfer completed with FINISH; that shared status detail is identified as an RGB example wherever reused. The board was then left with the RGB application and its original private Wi-Fi configuration restored locally.
