# Step 3 — Configure and start XiaoZhi AI conversation

**The 7-item kit ships with its matched firmware already installed. Use the factory application after Step 2; flashing is not the first-use step.** If no application starts after checking the wiring and power, [go to Step 4](firmware.md) to restore it, then return here.

## 3.1 Connect Wi-Fi and activate the factory application

The assistant firmware is preinstalled. Complete the following account, network and binding actions inside this kit tutorial. If no assistant application starts after the Step 2 wiring checks, go to [Step 4](firmware.md), restore the matched image, then return here.

**From power-on to your first conversation**

Follow the arrows below. Click a box to jump to its detailed instructions. Steps **3.1.1–3.1.2** connect the device, **3.1.3–3.1.6** set up your account, **3.1.7–3.1.8** activate and configure XiaoZhi, and **3.1.9** starts your first conversation. Use **3.1.10** if a step needs troubleshooting.

```{raw} html
<nav id="kit7-setup-flow" class="setup-flow" aria-label="Wi-Fi setup, account registration and device activation flow">
  <ol class="setup-flow__steps">
    <li>
      <a href="#kit7-setup-step1">
        <span class="setup-flow__step">3.1.1 · Device power</span>
        <strong>Power on the ESP32</strong>
        <span>Use USB or the Shield power input. Read the Wi-Fi setup screen.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step2">
        <span class="setup-flow__step">3.1.1–3.1.2 · Home Wi-Fi</span>
        <strong>Connect your home Wi-Fi</strong>
        <span>Join the device hotspot, select your router and enter its Wi-Fi password.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step2">
        <span class="setup-flow__step">3.1.2 · Device screen</span>
        <strong>Get the six-digit code</strong>
        <span>After Wi-Fi connects, the ESP32 screen displays its activation code.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step3">
        <span class="setup-flow__step">3.1.3–3.1.6 · Account</span>
        <strong>Register at xiaozhi.me</strong>
        <span>Open Console, verify your phone number and complete your profile to access the conversation service.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step7">
        <span class="setup-flow__step">3.1.7 · Console</span>
        <strong>Click “Add Device”</strong>
        <span>Keep the ESP32 connected to Wi-Fi and open Add Device in your account.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step7">
        <span class="setup-flow__step">3.1.7 · Activation</span>
        <strong>Enter the six-digit code</strong>
        <span>Use the current code on your ESP32 screen and confirm the binding.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step8">
        <span class="setup-flow__step">3.1.7–3.1.8 · Ready to talk</span>
        <strong>Activate and configure</strong>
        <span>After binding succeeds, choose the dialogue language, voice and role. Save the settings.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step9">
        <span class="setup-flow__step">3.1.9 · Wake up</span>
        <strong>Say “Hi ESP” or press BOOT</strong>
        <span>Wait for standby, then use the wake phrase or short-press BOOT to start listening.</span>
      </a>
    </li>
    <li>
      <a href="#kit7-setup-step9">
        <span class="setup-flow__step">3.1.9 · Function test</span>
        <strong>Start a conversation</strong>
        <span>Speak in your selected language and check the reply. Continue with the tests in Sections 3.2–3.5.</span>
      </a>
    </li>
  </ol>
  <a class="setup-flow__help" href="#kit7-setup-step10">3.1.10 · Need help? Check the setup troubleshooting table.</a>
</nav>
```

(kit7-setup-step1)=

### 3.1.1 Start the device's Wi-Fi setup

The firmware is preinstalled at the factory so you can quickly try the conversation feature. After completing the hardware connections in Step 2, power the kit through the mainboard's **CH343 USB-C** port or the Shield's **7–12 V external DC input**. Use one power source for this setup and check the DC adapter polarity before connecting it. The screen will show **Wi-Fi Configuration** and the device hotspot name, as shown below.

```{figure} ../../_static/screenshots/xiaozhi-setup/hardware-connect-new.png
:alt: The ESP32-S3 CAM kit screen shows Wi-Fi Configuration and its hotspot name.
:width: 700px
:align: center

Read the hotspot name on your own screen. This example shows Xiaozhi-8701.
```

Open Wi-Fi settings on your phone and join the hotspot named on your device's screen. Stay connected if the phone warns that this temporary network has no internet.

```{figure} ../../_static/screenshots/xiaozhi-setup/phone-hotspot-new.webp
:alt: Phone Wi-Fi settings with the device hotspot Xiaozhi-8701 selected.
:width: 450px
:align: center

Select the hotspot matching the name on your device's screen.
```

If the device already has saved Wi-Fi settings and does not show the setup screen, restart it and short-press **BOOT during startup** to open Wi-Fi setup.

(kit7-setup-step2)=

### 3.1.2 Connect to your router

The local setup page should open after joining the hotspot. If it does not, enter **http://192.168.4.1** while still connected to that hotspot.

Select your router's **2.4 GHz** SSID, enter its Wi-Fi password and click **Connect**. Refresh the network list if needed. If a manual SSID option is available, enter the name exactly, including uppercase/lowercase letters.

```{figure} ../../_static/screenshots/xiaozhi-setup/router-wifi-new.png
:alt: Local Wi-Fi setup at 192.168.4.1. Select your home network, enter its password and click Connect.
:width: 820px
:align: center

Select your home Wi-Fi name, enter its password and click Connect. The marked fields show where to enter your own network details.
```

Wait for the assistant to join the router. Return the phone/computer to its normal internet connection before opening the cloud console again. The router password and XiaoZhi account password are different credentials.

Once the ESP32 connects to your home Wi-Fi and reaches the XiaoZhi service, its screen will show a **six-digit activation code**, as shown below. Keep the device powered on and connected while you complete account registration and binding in the next steps.

```{figure} ../../_static/screenshots/xiaozhi-setup/active-code.png
:alt: The kit screen shows Activation, xiaozhi.me and a six-digit device activation code.
:width: 700px
:align: center

Use the current six-digit activation code on your own device. The code in this picture is an example.
```

**Checkpoint:** write down the current code or keep the screen visible. If the device returns to Wi-Fi setup, check your router password, 2.4 GHz network and signal. If you already activated this device, it may go straight to standby.

(kit7-setup-step3)=

### 3.1.3 Open XiaoZhi Console

Visit [xiaozhi.me](https://xiaozhi.me/), select English if needed, and click **Console**. This is the public service used by the supplied assistant firmware.

```{figure} ../../_static/reference/xiaozhi/step-01.png
:alt: Console entry on the XiaoZhi homepage
:width: 820px
:align: center

Open Console. Reference screenshot with its original arrow.
```

(kit7-setup-step4)=

### 3.1.4 Select your country and enter your phone number

On the **SMS Code** sign-in tab, open the country-code selector and choose the code for your own number. Enter the phone number in the adjacent field. The default +86 in this picture is an example.

```{figure} ../../_static/reference/xiaozhi/step-02.png
:alt: Country selector and phone number field
:width: 820px
:align: center

Choose your country code, then enter your own phone number.
```

(kit7-setup-step5)=

### 3.1.5 Complete verification and sign in

Enter the image verification code shown in your current browser. Click **Send code**, complete any verification requested by the service yourself, and enter the SMS code received on your phone.

Read the User Agreement and Privacy Policy. If you agree, select the checkbox and click **Login**. A code pictured here cannot be reused. If a code expires, request another after the site's cooldown.

```{figure} ../../_static/reference/xiaozhi/step-03.png
:alt: Image code, Send code, terms and Login controls
:width: 820px
:align: center

The marked controls show the verification and sign-in sequence.
```

(kit7-setup-step6)=

### 3.1.6 Complete a first-time profile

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

(kit7-setup-step7)=

### 3.1.7 Add the device with its six-digit code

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

For example, the device in the activation-screen picture above shows **309664**. Enter **3 → 0 → 9 → 6 → 6 → 4** in the six code boxes, then click **Add**. Use the current code displayed on your own device when activating your kit.

Wait for the assistant to appear under the agent and return to standby. If the code expires, obtain a fresh one. This activation code is different from an SMS login code, Wi-Fi password or COM number.

If a **Device Access Agreement** or access-version choice appears, read its current terms. The reference shows **Open Source** and **Start Using** for open-source hardware. Service limits, availability and model choices are determined by the backend; review the current information before accepting.

```{figure} ../../_static/reference/xiaozhi/step-15.png
:alt: Open Source access option and Start Using button
:width: 820px
:align: center

Reference access choice. Read the current service terms before choosing Start Using.
```

(kit7-setup-step8)=

### 3.1.8 Configure the voice, language and role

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

(kit7-setup-step9)=

### 3.1.9 Test the first conversation

Wait for standby, then say **Hi ESP** or short-press BOOT. Start a conversation in the language you selected. For English, say “Hello. Please answer in English.” For Spanish, try “Hola. Por favor, responde en español.” Check speech recognition, speaker playback and the display's conversation state.

The following cases show how to test conversation, camera questions and the available hardware. Check each visible result yourself.

(kit7-setup-step10)=

### 3.1.10 If setup stops at a checkpoint

| Symptom | What to check |
|---|---|
| No SMS arrives | Country code, phone number, service cooldown and mobile coverage |
| No device hotspot | Correct assistant firmware; restart and click BOOT during startup |
| No local setup page | Stay on the device hotspot and enter http://192.168.4.1 |
| Router connection fails | Exact SSID/password, 2.4 GHz support and signal |
| Activation code fails | Obtain a fresh code from this device |
| Voice works but camera/tools do not | Model capabilities, role, firmware and actual hardware |

These are reference captures reused at the product owner's request, rather than evidence of a newly activated local device. Wi-Fi entry behavior follows this board's code and the [official binding guide](https://docs.xiaozhi.me/en/getting-started/wifi-and-binding.html).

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
