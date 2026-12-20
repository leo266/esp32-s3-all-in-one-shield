# Step 4 — Restore firmware and download the source

**Your 11-item kit is shipped with firmware installed. This section is for a missing program, recovery, updating or source development.** For normal use, start with [Step 3](functions.md). Installing a different application replaces the current one and can overwrite saved Wi-Fi/settings.

## 4.1 Download firmware by project

Project 5 is already installed at the factory. Start with {ref}`Project 5 in Step 3 <kit11-project5>` for normal use. Install another project only when you want that focused test; installing a different merged application replaces the current one and may overwrite saved Wi-Fi/settings. Match the project's external wiring in Step 3 before flashing.

| Project | Firmware features | External wiring for this project | Download, merged image at **0x0** |
|---|---|---|---|
| **Project 1 — RGB strip** | MCP color and pixel control | Strip only: DIN48, 3V3, G | {download}`opendot-aiot11-project1.bin <../../_static/downloads/opendot-aiot11-project1.bin>` |
| **Project 2 — Servo** | MCP servo movement | Servo only: signal14, 3V3, G | {download}`opendot-aiot11-project2.bin <../../_static/downloads/opendot-aiot11-project2.bin>` |
| **Project 3 — Camera conversation + servo** | GC0308 still-image conversation and servo MCP | Servo only: signal14, 3V3, G | {download}`opendot-aiot11-project3.bin <../../_static/downloads/opendot-aiot11-project3.bin>` |
| **Project 4 — Ultrasonic** | MCP distance measurement | Ultrasonic sensor only: TRIG48, ECHO46, 3V3, G | {download}`opendot-aiot11-project4.bin <../../_static/downloads/opendot-aiot11-project4.bin>` |
| **Project 5 — Integrated factory firmware** | RGB + servo + DHT11 + GC0308 conversation + regular XiaoZhi dialogue | Strip DIN48 + servo14 + DHT11 DATA3, all 3V3/G | {download}`opendot-aiot11-project5.bin <../../_static/downloads/opendot-aiot11-project5.bin>` |

Project 5 is the current integrated factory release with Wi-Fi/camera status blinking. Projects 1–4 keep their existing focused firmware and wiring; the new status blink applies only to Project 5.

- **Project 1–4 version:** 2.5.3-aiot11.4, ESP32-S3 N16R8 with GC0308.
- **Project 5 factory version:** 2.5.3-aiot11.5.
- **Checksums:** {download}`SHA256SUMS.txt <../../_static/downloads/SHA256SUMS.txt>`.
- **Complete five-project source:** [ESP32S3_AIoT11_Five_Project_Source_v2.5.3-aiot11.5.zip](https://github.com/leo266/esp32-s3-all-in-one-shield/releases/download/v1.6.0/ESP32S3_AIoT11_Five_Project_Source_v2.5.3-aiot11.5.zip).
- **Hardware wiring:** [Step 2 — standard Project 5 connections](connections.md); each focused project has its wiring directly in [Step 3](functions.md).

The online and offline tools install the same merged BIN at offset **0x0**. The LCD on LCD2/BL38, audio, GC0308 camera ribbon and GPIO0 BOOT button remain fixed. The camera is initialized only in Projects 3 and 5; DHT11 is initialized only in Project 5.
```{tip}
After Wi-Fi is ready, the onboard RGB slowly blinks **blue** if no usable camera is detected, or **purple** after the camera captures a valid frame. Both colors use **50% brightness**, **1 second on / 1 second off**.

The onboard RGB and the strip’s first pixel share GPIO48 and blink together. Your first RGB strip command takes priority and stops the status blink until the next restart.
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

(kit11-project-flash-online)=

### A2. Select this device, firmware and version

Open the matching Project link in the opendot installer:

- [Project 1 — RGB strip](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-project1).
- [Project 2 — Servo](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-project2).
- [Project 3 — Camera conversation + servo](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-project3).
- [Project 4 — Ultrasonic sensor](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-project4).
- [Project 5 — Integrated factory firmware](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11-project5).

In Flash Pipeline, confirm the **11-item kit** picture, then choose the intended **Project 1–5** firmware and version. Project 5 is the factory application; the other four have focused tests and project-specific wiring. Read the selected firmware notes before opening Flash. Use one project at a time and connect only the external module or modules named for that project in Step 3.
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
:alt: Historical real install confirmation for the factory image, captured before it was labeled Project 5 in the firmware selector.
:width: 760px
:align: center

Review the selected project and wiring notes, select the acknowledgment, then Install. This workflow screenshot uses the earlier **RGB + servo + DHT11** label. Select **Project 5**, version **2.5.3-aiot11.5**, for the current integrated factory application.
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
:alt: Actual COM9 verified write of the factory image version 2.5.3-aiot11.3, captured before that image was listed as Project 5.
:width: 760px
:align: center

This earlier COM9 capture illustrates 100%, Flash write verified, and Flashing complete. Select the current version listed above before writing. Projects 1–4 use the same write and verification sequence with their own firmware selection and wiring.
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

(kit11-project-flash-offline)=

### B3. Load the selected project image at 0x0

Download the chosen project BIN from the Step 4.1 table. Place it in the extracted tool folder beside the executable, or browse to its download location.

In the first file row, browse to the selected project image, check that row and enter **0x0** in the address field. Leave all other firmware rows unchecked. Project filenames are:

| Selected project | Merged BIN |
|---|---|
| Project 1 — RGB strip | `opendot-aiot11-project1.bin` |
| Project 2 — Servo | `opendot-aiot11-project2.bin` |
| Project 3 — Camera conversation + servo | `opendot-aiot11-project3.bin` |
| Project 4 — Ultrasonic | `opendot-aiot11-project4.bin` |
| Project 5 — Integrated factory firmware | `opendot-aiot11-project5.bin` (the preinstalled Project 5 release) |

The workflow screenshot below uses the earlier filename `opendot-aiot11-rgb.bin`. For the current integrated factory application, select the downloaded `opendot-aiot11-project5.bin` listed above.

Keep **DoNotChgBin** enabled where available so the image header is preserved. In 3.9.10 and later, SPI mode/speed normally follow the image build settings. Select the actual **COM** port and **460800 BAUD**. The offline screenshot demonstrates the merged-image address and serial settings; always select the filename that matches the project wired in Step 3.

```{figure} ../../_static/annotated/esp-tool-rgb.svg
:alt: Actual ESP Flash Download Tool screenshot for the Project 5 factory merged image at 0x0, with DoNotChgBin, COM9 and 460800 baud.
:width: 760px
:align: center

This workflow screenshot shows the earlier factory filename. Select the current Project 5 download, or the matching Project 1–4 file from the table above. The merged-image address, port and baud steps are the same.
```

### B4. Start writing and wait for FINISH

Click **START**. If download entry fails, hold BOOT, press/release RESET, release BOOT and retry. Keep the cable connected through writing and verification. Wait for the successful **FINISH** state. If the tool reports an error, check the cable, port and selected file/address; an error is not successful completion.

The separate **ERASE** action removes all flash contents. Use it only when you intend a clean recovery and have recorded settings you need. Close the online flasher and other serial monitors before using this tool, because one port cannot be owned by two programs.

```{figure} ../../_static/annotated/esp-tool-finish.svg
:alt: Actual offline Project 5 factory write: FINISH indicates the tool completed the download. Select the matching Project 1–5 BIN before installing another project.
:width: 760px
:align: center

Actual offline Project 5 factory write: FINISH indicates the tool completed the download. Select the matching Project 1–5 BIN before installing another project.
```

### B5. Start the application and repeat the test

Press RESET with BOOT released. Return to [Step 3](functions.md) and repeat this kit's actual function tests.

## 4.4 Understand and build the complete source

You do not need to compile to use the factory firmware or a prebuilt BIN. For development, download the complete source ZIP above, retain its bundled components, models, display assets and license notices, and install ESP-IDF **6.1.x** separately.

Extract the ZIP to a short path such as `C:\esp\ESP32S3_AIoT11`. In an activated ESP-IDF terminal, choose the variant matching the project wiring:

```powershell
# Build any one of the five project variants
.\build.cmd -Variant project1
.\build.cmd -Variant project2
.\build.cmd -Variant project3
.\build.cmd -Variant project4
.\build.cmd -Variant project5

# Optional: flash a selected project through CH343
.\flash.cmd COM9 -Variant project1
```

Replace `COM9` with your CH343 port and `project1` with the selected project. The matching board builds are `gotry-shield-aiot11-project1` through `gotry-shield-aiot11-project5`. Outputs go to **firmware/project1/** through **firmware/project5/**; each folder contains its merged BIN, application, partitions, speech/UI assets and checksums.

| Source entry | Project-specific behavior |
|---|---|
| `main/boards/gotry-shield-aiot11/config.h` | Selects the GPIO48 owner and enables only the selected strip, servo, DHT11, ultrasonic and camera features |
| `compact_wifi_board_s3cam.cc` | Keeps BOOT0 listening; initializes the camera in Projects 3 and 5 and registers servo tools in Projects 2, 3 and 5 |
| `aiot_peripherals.h / .cc` | Registers RGB tools in Projects 1 and 5, ultrasonic in Project 4, and DHT11 in Project 5 |
| `sensor_decode.h` | Checks DHT frames, ultrasonic range and RGB brightness limits |

GPIO0 remains the BOOT button and UART0 stays available through CH343. The full source ZIP includes the XiaoZhi application, models, UI assets, managed components and their licenses. ESP-IDF and the compiler are installed separately.

**Continue:** [Return to Step 3 and test the restored program](functions.md).
