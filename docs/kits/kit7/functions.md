# Step 3 — Use and test the factory voice and vision firmware

**The 7-item kit ships with its matched firmware already installed. Use the factory application after Step 2; flashing is not the first-use step.** If no application starts after checking the wiring and power, [go to Step 4](firmware.md) to restore it, then return here.

## 3.1 Connect Wi-Fi and activate the factory application

The assistant firmware is preinstalled. Complete the following account, network and binding actions inside this kit tutorial. If no assistant application starts after the Step 2 wiring checks, go to [Step 4](firmware.md), restore the matched image, then return here.

The platform pictures below reuse the existing illustrated steps in the [setup tutorial selected by the product owner](https://lafvin-desktop-ai-gimbal-robot.readthedocs.io/en/latest/ConfigureXiaozhi.html). They show the common XiaoZhi backend. Follow this kit's hardware instructions and use your own account, current codes and hotspot name. Platform labels and appearance may change.

### 3.1.1 Open XiaoZhi Console

Visit [xiaozhi.me](https://xiaozhi.me/), select English if needed, and click **Console**. This is the public service used by the supplied assistant firmware.

```{figure} ../../_static/reference/xiaozhi/step-01.png
:alt: Console entry on the XiaoZhi homepage
:width: 820px
:align: center

Open Console. Reference screenshot with its original arrow.
```

### 3.1.2 Select your country and enter your phone number

On the **SMS Code** sign-in tab, open the country-code selector and choose the code for your own number. Enter the phone number in the adjacent field. The default +86 in this picture is an example.

```{figure} ../../_static/reference/xiaozhi/step-02.png
:alt: Country selector and phone number field
:width: 820px
:align: center

Choose your country code, then enter your own phone number.
```

### 3.1.3 Complete verification and sign in

Enter the image verification code shown in your current browser. Click **Send code**, complete any verification requested by the service yourself, and enter the SMS code received on your phone.

Read the User Agreement and Privacy Policy. If you agree, select the checkbox and click **Login**. A code pictured here cannot be reused. If a code expires, request another after the site's cooldown.

```{figure} ../../_static/reference/xiaozhi/step-03.png
:alt: Image code, Send code, terms and Login controls
:width: 820px
:align: center

The marked controls show the verification and sign-in sequence.
```

### 3.1.4 Complete a first-time profile

If **Complete your profile** appears, enter the information requested by the service and confirm. The reference shows required birth-date fields and an optional emergency contact. Enter your own information directly on the platform. Existing accounts may open the console without this step.

```{figure} ../../_static/annotated/reference-profile.svg
:alt: Required profile fields and Confirm button
:width: 820px
:align: center

Complete the required profile fields if shown, then confirm.
```

```{figure} ../../_static/reference/xiaozhi/step-05.png
:alt: Agents console after signing in
:width: 820px
:align: center

Checkpoint: the Agents console opens. The reference account's agent details are obscured.
```

### 3.1.5 Optional: configure password sign-in

You can continue with SMS sign-in. If you want password sign-in, open the upper-right user menu and choose **Account Settings**.

```{figure} ../../_static/reference/xiaozhi/step-06.png
:alt: Account Settings in the user menu
:width: 820px
:align: center

Open Account Settings from the user menu.
```

```{figure} ../../_static/reference/xiaozhi/step-07.png
:alt: Sign-in and security settings
:width: 820px
:align: center

Choose Sign-in & security, then Update Password if desired.
```

```{figure} ../../_static/annotated/reference-password.svg
:alt: Empty password and confirmation fields
:width: 820px
:align: center

Complete the password form yourself. This reference contains no password.
```

Keep the password private. This optional account step does not change the board firmware.

### 3.1.6 Start the device's Wi-Fi setup

Power the assembled kit. With no saved network, the firmware creates a **Xiaozhi-…** hotspot and displays a setup message. For a device with saved Wi-Fi, restart and short-press **BOOT during startup** to request configuration. A BOOT click in standby controls conversation instead.

```{figure} ../../_static/annotated/hardware-connect.svg
:alt: This mainboard's RESET and BOOT buttons
:width: 700px
:align: center

Use this board's RESET and BOOT buttons. The reference robot's power controls do not apply.
```

Open Wi-Fi settings on your phone and join the hotspot named on your device's screen. Stay connected if the phone warns that this temporary network has no internet.

```{figure} ../../_static/reference/xiaozhi/step-10.png
:alt: Phone joining a XiaoZhi hotspot
:width: 450px
:align: center

Join your own device hotspot. Xiaozhi-8701 is the reference device's name only.
```

### 3.1.7 Connect to your router

The local setup page should open after joining the hotspot. If it does not, enter **http://192.168.4.1** while still connected to that hotspot.

Select your router's **2.4 GHz** SSID, enter its Wi-Fi password and click **Connect**. Refresh the network list if needed. If a manual SSID option is available, enter the name exactly, including uppercase/lowercase letters.

```{figure} ../../_static/reference/xiaozhi/step-11.png
:alt: Local Wi-Fi configuration page and Connect action
:width: 820px
:align: center

Choose a 2.4 GHz router and enter its password. Network names in the picture are examples.
```

Wait for the assistant to join the router. Return the phone/computer to its normal internet connection before opening the cloud console again. The router password and XiaoZhi account password are different credentials.

**Checkpoint:** the assistant should leave hotspot setup and reach the service. If it returns to setup, check the password, signal and 2.4 GHz router support.

### 3.1.8 Add the device with its six-digit code

Keep the assistant online. When activation is requested, read or listen to its **six-digit device code**. On the console's Agents page, click **Add Device**.

```{figure} ../../_static/reference/xiaozhi/step-12.png
:alt: Add Device on the Agents page
:width: 820px
:align: center

Choose Add Device in your console.
```

```{figure} ../../_static/reference/xiaozhi/step-13.png
:alt: Six-digit device activation form
:width: 820px
:align: center

Enter the fresh code from your physical device, then choose Add.
```

Wait for the assistant to appear under the agent and return to standby. If the code expires, obtain a fresh one. This activation code is different from an SMS login code, Wi-Fi password or COM number.

If a **Device Access Agreement** or access-version choice appears, read its current terms. The reference shows **Open Source** and **Start Using** for open-source hardware. Service limits, availability and model choices are determined by the backend; review the current information before accepting.

```{figure} ../../_static/reference/xiaozhi/step-15.png
:alt: Open Source access option and Start Using button
:width: 820px
:align: center

Reference access choice. Read the current service terms before choosing Start Using.
```

### 3.1.9 Configure the voice, language and role

Open the agent's role settings. Give it a recognizable name, choose your preferred dialogue language (**English** is used in this tutorial's examples), select an available voice and model, and enter the behavior you want.

```{tip}
**Choose the language you want to speak with XiaoZhi.** The **Dialogue Language** setting controls the main language of your conversations. For example, for a Spanish conversation, select **Spanish / Español**, choose a voice for that language and preview it.

Common dialogue-language choices include **English, Spanish, Mandarin Chinese, Cantonese, Japanese, Korean, French, German, Italian, Portuguese, Russian, Arabic, Vietnamese, Indonesian, Hindi, Thai, Turkish, Polish, Dutch and Malay**. Check the language dropdown in your own [XiaoZhi Console](https://xiaozhi.me/console/agents) for the available choices; languages and voices can vary with the selected service and account.

Make the role's reply-language instruction match your selection. For Spanish, change the example's first line from `Answer in English.` to `Answer in Spanish.` Click **Save**, reconnect or restart the device, then try a short conversation in your chosen language. Speak the tutorial's example commands in that language too. See the [official role, voice and model settings guide](https://docs.xiaozhi.me/en/console/).
```

```{figure} ../../_static/annotated/reference-role.svg
:alt: Dialogue language, voice and role configuration
:width: 820px
:align: center

Choose the dialogue language and voice, then write the agent role.
```

A useful starting role for this kit is:

```text
Answer in English. Keep replies short and clear.
When asked to look, use the camera tool.
When asked to read a sensor or move hardware, call the device tool and use its result.
Never invent a sensor value or claim success when a tool reports an error.
If an online information lookup is unavailable, say so.
```

Scroll down and click **Save**. Reopen the settings to check that the changes were saved. Reset/reconnect the device if requested by the console.

```{figure} ../../_static/reference/xiaozhi/step-17.png
:alt: Save button below model settings
:width: 820px
:align: center

Save the role configuration. Choose from the models available to your own account.
```



### 3.1.10 Test the first conversation

Wait for standby, then say **Hi ESP** or short-press BOOT. Start a conversation in the language you selected. For English, say “Hello. Please answer in English.” For Spanish, try “Hola. Por favor, responde en español.” Check speech recognition, speaker playback and the display's conversation state.

The following cases show how to test conversation, camera questions and the available hardware. Check each visible result yourself.

### 3.1.11 If setup stops at a checkpoint

| Symptom | What to check |
|---|---|
| No SMS arrives | Country code, phone number, service cooldown and mobile coverage |
| No device hotspot | Correct assistant firmware; restart and click BOOT during startup |
| No local setup page | Stay on the device hotspot and enter http://192.168.4.1 |
| Router connection fails | Exact SSID/password, 2.4 GHz support and signal |
| Activation code fails | Obtain a fresh code from this device |
| Voice works but camera/tools do not | Model capabilities, role, firmware and actual hardware |

These are reference captures reused at the product owner's request, rather than evidence of a newly activated local device. Original image URLs are recorded with the project assets. Wi-Fi entry behavior follows this board's code and the [official binding guide](https://docs.xiaozhi.me/en/getting-started/wifi-and-binding.html).


## 3.2 Test a basic English conversation

1. Wait for standby after network connection and activation.
2. Say **Hi ESP**, or short-press BOOT in standby.
3. Say “Hello. Please answer in English.”
4. Wait for the reply to finish before asking another question.

**Expected:** the microphone recognizes your speech, the speaker replies and the screen changes its conversation state. Local firmware prompts are English; the agent settings determine its reply language.

```{figure} ../../_static/approved/kit7/03_Xiaozhi_Application.png
:alt: Conversation use case. Check the microphone, speaker and display together.
:width: 760px
:align: center

Conversation use case. Check the microphone, speaker and display together.
```

**If it fails:** move closer to the microphone, uncover its opening and lower speaker volume if there is feedback. Check the router connection and backend status if wake-up works but no reply arrives. Repeated resets while speaking usually require checking the USB cable and supply.

## 3.3 Test multilingual dialogue

1. Wake the assistant with **Hi ESP**.
2. Say “Please speak English. Teach me how to greet someone in Spanish.”
3. Ask “Now give me a greeting in French and explain it in English.”
4. Listen for the requested language and a clear explanation.

**Expected:** a language-learning exchange through the same microphone and speaker. The chosen backend model and role affect its wording and supported languages.

```{figure} ../../_static/approved/kit7/xiaozhi_AI多语言对话_英文应用场景_v1.png
:alt: Illustrated multilingual conversation. Use your own questions to compare replies.
:width: 760px
:align: center

Illustrated multilingual conversation. Use your own questions to compare replies.
```

## 3.4 Test a weather conversation

1. Wake the assistant and name the city you want to ask about.
2. Ask “Can you check today's weather for this city?”
3. Ask it to state if live weather information is unavailable.
4. Compare a claimed current result with a current local weather source.

**Expected:** either an answer using an available backend weather capability or an explicit statement that a live lookup is unavailable. A plausible number by itself is not proof of a live lookup. This is different from a local DHT11 room measurement.

```{figure} ../../_static/approved/kit7/xiaozhi_AI天气对话_英文应用场景_v1.png
:alt: Illustrated weather dialogue. The values are examples and are not room-sensor measurements.
:width: 760px
:align: center

Illustrated weather dialogue. The values are examples and are not room-sensor measurements.
```

## 3.5 Test camera-based conversation

1. Place a recognizable object in even light and keep it still in front of the camera.
2. Say “Hi ESP. Take a new photo with your camera and describe the object in front of you.”
3. Compare the answer with the object's actual color and shape.
4. Replace it with a different object and explicitly request a **new photo**.

**Expected:** the server requests the camera tool, the GC0308 supplies a new capture, and the configured vision service analyzes it. If the agent says it cannot see, check that a vision-capable model/service is available, save the role/model settings and reconnect.

```{figure} ../../_static/approved/kit7/xiaozhi_AI相机识别网球_英文应用场景_v2_去标志.png
:alt: Illustrated tennis-ball recognition. Repeat with a different real object to check that a new capture is used.
:width: 760px
:align: center

Illustrated tennis-ball recognition. Repeat with a different real object to check that a new capture is used.
```

The assistant takes a still image for a cloud request. Its screen does not continuously show the offline live-preview application. It does not save these test photos to TF. Point the camera only at information you intend to send to your chosen service, and verify model answers yourself.

**Continue:** [Step 4 — Restore firmware and download the source](firmware.md).
