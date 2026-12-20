# Dependencies and notices

Application code and web UI: opendot, Apache License 2.0. See LICENSE.

The complete source ZIP includes the following unmodified local components and their license files:

- Espressif esp32-camera **2.1.8**, Apache-2.0. Source: https://github.com/espressif/esp32-camera . Component metadata records commit `b0556a78e13d42974aae19116f8a1e14c29b0f4d`. Includes camera sensor drivers and the software JPEG encoder with its original notices.
- Espressif esp_jpeg **1.3.1**, with its bundled JPEG decoder and original licenses. Source: https://github.com/espressif/idf-extra-components/tree/master/esp_jpeg . Component metadata records commit `746e83ddbea0db9c3d24993a87c4c737a60337ae`.
- ESP-IDF **6.1.x** is installed separately and preserves its own component licenses.
- Espressif esp_new_jpeg **1.0.2**, ESPRESSIF MIT License for use on Espressif products. Official component archive SHA-256: `7d80c5f055fc327b588c7b30e4c081f5be42c06e890f705d52657c65c9679f50`. Component metadata records commit `daee964980d14d7fcf9da10821827399ef600577`. Source/API and notices: https://github.com/espressif/esp-adf-libs/tree/master/esp_new_jpeg . The official component includes precompiled chip-specific codec libraries, preserved in the complete project archive; their internal implementation is not supplied as application source.

The GitHub review project excludes generated build folders and dependency copies. To obtain dependencies through the component registry instead of the complete source ZIP, run `idf.py add-dependency "espressif/esp32-camera==2.1.8"` `idf.py add-dependency "espressif/esp_new_jpeg==1.0.2"` and `idf.py add-dependency "espressif/led_strip==3.0.3"` from the project root before building. The registry resolves esp_jpeg from the camera driver's manifest. Use the bundled versions for delivery builds.

- Espressif led_strip **3.0.3**, Apache-2.0. The complete project includes the unmodified component and its LICENSE file for GPIO48 status signaling.
