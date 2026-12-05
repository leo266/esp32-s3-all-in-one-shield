# Dependencies and notices

Application code and web UI: opendot, Apache License 2.0. See LICENSE.

The complete source ZIP includes the following unmodified local components and their license files:

- Espressif esp32-camera **2.1.8**, Apache-2.0. Source: https://github.com/espressif/esp32-camera . Component metadata records commit `b0556a78e13d42974aae19116f8a1e14c29b0f4d`. Includes camera sensor drivers and the software JPEG encoder with its original notices.
- Espressif esp_jpeg **1.3.1**, with its bundled JPEG decoder and original licenses. Source: https://github.com/espressif/idf-extra-components/tree/master/esp_jpeg . Component metadata records commit `746e83ddbea0db9c3d24993a87c4c737a60337ae`.
- ESP-IDF **6.1.x** is installed separately and preserves its own component licenses.

The GitHub review project excludes generated build folders and dependency copies. To obtain dependencies through the component registry instead of the complete source ZIP, run `idf.py add-dependency "espressif/esp32-camera==2.1.8"` from the project root before building. The registry resolves esp_jpeg from the driver's manifest. Use the bundled versions for reproducible delivery builds.
