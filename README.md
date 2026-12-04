# opendot ESP32-S3 All-in-One Shield · four kit tutorials

English Sphinx / Read the Docs documentation for the 3-, 4-, 7- and 11-item ESP32-S3 N16R8 + GC0308 kits. The front page has four clickable product-image cards; each kit includes complete Shield and mainboard manuals and its own application lesson.

Tutorial: https://esp32-s3-all-in-one-shield.readthedocs.io/en/latest/

Online installer: https://leo266.github.io/opendot-web-flasher/ · source: https://github.com/leo266/opendot-web-flasher

Each kit has four complete, independent steps: **1. Shield and ESP32-S3 CAM specifications/manual → 2. Hardware connections → 3. Function tests → 4. Online/offline firmware restoration and source downloads**. Kits 4, 7 and 11 ship with firmware installed; customers use Steps 1–3 before considering recovery. No kit depends on a shared instruction page or another kit's steps. The 11-item function page repeats the full voice/vision setup and conversation cases, then covers servo, DHT11, ultrasonic, RGB strip and combined MCP use.

Approved high-resolution kit PNGs are retained under `docs/_static/approved`. Original interface captures are under `docs/_static/screenshots`; editable arrow overlays are SVGs under `annotated`. Run `python tools/annotate_guides.py` to regenerate them without altering the source PNGs (Pillow and Arial/DejaVu Sans fonts required). Arrow routes avoid every text card, and cards are drawn above the arrow layer. New online selection/action and offline ESP32-S3 configuration captures show the actual tools. A successful physical write is not claimed by these setup screenshots.

XiaoZhi registration, local Wi-Fi, binding and role screenshots reuse the selected reference tutorial as requested, with source attribution. See `docs/validation.md` for capture status and the separate physical acceptance scope of the engineering firmware. The Read the Docs GitHub incoming webhook is configured for automatic updates.

Kit 11 Step 2 now includes six wiring illustrations: physical header locations, a complete signal overview, and one full connection diagram each for DHT11, SG90, HC-SR04 and the RGB strip. The page identifies the blue signal column, red 3.3 V column and black ground column; explains TX0 breakout access; and shows the ECHO divider and external 5 V/common-ground connections. Customer pages use PNGs for faster loading and provide the editable SVGs for enlargement/printing.

To regenerate this optional diagram artwork, install Pillow and the local renderer (`npm install --prefix release-assets/svg-review @resvg/resvg-js@2.6.2`), then run `python tools/draw_kit11_wiring.py` and `node tools/render_kit11_wiring.cjs`. The generator reads the GPIO definitions from the tracked AIoT11 `config.h`. These tools are not required by the ordinary RTD build because the rendered assets are committed.

## Local build

```text
python -m pip install -r docs/requirements.txt
python -m sphinx -b html -n -W --keep-going docs docs/_build/html
python tools/check_html.py docs/_build/html
```

Open `docs/_build/html/index.html`. Every kit's `firmware.md` contains its own downloads and installation steps. Earlier shared URLs redirect to the entrance; earlier application URLs redirect to the appropriate kit's Step 3.

## Publish on Read the Docs

1. Sign into https://app.readthedocs.org/ using your own account.
2. Add/import this public repository: https://github.com/leo266/esp32-s3-all-in-one-shield . Use the public HTTPS Git URL and branch `main`.
3. Suggested project slug: `esp32-s3-all-in-one-shield`; set documentation language to English.
4. Use the root `.readthedocs.yaml`; it points to `docs/conf.py` and installs pinned documentation requirements.
5. Start the `latest` build. After success, open the public documentation URL and check all four cards, each kit's four steps, images and downloads.
6. Enable/verify the GitHub webhook integration so subsequent pushes rebuild automatically. If the slug is already taken, use the slug assigned to your project; this repository does not assume that an uncreated RTD URL is live.

All tutorial pages are part of one RTD project. Each kit has its own section and URL beneath that project. Firmware/source downloads are hosted by GitHub; the instructional content stays on RTD.

## Firmware

The four-item preview and seven-item GC0308 applications retain their supplied local release versions. The dedicated eleven-item board adds DHT11, HC-SR04 and eight-LED strip tools while preserving LCD and audio pins. See the online validation page before treating a build as physically accepted.

Complete source packages, including third-party dependencies, are attached to the tagged GitHub release. The `firmware/aiot11` directory contains the new board and integration patch for convenient review. Build the complete source package, not that board directory alone.
