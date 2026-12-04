# Step 4 — Restore firmware and download the source

**Your 11-item kit is shipped with firmware installed. This section is for a missing program, recovery, updating or source development.** For normal use, start with [Step 3](functions.md). Installing a different application replaces the current one and can overwrite saved Wi-Fi/settings.

## 4.1 Download the firmware for this kit

| Item | This kit |
|---|---|
| Application | voice, camera conversation and peripheral MCP control |
| Version | 2.5.3-aiot11.1 |
| Target | ESP32-S3 N16R8, GC0308 |
| Firmware | {download}`gotry-shield-aiot11.bin <../../_static/downloads/gotry-shield-aiot11.bin>` |
| Write address | **0x0**, merged image |
| Hash manifest | {download}`SHA256SUMS.txt <../../_static/downloads/SHA256SUMS.txt>` |
| Complete source | [Download source ZIP](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.0.0/ESP32S3_AIoT11_Full_Source.zip) |

This AIoT11 downloadable build includes all four peripheral tool families. It is an engineering release with software build checks; combined physical acceptance remains pending in the [validation record](../../validation.md). Use this dedicated image for MCP tests; the 7-item image lacks the new sensor/strip tools.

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

Open [the preselected 11-item opendot installer](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11). In Flash Pipeline, confirm your package picture under **Select device**, the matched **Firmware**, and version **2.5.3-aiot11.1**. Open Version Notes to review the hardware requirements.

```{figure} ../../_static/annotated/opendot-device-kit11.svg
:alt: Choose this kit by its package picture.
:width: 760px
:align: center

Choose this kit by its package picture.
```

```{figure} ../../_static/annotated/opendot-firmware-kit11.svg
:alt: Confirm this kit, its application and the matched version before writing.
:width: 760px
:align: center

Confirm this kit, its application and the matched version before writing.
```

### A3. Check the file and connect your port

Wait for **Firmware verified**; the site checks file size and SHA-256. Click **Connect** under Device Actions. Choose the real CH343 port in the browser prompt and confirm. A COM number such as COM9 is an example, not a universal value. Confirm **Serial connected** on the page.

```{figure} ../../_static/annotated/opendot-actions.svg
:alt: Connect the CH343 port before Flash becomes available. Erase Flash is optional and clears settings.
:width: 760px
:align: center

Connect the CH343 port before Flash becomes available. Erase Flash is optional and clears settings.
```

If the browser lists no compatible device, cancel and check the data cable, CH343 connection and driver before retrying. The following real capture shows that troubleshooting state; the browser message says no compatible device was found. The port list and language depend on your computer.

```{figure} ../../_static/annotated/opendot-no-port.svg
:alt: Empty serial picker: fix the USB connection before continuing. This is not a successful connection.
:width: 760px
:align: center

Empty serial picker: fix the USB connection before continuing. This is not a successful connection.
```

### A4. Install the selected application

Start at **460800** flash baud; reduce it if the connection is unreliable. Decide whether to select **Erase Flash**. Full erase removes all settings; a merged image can also overwrite settings inside its written range without full erase.

Click **Flash**, read the selected release and connector requirements, select the acknowledgment checkbox, then click **Install**. Keep USB connected and the computer awake. If automatic download entry fails, hold BOOT, press/release RESET, release BOOT and retry.

### A5. Wait for verification, then restart

Wait for the final **Flashing complete! Write verified** message or the verified/manual-reset instruction. A progress percentage alone is not completion. Before writing, the installer checks the chip and 16 MB capacity; it verifies written data before reporting success. Open Console for an error, rather than treating an interrupted transfer as a pass.

Allow the automatic reset or press RESET with BOOT released if requested. Then return to [Step 3](functions.md) and repeat the visible function tests.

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

In the first file row, browse to **gotry-shield-aiot11.bin**, select its row checkbox and enter **0x0** in the address field. Leave every other firmware row unchecked. Do not add separate bootloader/partition files alongside this merged BIN.

Keep **DoNotChgBin** enabled where available so the original image header is preserved. In 3.9.10 and later, SPI mode/speed normally follow the image build settings. Select the actual **COM** port and **460800 BAUD**.

```{figure} ../../_static/annotated/esp-tool-kit11.svg
:alt: Real setup capture for gotry-shield-aiot11.bin. Select your own detected COM port; this capture stops before writing.
:width: 760px
:align: center

Real setup capture for gotry-shield-aiot11.bin. Select your own detected COM port; this capture stops before writing.
```

### B4. Start writing and wait for FINISH

Click **START**. If download entry fails, hold BOOT, press/release RESET, release BOOT and retry. Keep the cable connected through writing and verification. Wait for the successful **FINISH** state. If the tool reports an error, check the cable, port and selected file/address; an error is not successful completion.

The separate **ERASE** action removes all flash contents. Use it only when you intend a clean recovery and have recorded settings you need. Close the online flasher and other serial monitors before using this tool, because one port cannot be owned by two programs.

### B5. Start the application and repeat the test

Press RESET with BOOT released. Return to [Step 3](functions.md) and repeat this kit's actual function tests.

## 4.4 Understand and build the complete source

You do not need to compile to use the factory program or the prebuilt BIN. For development, download the complete source ZIP above, keep its bundled components/resources/licenses, and install ESP-IDF **6.1.x** separately.

Extract into a short path, for example C:\esp\ESP32S3_AIoT11. In an activated ESP-IDF terminal:

```powershell
.\build.cmd
.\flash.cmd COM9
```

Replace COM9 with the actual port. The supplied script selects the matching board configuration; do not copy only one .cc file into an empty project.

| Source entry | Purpose |
|---|---|
| main/boards/gotry-shield-aiot11/config.h | Unified GPIO plan |
| compact_wifi_board_s3cam.cc | Camera, display, audio and servo tools |
| aiot_peripherals.h / .cc | DHT11, ultrasonic and strip sampling/control |
| sensor_decode.h | DHT checksum, distance range and brightness logic |

Build the dedicated gotry-shield-aiot11 variant. Its normal application UART is disabled because TX0 / GPIO43 drives the ultrasonic trigger; use its LCD and actual MCP responses.

**Continue:** [Return to Step 3 and test the restored program](functions.md).
