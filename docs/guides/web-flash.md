# Install firmware with opendot Web Flasher

The [opendot Web Flasher](https://leo266.github.io/opendot-web-flasher/) installs the released firmware directly from desktop Chrome or Edge. You do not need Python, ESP-IDF or a desktop flashing tool for this method. The site is open source and runs from the opendot GitHub repository.

## 1. Prepare the hardware

Read the [assembly guide](assembly.md). Connect the **CH343 USB-C** socket with a data cable, remove the TF card and close serial monitors. Keep the browser open and the USB cable secure during installation. Use a desktop browser that supports Web Serial and open the published **HTTPS** address.

```{figure} ../_static/annotated/hardware-connect.svg
:alt: CH343 is the download connection; RESET restarts the application and BOOT can enter download mode.
:width: 760px
:align: center

CH343 is the download connection; RESET restarts the application and BOOT can enter download mode.
```

## 2. Open the correct kit and demonstration

Use the direct link for your hardware:

| Your hardware / intended use | Open this installer selection |
|---|---|
| 3-item basic hardware | [3-item hardware guide](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit3) — no display/audio demonstration image is selected |
| Camera image on the display | [Camera live preview](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit4&demo=camera-preview) |
| Voice and camera conversation | [7-item voice & vision](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit7&demo=voice-vision) |
| Voice, camera and four peripherals | [11-item AIoT firmware](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit11&demo=aiot11) |

In **Flash Pipeline**, click **Select device** and choose the package picture matching your kit. Select the demonstration in **Firmware**, then its release in **Version**. The 7- and 11-item kits can also run the separate preview application. That application replaces the voice assistant until you reinstall it.

## 3. Check the selected firmware

Open **Version Notes** to read the connector requirements and release notice. Wait for **Firmware verified** below the pipeline. The site compares the downloaded file's size and SHA-256 with the catalog before enabling installation. The wiring acknowledgment appears later in the Flash confirmation dialog. If the download check fails, reload the page and retry.

## 4. Select your real serial port

Under **Device Actions**, click **Connect**. In the browser's serial-device chooser, select the CH343 / USB serial device for your connected board, then click **Connect**. Choose the actual port shown on your computer. `COM9` is an example from the development computer, not a value every customer should use. The page should show **Serial connected**. Connection alone does not erase or write flash.

If the chooser is empty, check the data cable, CH343 driver and other programs holding the port. A phone browser or a browser without Web Serial cannot perform this operation. A driver installed successfully does not prove that a charge-only cable carries data.

## 5. Start installation

Start at **460800** flash baud; reduce it if the connection is unreliable. Decide whether to enable **Erase Flash**. Full erase removes all saved settings. These merged BIN files also overwrite settings within their written range when full erase is unchecked, so record any needed settings before proceeding.

Click **Flash**. Review the selected kit, firmware, version and wiring requirements in the confirmation dialog. Select its acknowledgment checkbox after checking them, then click **Install**.

If connection stays at the bootloader stage: hold **BOOT**, press and release **RESET**, then release **BOOT**, and retry. Do not hold BOOT after the installation when you want the program to start normally.

## 6. Wait for completion

Allow the erase/write/verification process to finish. Before any erase/write, the installer checks that the connected chip is ESP32-S3 and has the required 16 MB Flash. It preserves image-header settings and compares the written flash with the image's MD5.

Keep USB connected and the computer awake. The time depends on the image and connection. Wait for **Flashing complete! Write verified** or the verified/manual-reset instruction. A progress value or a lit power LED alone is not completion. Use **Open Console** to read a reported error, check the cable/port and retry with a stable connection.

## 7. Reset and test the result

After completion, allow the automatic reset or press **RESET** with BOOT released if requested. Then test the actual application:

| Installed application | What to do next |
|---|---|
| Camera live preview | [Move a real object and check its live on-screen image](../kits/kit4/preview.md) |
| Voice & vision | [Configure Wi-Fi, sign in and bind the six-digit code](xiaozhi.md) |
| AIoT 11-item | Configure Wi-Fi/binding, then [test each hardware tool](../kits/kit11/mcp.md) |

The installer writes a merged image at 0x0 and includes its layout and resources. Wi-Fi provisioning happens in the device's own setup page, after installation. The 11-item application reserves UART TX0 for the ultrasonic trigger and produces no normal application serial logs; use its screen and actual hardware results.

## Alternative methods and source

[Offline tools and source compilation](flash.md) cover downloadable BINs, esptool and ESP-IDF. [Firmware downloads](../downloads.md) include the same images and complete source projects.

The web installer uses [Espressif esptool-js](https://github.com/espressif/esptool-js) under Apache-2.0. Its [opendot source repository](https://github.com/leo266/opendot-web-flasher) includes the license notices, product catalog, manifests and deployment workflow. New products and release versions can be added to the catalog.

## Console and serial monitor

**Open Console** shows connection, flash and verification messages. **Serial Monitor** opens normal application output at the selected monitor baud, usually 115200 for these projects. Its reader is released before flashing. The AIoT11 selection disables normal Serial Monitor because UART TX0 drives the ultrasonic trigger; use the screen and MCP responses for that image.
