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

The approved original PNGs replace the earlier low-resolution kit and assembly photos. The XiaoZhi account, Wi-Fi, binding and role steps now reuse the existing reference screenshots at the product owner's request. These are labeled reference captures and do not claim new local device activation. Actual opendot port-selection, writing and successful-completion screenshots remain pending; no simulated successful flash is presented as a real test.

The opendot catalog validator checks product/demo references, local asset paths, ESP32-S3 manifests, merged offset 0, image size and SHA-256. Its production build and GitHub Pages workflow are checked separately from physical USB flashing. Read-only chip identification confirmed an ESP32-S3 on the development computer's COM9; this is not a firmware-write acceptance test.

The reference-layout installer uses direct esptool-js with separate Connect and Flash actions. Ten software tests cover release compatibility, grouped versions, chip/capacity rejection before write, verification failure without false completion, reset recovery, idle monitor cancellation and concurrent-operation guards. Controlled serial substitutes are used in these tests; they are not physical flashing results.

The actual browser session was automatically stopped at the native serial-choice step because the computer-control tool could not reliably identify the current browser URL. No successful web firmware write is claimed. Read the Docs published the illustrated revision at commit cd62a533d286f350eaf791ddaa9c01d88eab88db successfully; its GitHub incoming webhook is configured and returned HTTP 200, enabling subsequent documentation pushes to rebuild automatically.
