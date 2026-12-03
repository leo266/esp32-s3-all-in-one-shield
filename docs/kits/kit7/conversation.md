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


```{figure} ../../_static/annotated/audio-headers.svg
:alt: Connect microphone, amplifier and display to their named headers. Use LCD2 / BL38.
:width: 760px
:align: center

Connect microphone, amplifier and display to their named headers. Use LCD2 / BL38.
```


The image is a connector-location reference. Follow the table and actual silkscreen for electrical connections. Keep the display pinout from the 4-item kit: SCL19, SDA20, RST21, DC47, CS45 and BL38. Remove the TF card.

## Install the matched GC0308 firmware

Use **XiaoZhi GC0308 v2.5.3** from [Downloads](../../downloads.md). The supplied validated project is named `ESP32S3_Xiaozhi_MCP_Control`; its camera/voice application can be used on the 7-item kit without attaching a servo. Unused peripheral tools do not mean that extra hardware is included. The older local `english-xiaozhi-camera` project described an OV3660 test unit; it is not the default download here.

Open [opendot Web Flasher — Voice & vision](https://leo266.github.io/opendot-web-flasher/?product=s3-shield&kit=kit7&demo=voice-vision), follow the [online installation steps](../../guides/web-flash.md), then complete [Wi-Fi, registration and activation](../../guides/xiaozhi.md). The matching merged file for offline use is `xiaozhi-peripheral-control.bin`, written at 0x0.


```{figure} ../../_static/approved/kit7/03_Xiaozhi_Application.png
:alt: Voice assistant use after Wi-Fi setup and account binding. The display shows assistant state and replies.
:width: 760px
:align: center

Voice assistant use after Wi-Fi setup and account binding. The display shows assistant state and replies.
```

## First conversation

Wait until the screen shows standby. Say **Hi ESP**, or short-press BOOT. Start with “Hello. Please answer in English.” Check that speech is recognized, the speaker replies and the screen shows the conversation state. Firmware prompts are English; the response language comes from the agent settings.

Then follow [Camera-based conversation](../../guides/vision.md). A successful text/voice conversation does not by itself prove that the visual model is enabled.

## Try a language lesson

Say “Please speak English. Teach me how to greet someone in Spanish.” Wait for the reply to finish before the next question. The agent's chosen model and role decide its reply language; the installed device prompts remain English.

```{figure} ../../_static/approved/kit7/xiaozhi_AI多语言对话_英文应用场景_v1.png
:alt: Illustrated example of a language conversation; the exact answer depends on your agent.
:width: 760px
:align: center

Illustrated example of a language conversation; the exact answer depends on your agent.
```

## Ask a current-information question

Try “Can you check today's weather for my city?” A current weather answer requires an appropriate backend capability. Tell the agent your city and ask it to state if a live lookup is unavailable. This is different from the DHT11 room reading available on the 11-item kit.

```{figure} ../../_static/approved/kit7/xiaozhi_AI天气对话_英文应用场景_v1.png
:alt: Illustrated weather conversation. It does not represent a local temperature sensor reading.
:width: 760px
:align: center

Illustrated weather conversation. It does not represent a local temperature sensor reading.
```

## Ask a camera question

Put an object in good light and ask the assistant to use its camera. Follow the [camera lesson](../../guides/vision.md) to check an actual new capture rather than accepting a guessed answer.

```{figure} ../../_static/approved/kit7/xiaozhi_AI相机识别网球_英文应用场景_v2_去标志.png
:alt: Illustrated object-recognition use case. Use your own object to verify the result.
:width: 760px
:align: center

Illustrated object-recognition use case. Use your own object to verify the result.
```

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

## Everyday use

Wake the device with **Hi ESP**, or use a short BOOT press in standby. Speak clearly near the microphone and avoid covering its opening. Reduce volume or increase the microphone/speaker spacing if you hear feedback. If the device repeatedly resets while speaking, check the USB cable and supply before changing agent settings. Network/service failures can prevent answers even when local wake-up still works.
