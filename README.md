# opendot ESP32-S3 CAM: four complete kit tutorials

English, Russian and Portuguese Sphinx / Read the Docs project for the 3-, 4-, 7- and 11-item ESP32-S3 N16R8 / GC0308 kits.

- Tutorial: https://esp32-s3-all-in-one-shield.readthedocs.io/en/latest/
- Russian: https://esp32-s3-all-in-one-shield.readthedocs.io/en/latest/ru/
- Portuguese: https://esp32-s3-all-in-one-shield.readthedocs.io/en/latest/pt/
- Installer: https://leo266.github.io/opendot-web-flasher/
- Installer source: https://github.com/leo266/opendot-web-flasher

The entrance has four approved product-image cards. Every kit has its own complete path: Step 1 hardware specifications and manual, Step 2 connections, Step 3 function tests, Step 4 online/offline installation and source. Kits4/7/11 ship programmed. No kit requires customers to find instructions in shared pages.

Kit3 adds the standalone **AP Camera 1.0.0-apcam** application. The board creates **ESP32S3 CAM**, an open hotspot with **no password**. A connected phone or Wi-Fi-equipped computer opens **http://192.168.4.1** to view the GC0308 picture, pause/resume, reconnect or save a fresh JPEG. Its complete source ZIP includes the camera/JPEG components, local English UI, licenses and Windows build/flash scripts. See the validation record for the distinction between camera/USB browser checks and wireless acceptance.

Kit11 version2.5.3-aiot11.3 provides two firmware profiles. Both retain BOOT0 click-to-talk, voice/vision, servo14 and DHT11 DATA3. RGB uses strip DIN48; ultrasonic uses TRIG48/ECHO46 with the strip disconnected. All supplied peripherals use Shield3V3 and common ground in the tested setup; the supplied ultrasonic module is 3.3–5V-compatible and uses direct ECHO at3.3V. LCD, microphone and amplifier assignments are unchanged.

The Kit11 tutorial has seven wiring figures with physical header positions, separate RGB/ultrasonic maps and full signal/power/ground diagrams. Original approved photos are preserved. PNGs display quickly and SVG originals are downloadable. Code and complete source downloads match the selected profile. COM9 tests, operator observations and remaining measurement limits are recorded in docs/validation.md.

XiaoZhi account, Wi-Fi, binding and role screenshots reuse the product owner's selected reference with attribution. Software operation illustrations use real captures with arrow overlays. Arrow routes avoid text cards. Source images are preserved under docs/_static; diagram/annotation generators are in tools.

## Build locally

```text
python -m pip install -r docs/requirements.txt
python tools/build_multilingual.py --output docs/_build/html
```

Open docs/_build/html/index.html. Root .readthedocs.yaml uses docs/conf.py and pinned requirements. The public GitHub repository is connected to Read the Docs; pushes to main trigger builds through its configured webhook.

The entrance has prominent English / Русский / Português buttons. All three
editions include the full entrance and 20 kit pages, independent search indexes
and article-level language switching. Identical images, firmware and downloads
are shared. See `docs/locales/README.md` for catalog maintenance. A source change
without its two translations fails CI instead of silently publishing English
fallback text in a translated article.

All customer tutorial content is served by RTD. GitHub hosts the source repository and downloadable release archives. Each kit's Step4 provides its own firmware/source links. The full RTD release ZIP contains the publishable project, approved images, diagrams, downloads and hosting configuration.

## Firmware source

The 4-item preview and 7-item assistant retain their original supplied release versions. Kit3 AP Camera is packaged for v1.4.0. Its review source is in firmware/ap-camera; the complete source ZIP also bundles its components. The complete Kit11 dual-firmware source remains attached to v1.3.0. It includes application code, models, UI resources, vendored dependencies, licenses, and build/flash scripts. ESP-IDF6.1.x and compiler installation are separate.

The firmware/aiot11 directory contains the board, Kconfig/configuration, build entry scripts and integration patch for review. Build the full source ZIP, not this board directory alone:

```powershell
.\build.cmd -Variant rgb
.\flash.cmd COM9 -Variant rgb
.\build.cmd -Variant ultrasonic
.\flash.cmd COM9 -Variant ultrasonic
```

Use your actual COM port. Private NVS backups and serial logs are not published. Public merged BINs have blank NVS; merged installation can clear saved settings.

To regenerate the committed wiring assets, install Pillow and the optional @resvg/resvg-js2.6.2 renderer, then run python tools/draw_kit11_wiring.py and node tools/render_kit11_wiring.cjs. These artwork tools are not required by RTD builds.
