# Step 4 — Restore firmware and download the source

**Your 4-item kit is shipped with firmware installed. This section is for a missing program, recovery, updating or source development.** For normal use, start with [Step 3](functions.md). Installing a different application replaces the current one and can overwrite saved Wi-Fi/settings.

## 4.1 Download the firmware for this kit

| Item | This kit |
|---|---|
| Application | live camera preview |
| Version | 1.2.0 |
| Target | ESP32-S3 N16R8, GC0308 |
| Firmware | {download}`camera-live-preview.bin <../../_static/downloads/camera-live-preview.bin>` |
| Write address | **0x0**, merged image |
| Hash manifest | {download}`SHA256SUMS.txt <../../_static/downloads/SHA256SUMS.txt>` |
| Complete source | [Download source ZIP](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.7.0/ESP32S3_Camera_Live_Preview_v1.2.0.zip) |

```{tip}
After the application starts, the onboard RGB slowly blinks **blue** if no usable camera is detected, or **purple** after the camera captures a valid frame. Both colors use **50% brightness**, **1 second on / 1 second off**. This offline preview application does not need Wi-Fi.
```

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

Open [the preselected 4-item opendot installer](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit4&demo=camera-preview). In Flash Pipeline, confirm your package picture under **Select device**, the matched **Firmware**, and version **1.2.0**. Open Version Notes to review the hardware requirements.

```{figure} ../../_static/annotated/opendot-device-kit4.svg
:alt: Choose this kit by its package picture.
:width: 760px
:align: center

Choose this kit by its package picture.
```

```{figure} ../../_static/annotated/opendot-firmware-kit4.svg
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

```{figure} ../../_static/annotated/opendot-confirm-kit4.svg
:alt: Review the selected release and hardware notes, select the acknowledgment, then Install. This real capture shows the 4-item application.
:width: 760px
:align: center

Review the selected release and hardware notes, select the acknowledgment, then Install. This real capture shows the 4-item application.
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

```{figure} ../../_static/annotated/opendot-success-kit4.svg
:alt: Actual 4-item application write on COM9: 100%, Flash write verified, and Flashing complete.
:width: 760px
:align: center

Actual 4-item application write on COM9: 100%, Flash write verified, and Flashing complete.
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

In the first file row, browse to **camera-live-preview.bin**, select its row checkbox and enter **0x0** in the address field. Leave every other firmware row unchecked. Do not add separate bootloader/partition files alongside this merged BIN.

Keep **DoNotChgBin** enabled where available so the original image header is preserved. In 3.9.10 and later, SPI mode/speed normally follow the image build settings. Select the actual **COM** port and **460800 BAUD**.

```{figure} ../../_static/annotated/esp-tool-kit4.svg
:alt: Real setup capture for camera-live-preview.bin. Select your own detected COM port; this capture stops before writing.
:width: 760px
:align: center

Real setup capture for camera-live-preview.bin. Select your own detected COM port; this capture stops before writing.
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

Extract into a short path, for example C:\esp\ESP32S3_Camera_Live_Preview. In an activated ESP-IDF terminal:

```powershell
.\build.cmd
.\flash.cmd COM9
```

Replace COM9 with the actual port. The supplied script selects the matching board configuration; do not copy only one .cc file into an empty project.

| Source entry | Purpose |
|---|---|
| main/main.cc — InitializeCamera | GC0308 pins, RGB565 capture and PSRAM buffers |
| InitializeDisplay / DisplayFrame | ST7789 configuration and image transfer |
| app_main | Capture, display, return buffer and error counters |
| sdkconfig.defaults / partitions.csv | N16R8 settings and flash layout |

**Continue:** [Return to Step 3 and test the restored program](functions.md).
