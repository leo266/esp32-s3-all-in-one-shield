# Build the voice and vision assistant

## Add the three audio parts

INMP441 is an I²S digital microphone. MAX98357A accepts I²S digital audio and drives the supplied speaker. Connect the microphone and amplifier to their dedicated Shield interfaces; they are not interchangeable.

| Module signal | Connection |
|---|---|
| INMP441 VDD / GND | 3.3 V / GND |
| INMP441 WS / SCK / SD | GPIO1 / GPIO2 / GPIO42 |
| INMP441 L/R | GND, left channel |
| MAX98357A VIN / GND | Dedicated Shield 3.3 V / GND |
| MAX98357A LRC / BCLK / DIN | GPIO41 / GPIO40 / GPIO39 |
| Speaker pair | Amplifier speaker + and − outputs |

The supplied speaker is identified in the local product photos as 8 Ω / 3 W. That is its label rating, not a promise of 3 W audio output from the Shield's 3.3 V amplifier supply. Do not connect either bridge speaker output to ground or directly to an ESP32 GPIO. Start at a low volume.

![Audio/display assembly reference](../../_static/images/assembly.jpg)

The photo is an assembly reference. Follow the table and actual silkscreen for electrical connections. Keep the display pinout from the 4-item kit: SCL19, SDA20, RST21, DC47, CS45 and BL38. Remove the TF card.

## Install the matched GC0308 firmware

Use **XiaoZhi GC0308 v2.5.3** from [Downloads](../../downloads.md). The supplied validated project is named `ESP32S3_Xiaozhi_MCP_Control`; its camera/voice application can be used on the 7-item kit without attaching a servo. Unused peripheral tools do not mean that extra hardware is included. The older local `english-xiaozhi-camera` project described an OV3660 test unit; it is not the default download here.

Flash the merged `xiaozhi-peripheral-control.bin` at 0x0, then follow [Wi-Fi, registration and activation](../../guides/xiaozhi.md) in order.

## First conversation

Wait until the screen shows standby. Say **Hi ESP**, or short-press BOOT. Start with “Hello. Please answer in English.” Check that speech is recognized, the speaker replies and the screen shows the conversation state. Firmware prompts are English; the response language comes from the agent settings.

Then follow [Camera-based conversation](../../guides/vision.md). A successful text/voice conversation does not by itself prove that the visual model is enabled.

## Build and restore

Extract the complete XiaoZhi GC0308 source package, preserving `managed_components`, models, fonts and licenses. In an ESP-IDF 6.1 terminal:

```powershell
cd C:\esp\ESP32S3_Xiaozhi_MCP_Control
.\build.cmd
.\flash.cmd COM9
```

The canonical equivalent is:

```text
python scripts/build.py bread-compact-wifi-s3cam --name xiaozhi-peripheral-control --language en-US --wake-word hiesp
idf.py -p COM9 flash
```

The fixed build uses the ST7789 240 × 240 variant, English resources and the Hi ESP wake model. Board pins are in `main/boards/bread-compact-wifi-s3cam/config.h`; the board source creates the camera, screen, audio and BOOT behavior. `main/application.*` handles conversation, while `main/mcp_server.*` handles tool dispatch. This source package includes its third-party components; downloading upstream main instead is not the same release.
