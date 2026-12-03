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

On the page, confirm the **product**, **kit picture** and **demonstration**. The 7- and 11-item kits can also run the separate preview application. That application replaces the voice assistant until you reinstall it.

## 3. Check the selected firmware

Read the displayed connector requirements and any release notice. Wait for **Firmware verified**. The site compares the downloaded file's size and SHA-256 with the catalog before enabling installation. Check the acknowledgment box only after confirming your wiring and understanding that installing firmware replaces the application. If the check fails, reload the page; do not continue with an unverified download.

## 4. Select your real serial port

Click **Connect and install**. In the browser's serial-device chooser, select the CH343 / USB serial device for your connected board, then click **Connect**. Choose the actual port shown on your computer. `COM9` is an example from the development computer, not a value every customer should use.

If the chooser is empty, check the data cable, CH343 driver and other programs holding the port. A phone browser or a browser without Web Serial cannot perform this operation. A driver installed successfully does not prove that a charge-only cable carries data.

## 5. Start installation

In the ESP Web Tools dialog, choose the install action for the selected demonstration and read its confirmation. If **Erase device** is offered, erasing removes saved Wi-Fi and application settings; use it for a clean installation when switching layouts or recovering a broken configuration. Confirm only after deciding whether those saved settings are needed.

If connection stays at the bootloader stage: hold **BOOT**, press and release **RESET**, then release **BOOT**, and retry. Do not hold BOOT after the installation when you want the program to start normally.

## 6. Wait for completion

Allow the erase/write/verification process to finish. Keep USB connected and the computer awake. The time depends on the selected image and connection. A progress value or a lit power LED alone is not the final success result. Wait for the installer's completed/successful message. If it reports a connection or write error, close the dialog, check the cable/port and retry at a stable connection.

## 7. Reset and test the result

Close the installer dialog and press **RESET** once with BOOT released. Then test the actual application:

| Installed application | What to do next |
|---|---|
| Camera live preview | [Move a real object and check its live on-screen image](../kits/kit4/preview.md) |
| Voice & vision | [Configure Wi-Fi, sign in and bind the six-digit code](xiaozhi.md) |
| AIoT 11-item | Configure Wi-Fi/binding, then [test each hardware tool](../kits/kit11/mcp.md) |

The installer writes a merged image at 0x0 and includes its layout and resources. Wi-Fi provisioning happens in the device's own setup page, after installation. The 11-item application reserves UART TX0 for the ultrasonic trigger and produces no normal application serial logs; use its screen and actual hardware results.

## Alternative methods and source

[Offline tools and source compilation](flash.md) cover downloadable BINs, esptool and ESP-IDF. [Firmware downloads](../downloads.md) include the same images and complete source projects.

The web installer uses [ESP Web Tools](https://esphome.github.io/esp-web-tools/) under Apache-2.0. Its [opendot source repository](https://github.com/leo266/opendot-web-flasher) includes the license notices, product catalog, manifests and deployment workflow. New products can be added to the catalog without changing the installation component.
