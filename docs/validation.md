# Validation and physical acceptance

The four-item v1.0.0 and seven-item v2.5.3 packages preserve historical local validation records dated 2026-11-07. Those records are included with their source archives. They are not new tests of the eleven-item variant.

The dedicated AIoT11 variant adds all four peripheral tool families. Its source retains the existing LCD, audio and camera pins and has its own board identity. Decoder assertions check a valid DHT11 reading, a corrupted checksum, an incomplete frame, invalid pulse widths, distance conversion, timeout/out-of-range values and the strip brightness cap. The full ESP-IDF 6.1 build completed successfully, producing the merged 0x0 image, application and speech/UI assets. The upstream host suite reported **127 tests, OK, with 10 skips** (missing host C++ execution and optional image-tool prerequisites). Skips are not passes. Decoder compile-time assertions also passed with the ESP32-S3 compiler. The Sphinx build uses warnings as errors and local HTML destinations are checked before publication.

**Physical acceptance of the new eleven-item combination remains pending.** This documentation build cannot verify your sensor wiring, supply, servo motion, audio, camera, cloud binding or simultaneous operation. Treat the new image as an engineering build until the following checks have been completed with the exact production hardware.

| Test | Expected result |
|---|---|
| Power/reset with all peripherals | Normal screen startup and Wi-Fi/activation/standby; no repeated resets |
| Voice and wake | Hi ESP and BOOT conversation work, clear microphone and speaker |
| Vision | New photo of a real object is used in an answer |
| SG90 | Unloaded 60/90/120 degree moves; last-command query matches commands |
| DHT11 | Plausible temperature/humidity, age reported; disconnect produces an error |
| HC-SR04 | Compare flat targets at known distances; no target/disconnected ECHO yields an error |
| Strip | Eight LEDs all-color, single pixel 0 and 7, off; onboard RGB mirrors pixel 0 |
| Simultaneous operation | Repeat sensor queries while speaking, moving servo and changing strip colors |
| Recovery | Restart reconnects; disconnected sensors do not block normal conversation |

Do not replace pending physical checks with “all passed” merely because compilation succeeds.

## Illustrated edition and online installer

The approved original PNGs replace the earlier low-resolution kit and assembly photos. The XiaoZhi account, Wi-Fi, binding and role steps reuse the existing reference screenshots at the product owner's request. These are labeled reference captures and do not claim new local device activation.

The four kit tutorials each contain their full hardware manual, connections, function tests and online/offline restoration instructions. Kits 4, 7 and 11 are described as factory programmed, as confirmed by the product owner. The firmware restoration section is fourth in the customer path. The 11-item instructions repeat all voice/vision setup and conversation tests before the MCP cases.

On 2026-12-04, actual opendot device-picture, per-kit firmware/version and action-panel screenshots were captured. Espressif Flash Download Tool 3.9.11 was opened locally, ESP32-S3 / Develop / UART selected, and each merged BIN configured at 0x0 with 460800 baud. Those captures stop before writing. At capture time both the browser serial picker and offline COM list had no detected port. The empty browser picker is included only as a troubleshooting example, with its message explained in English. A successful connection, write-progress or completion screenshot remains pending; no simulated successful flash is presented as a real test.

The annotation generator checks all 64 arrow paths in 22 SVG illustrations against their text-card rectangles. Paths are routed around cards and rendered beneath the opaque label layer. The resulting images were visually reviewed, including the corrected LCD2 backlight target at GPIO38.

The Kit 11 connection revision adds six separately rendered wiring figures. Its generator asserts that the five signal GPIO values match the tracked AIoT11 configuration, and all six resulting images were visually inspected for pin targets, terminal labels, common-ground junctions, the 1 kΩ/2 kΩ divider and unobstructed text. The page contains both compact PNG illustrations and downloadable SVG originals. No firmware bytes changed and no additional physical acceptance is claimed by this documentation revision.

The opendot catalog validator checks product/demo references, local asset paths, ESP32-S3 manifests, merged offset 0, image size and SHA-256. Its production build and GitHub Pages workflow are checked separately from physical USB flashing. Read-only chip identification confirmed an ESP32-S3 on the development computer's COM9; this is not a firmware-write acceptance test.

The reference-layout installer uses direct esptool-js with separate Connect and Flash actions. Ten software tests cover release compatibility, grouped versions, chip/capacity rejection before write, verification failure without false completion, reset recovery, idle monitor cancellation and concurrent-operation guards. Controlled serial substitutes are used in these tests; they are not physical flashing results.

No successful web firmware write is claimed for this illustration session. Read the Docs uses the configured GitHub incoming webhook so subsequent documentation pushes rebuild automatically. CI builds and published documentation verify the files and navigation; physical peripheral acceptance remains a separate check.
