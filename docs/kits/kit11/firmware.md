# Step 4 — Restore firmware and download the source

**Your 11-item kit is shipped with firmware installed. This section is for a missing program, recovery, updating or source development.** For normal use, start with [Step 3](functions.md). Installing a different application replaces the current one and can overwrite saved Wi-Fi/settings.

## 4.1 Download the firmware for this kit

Both applications retain voice, camera conversation, BOOT click-to-talk, servo14 and DHT11 DATA3. **Choose the connected GPIO48 device before flashing.**

| Application | GPIO48 use | Download, merged image at **0x0** |
|---|---|---|
| **RGB + servo + DHT11** | Strip DIN48; ultrasonic module disconnected | {download}`opendot-aiot11-rgb.bin <../../_static/downloads/opendot-aiot11-rgb.bin>` |
| **Ultrasonic + servo + DHT11** | TRIG48 / ECHO46; RGB strip disconnected | {download}`opendot-aiot11-ultrasonic.bin <../../_static/downloads/opendot-aiot11-ultrasonic.bin>` |

- **Version:** 2.5.3-aiot11.3, ESP32-S3 N16R8 with GC0308.
- **Checksums:** {download}`SHA256SUMS.txt <../../_static/downloads/SHA256SUMS.txt>`.
- **Complete source for both builds:** [ESP32S3_AIoT11_Dual_Firmware_Source.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.3.0/ESP32S3_AIoT11_Dual_Firmware_Source.zip).
- **Hardware connections:** [Step 2](connections.md). All supplied peripherals use Shield 3V3 and G in this guide.
- **COM9 tests and scope:** [validation record](../../validation.md).

Installing one application replaces the other. Ordinary conversation and camera questions work in both; RGB control and distance measurement use their respective images. UART logging is available and GPIO0 stays the BOOT button.

## 4.2 Method A — Install online with opendot

### A1. Prepare the USB connection

Remove the TF card, confirm the Step 2 wiring, and use CH343 USB-C with a data cable. Close other serial monitors. Open desktop Chrome or Edge over HTTPS.

```{figure} ../../_static/annotated/hardware-connect.svg
:alt: Use CH343 for either installation method; BOOT and RESET are used only if download mode is needed.
:width: 760px
:align: center

Use CH343 for either installation method; BOOT and RESET are used only if download mode is needed.
```

### A2. Select this device, firmware and version

Open the matching installer link:

- [RGB + servo + DHT11](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-rgb).
- [Ultrasonic + servo + DHT11](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-ultrasonic).

In Flash Pipeline, confirm the **11-item kit** package picture, the intended **Firmware**, and version **2.5.3-aiot11.3**. Open Version Notes and check which device belongs on GPIO48.

```{figure} ../../_static/annotated/opendot-device-kit11.svg
:alt: Choose this kit by its package picture.
:width: 760px
:align: center

Choose this kit by its package picture.
```

```{figure} ../../_static/annotated/opendot-firmware-rgb.svg
:alt: RGB configuration: strip DIN48, servo14 and DHT11 DATA3; ultrasonic module disconnected.
:width: 760px
:align: center

RGB configuration: strip DIN48, servo14 and DHT11 DATA3; ultrasonic module disconnected.
```

```{figure} ../../_static/annotated/opendot-firmware-ultrasonic.svg
:alt: Ultrasonic configuration: TRIG48 and ECHO46, servo14 and DHT11 DATA3; strip disconnected.
:width: 760px
:align: center

Ultrasonic configuration: TRIG48 and ECHO46, servo14 and DHT11 DATA3; strip disconnected.
```

### A3. Check the file and connect your port

Wait for **Firmware verified**; the site checks file size and SHA-256. Click **Connect** under Device Actions. Choose the real CH343 port in the browser prompt and confirm. A COM number such as COM9 is an example, not a universal value. Confirm **Serial connected** on the page.

```{figure} ../../_static/annotated/opendot-actions.svg
:alt: Connect the CH343 port before Flash becomes available. Erase Flash is optional and clears settings.
:width: 760px
:align: center

Connect the CH343 port before Flash becomes available. Erase Flash is optional and clears settings.
```

```{figure} ../../_static/annotated/opendot-port-com9.svg
:alt: Select the actual CH343 serial port, then confirm. COM9 and the Chinese system dialog are examples from the test computer; your port number and language may differ.
:width: 760px
:align: center

Select the actual CH343 serial port, then confirm. COM9 and the Chinese system dialog are examples from the test computer; your port number and language may differ.
```

```{figure} ../../_static/annotated/opendot-connected.svg
:alt: Serial connected confirms the port is open and Flash is available.
:width: 760px
:align: center

Serial connected confirms the port is open and Flash is available.
```

If no compatible device appears, cancel and check the data cable, CH343 connector and driver, then retry. Close any other tab or program that already owns the port.

### A4. Install the selected application

Start at **460800** flash baud; reduce it if the connection is unreliable. Decide whether to select **Erase Flash**. Full erase removes all settings; a merged image can also overwrite settings inside its written range without full erase.

Click **Flash**, read the selected release and connector requirements, select the acknowledgment checkbox, then click **Install**. Keep USB connected and the computer awake. If automatic download entry fails, hold BOOT, press/release RESET, release BOOT and retry.

```{figure} ../../_static/annotated/opendot-confirm-rgb.svg
:alt: Review the selected release and hardware notes, select the acknowledgment, then Install. This real capture shows the RGB profile.
:width: 760px
:align: center

Review the selected release and hardware notes, select the acknowledgment, then Install. This real capture shows the RGB profile.
```

```{figure} ../../_static/annotated/opendot-progress.svg
:alt: Actual transfer progress on COM9. Keep USB connected and wait for the final verified result; transfer time varies by firmware size.
:width: 760px
:align: center

Actual transfer progress on COM9. Keep USB connected and wait for the final verified result; transfer time varies by firmware size.
```

### A5. Wait for verification, then restart

Wait for the final **Flashing complete! Write verified** message or the verified/manual-reset instruction. A progress percentage alone is not completion. Before writing, the installer checks the chip and 16 MB capacity; it verifies written data before reporting success. Open Console for an error, rather than treating an interrupted transfer as a pass.

Allow the automatic reset or press RESET with BOOT released if requested. Then return to [Step 3](functions.md) and repeat the visible function tests.

```{figure} ../../_static/annotated/opendot-success-rgb.svg
:alt: Actual RGB profile write on COM9: 100%, Flash write verified, and Flashing complete. The ultrasonic profile uses the same installation sequence after changing to its matching wiring and firmware.
:width: 760px
:align: center

Actual RGB profile write on COM9: 100%, Flash write verified, and Flashing complete. The ultrasonic profile uses the same installation sequence after changing to its matching wiring and firmware.
```

## 4.3 Method B — Install offline with ESP Flash Download Tool

### B1. Download and open the official Windows tool

Download [Espressif Flash Download Tool](https://dl.espressif.com/public/flash_download_tool.zip) from the official vendor. Extract the complete ZIP to a short folder and run its executable. The reference version for this tutorial is **3.9.11**. After obtaining the tool and this kit's BIN, writing can be done without the website.

### B2. Choose this chip and connection type

Choose **ChipType: ESP32-S3**, **WorkMode: Develop**, and **LoadMode: UART**, then open the download window. Keep the board on the CH343 connection.

```{figure} ../../_static/annotated/esp-tool-chip.svg
:alt: Select ESP32-S3, Develop and UART in the official download tool.
:width: 760px
:align: center

Select ESP32-S3, Develop and UART in the official download tool.
```

### B3. Load this kit’s merged image at 0x0

For the illustrated setup, place the downloaded BIN in the extracted tool folder beside the executable. You can also browse to the BIN in another folder.

In the first file row, browse to **opendot-aiot11-rgb.bin** or **opendot-aiot11-ultrasonic.bin**, matching the Step 2 wiring, select its row checkbox and enter **0x0** in the address field. Leave every other firmware row unchecked. Do not add separate bootloader/partition files alongside this merged BIN.

Keep **DoNotChgBin** enabled where available so the original image header is preserved. In 3.9.10 and later, SPI mode/speed normally follow the image build settings. Select the actual **COM** port and **460800 BAUD**.

```{figure} ../../_static/annotated/esp-tool-rgb.svg
:alt: RGB merged image: opendot-aiot11-rgb.bin at 0x0, row checked, actual COM9 selected and 460800 baud.
:width: 760px
:align: center

RGB merged image: opendot-aiot11-rgb.bin at 0x0, row checked, actual COM9 selected and 460800 baud.
```

```{figure} ../../_static/annotated/esp-tool-ultrasonic.svg
:alt: Ultrasonic merged image: opendot-aiot11-ultrasonic.bin at 0x0. Choose this file only with TRIG48/ECHO46 wiring and the RGB strip disconnected.
:width: 760px
:align: center

Ultrasonic merged image: opendot-aiot11-ultrasonic.bin at 0x0. Choose this file only with TRIG48/ECHO46 wiring and the RGB strip disconnected.
```

### B4. Start writing and wait for FINISH

Click **START**. If download entry fails, hold BOOT, press/release RESET, release BOOT and retry. Keep the cable connected through writing and verification. Wait for the successful **FINISH** state. If the tool reports an error, check the cable, port and selected file/address; an error is not successful completion.

The separate **ERASE** action removes all flash contents. Use it only when you intend a clean recovery and have recorded settings you need. Close the online flasher and other serial monitors before using this tool, because one port cannot be owned by two programs.

```{figure} ../../_static/annotated/esp-tool-finish.svg
:alt: Actual offline RGB write: FINISH indicates the tool completed the download. This status example applies to the same tool workflow; the file selection above must match your kit.
:width: 760px
:align: center

Actual offline RGB write: FINISH indicates the tool completed the download. This status example applies to the same tool workflow; the file selection above must match your kit.
```

### B5. Start the application and repeat the test

Press RESET with BOOT released. Return to [Step 3](functions.md) and repeat this kit's actual function tests.

## 4.4 Understand and build the complete source

You do not need to compile to use the factory program or the prebuilt BIN. For development, download the complete source ZIP above, keep its bundled components/resources/licenses, and install ESP-IDF **6.1.x** separately.

Extract into a short path, for example C:\esp\ESP32S3_AIoT11. In an activated ESP-IDF terminal:

```powershell
# RGB firmware
.\build.cmd -Variant rgb
.\flash.cmd COM9 -Variant rgb

# Ultrasonic firmware
.\build.cmd -Variant ultrasonic
.\flash.cmd COM9 -Variant ultrasonic
```

Replace COM9 with the actual port. The supplied script selects the matching board configuration; do not copy only one .cc file into an empty project.

| Source entry | Purpose |
|---|---|
| main/boards/gotry-shield-aiot11/config.h | Two mutually exclusive GPIO48 profiles and BOOT0 |
| compact_wifi_board_s3cam.cc | Camera, display, audio and servo tools |
| aiot_peripherals.h / .cc | DHT11 plus the selected ultrasonic or strip tools |
| sensor_decode.h | DHT checksum, distance range and brightness logic |

The script selects **gotry-shield-aiot11-rgb** or **gotry-shield-aiot11-ultrasonic** through the canonical board build entry. Outputs are placed in **firmware/rgb/** or **firmware/ultrasonic/**. Each folder contains its merged BIN, partition images and SHA256SUMS.txt. GPIO0 remains BOOT and UART0 remains available on CH343 in both builds.

The board-review files on GitHub show the implementation and integration patch. Use the complete ZIP to compile; it includes the application, models, UI assets, vendored components and their licenses. ESP-IDF and the compiler are installed separately.

**Continue:** [Return to Step 3 and test the restored program](functions.md).
