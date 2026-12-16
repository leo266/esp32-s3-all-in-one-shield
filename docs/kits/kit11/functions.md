# Step 3 — Configure and start XiaoZhi AI conversation and MCP hardware control

**Project 5 integrated firmware is already installed when the 11-item kit ships.** Complete the wiring in Step 2, follow {ref}`the Wi-Fi and activation steps below <kit11-wifi-setup>`, then go straight to {ref}`Project 5 to try all integrated functions <kit11-project5>`. You can skip Projects 1–4 for your first experience. Use Step 4 for Project 5 only if the factory program is missing or needs recovery.

Use {ref}`Step 2 for the standard Project 5 factory wiring <kit11-peripheral-wiring>`. For Projects 1–4, follow the project-specific diagram immediately before its test; each project lists only the external modules to connect for that application.

(kit11-wifi-setup)=

## 3.1 Connect Wi-Fi and activate the factory Project 5 application

The integrated Project 5 assistant is preinstalled. Complete the following account, network and binding actions inside this kit tutorial. Projects 1–4 use the same XiaoZhi account and Wi-Fi steps after you install the selected project. If the factory application does not start after checking Step 2 wiring and power, go to [Step 4](firmware.md), restore Project 5 and return here.

**From power-on to your first conversation**

Follow the arrows below. Click a box to jump to its detailed instructions. Steps **3.1.1–3.1.2** connect the device, **3.1.3–3.1.6** set up your account, **3.1.7–3.1.8** activate and configure XiaoZhi, and **3.1.9** starts your first conversation. Use **3.1.10** if a step needs troubleshooting.

```{raw} html
<nav id="kit11-setup-flow" class="setup-flow" aria-label="Wi-Fi setup, account registration and device activation flow">
  <ol class="setup-flow__steps">
    <li>
      <a href="#kit11-setup-step1">
        <span class="setup-flow__step">3.1.1 · Device power</span>
        <strong>Power on the ESP32</strong>
        <span>Use USB or the Shield power input. Read the Wi-Fi setup screen.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step2">
        <span class="setup-flow__step">3.1.1–3.1.2 · Home Wi-Fi</span>
        <strong>Connect your home Wi-Fi</strong>
        <span>Join the device hotspot, select your router and enter its Wi-Fi password.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step2">
        <span class="setup-flow__step">3.1.2 · Device screen</span>
        <strong>Get the six-digit code</strong>
        <span>After Wi-Fi connects, the ESP32 screen displays its activation code.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step3">
        <span class="setup-flow__step">3.1.3–3.1.6 · Account</span>
        <strong>Register at xiaozhi.me</strong>
        <span>Open Console, verify your phone number and complete your profile to access the conversation service.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step7">
        <span class="setup-flow__step">3.1.7 · Console</span>
        <strong>Click “Add Device”</strong>
        <span>Keep the ESP32 connected to Wi-Fi and open Add Device in your account.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step7">
        <span class="setup-flow__step">3.1.7 · Activation</span>
        <strong>Enter the six-digit code</strong>
        <span>Use the current code on your ESP32 screen and confirm the binding.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step8">
        <span class="setup-flow__step">3.1.7–3.1.8 · Ready to talk</span>
        <strong>Activate and configure</strong>
        <span>After binding succeeds, choose the dialogue language, voice and role. Save the settings.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step9">
        <span class="setup-flow__step">3.1.9 · Wake up</span>
        <strong>Say “Hi ESP” or press BOOT</strong>
        <span>Wait for standby, then use the wake phrase or short-press BOOT to start listening.</span>
      </a>
    </li>
    <li>
      <a href="#kit11-setup-step9">
        <span class="setup-flow__step">3.1.9 · Function test</span>
        <strong>Start a conversation</strong>
        <span>Speak in your selected language and check the reply. Continue with the integrated Project 5 conversation and MCP tests below.</span>
      </a>
    </li>
  </ol>
  <a class="setup-flow__help" href="#kit11-setup-step10">3.1.10 · Need help? Check the setup troubleshooting table.</a>
</nav>
```

(kit11-setup-step1)=

### 3.1.1 Start the device's Wi-Fi setup

Project 5 integrated firmware is preinstalled at the factory so you can quickly try XiaoZhi conversation and MCP hardware control. After completing the hardware connections in Step 2, power the kit through the mainboard's **CH343 USB-C** port or the Shield's **7–12 V external DC input**. Use one power source for this setup and check the DC adapter polarity before connecting it. The screen will show **Wi-Fi Configuration** and the device hotspot name, as shown below.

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

(kit11-setup-step2)=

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

(kit11-setup-step3)=

### 3.1.3 Open XiaoZhi Console

Visit [xiaozhi.me](https://xiaozhi.me/), select English if needed, and click **Console**. This is the public service used by the supplied assistant firmware.

```{figure} ../../_static/reference/xiaozhi/step-01.png
:alt: Console entry on the XiaoZhi homepage
:width: 820px
:align: center

Open Console. Reference screenshot with its original arrow.
```

(kit11-setup-step4)=

### 3.1.4 Select your country and enter your phone number

On the **SMS Code** sign-in tab, open the country-code selector and choose the code for your own number. Enter the phone number in the adjacent field. The default +86 in this picture is an example.

```{figure} ../../_static/reference/xiaozhi/step-02.png
:alt: Country selector and phone number field
:width: 820px
:align: center

Choose your country code, then enter your own phone number.
```

(kit11-setup-step5)=

### 3.1.5 Complete verification and sign in

Enter the image verification code shown in your current browser. Click **Send code**, complete any verification requested by the service yourself, and enter the SMS code received on your phone.

Read the User Agreement and Privacy Policy. If you agree, select the checkbox and click **Login**. A code pictured here cannot be reused. If a code expires, request another after the site's cooldown.

```{figure} ../../_static/reference/xiaozhi/step-03.png
:alt: Image code, Send code, terms and Login controls
:width: 820px
:align: center

The marked controls show the verification and sign-in sequence.
```

(kit11-setup-step6)=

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

(kit11-setup-step7)=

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

(kit11-setup-step8)=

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

The supplied peripherals use device-side MCP tools over the existing XiaoZhi connection. The 11-item lessons do not require a separate external MCP endpoint or access token in this console.

(kit11-setup-step9)=

### 3.1.9 Test the first conversation

Wait for standby, then say **Hi ESP** or short-press BOOT. Start a conversation in the language you selected. For English, say “Hello. Please answer in English.” For Spanish, try “Hola. Por favor, responde en español.” Check speech recognition, speaker playback and the display's conversation state.

The following cases show how to test conversation, camera questions and the available hardware. Check each visible result yourself.

(kit11-setup-step10)=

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

(kit11-project5)=

(project-5-test-the-integrated-factory-firmware)=

## Project 5 — Quick start: test all integrated functions

> **Factory firmware:** the 11-item kit ships with the Project 5 integrated firmware already installed. If the screen and voice assistant start normally, keep this factory application and continue the tests below. You can skip Projects 1–4 and Step 4. Use Step 4 only when the program is missing, needs recovery or you deliberately want to install another project.

**External Project 5 wiring: RGB strip + servo + DHT11.** This is the standard connection set shown in Step 2. The GC0308 camera, LCD, microphone and speaker are fitted base hardware; their connectors stay unchanged. Do not connect the ultrasonic module to the factory GPIO48 RGB configuration.

```{figure} ../../_static/diagrams/kit11-project5-wiring.png
:alt: Project 5 factory wiring: RGB strip DIN48, servo signal14 and DHT11 DATA3. All peripheral power is 3V3 and grounds connect to G.
:width: 1000px
:align: center

Project 5 factory setup — strip DIN48, servo14 and DHT11 DATA3, with the camera/audio/display base wiring in place.
```

Confirm **strip DIN → S48**, **servo signal → S14**, and **DHT11 DATA → S3**. Connect the supplied peripheral power leads to Shield **3V3** and all peripheral grounds to **G**. The display stays on LCD2/BL38; microphone, amplifier and speaker wiring stay as documented in Step 2.

### Test RGB, servo and room temperature/humidity

```{figure} ../../_static/approved/kit11/project5-temperature-servo.png
:alt: Example integrated Project 5 dialogue using room temperature, humidity and the servo.
:width: 760px
:align: center

Project 5 example: read the room sensor and move the unloaded servo.
```

1. Power on and wait for XiaoZhi to reach standby. Allow a few seconds for the first DHT11 sample.
2. Ask “Read the real device's DHT11 temperature and humidity.” Confirm the response describes nearby room conditions and units.
3. Ask “Move the servo to 60 degrees,” then 90 degrees and 120 degrees. Observe the unloaded horn and return it to 90 degrees.
4. Ask “Set all eight strip LEDs to green,” then try a single pixel and switch the strip off.
5. Combine the devices: “Read the physical temperature and humidity sensor, set the strip blue, and move the servo to 90 degrees.” Verify the sensor reading, pixels and horn separately.

Project 5 provides `self.environment.read`, `self.servo.set_angle` / `self.servo.get_angle`, and the `self.strip.*` tools. DHT11 samples are checked against the frame checksum; a disconnected sensor should produce an unavailable/error result instead of a made-up measurement. A commanded servo angle does not measure the shaft. End with the strip off and remove power before rewiring.

### Test a weather conversation

```{figure} ../../_static/approved/kit11/xiaozhi_AI天气对话_英文应用场景_v1.png
:alt: XiaoZhi weather conversation example. Online weather information is separate from the local DHT11 measurement.
:width: 760px
:align: center

Weather conversation example. Artwork values are examples, not a local sensor capture.
```

1. Wake XiaoZhi with **Hi ESP** or short-press BOOT from standby.
2. Ask “Can you check today's weather for [your city]?”
3. Ask it to state clearly when a live weather lookup is unavailable.
4. Separately ask “What are the real temperature and humidity readings from this device's DHT11?”

Compare any claimed current forecast with a current weather source. A plausible forecast is not proof that a live lookup occurred. The DHT11 reports the conditions around the sensor; it does not measure outdoor weather.

### Test camera-based conversation on the factory application

The factory Project 5 also includes camera conversation. Keep the GC0308 cable seated and wait for XiaoZhi to reach standby.

```{figure} ../../_static/approved/kit11/project5-camera-servo.png
:alt: Project 5 camera dialogue example. Ask for a new image and check the answer yourself.
:width: 760px
:align: center

Project 5 camera example. Request a fresh capture and check its description against the scene.
```

1. Put a recognizable object in even light in front of the camera.
2. Say “Hi ESP. Take a new photo with your camera and describe the object in front of you.”
3. Compare the answer with the object's actual color and shape.
4. Replace the object and explicitly ask for a **new photo**. Check that the answer describes the new scene.
5. Ask “Move the servo to 90 degrees” and check the unloaded horn's movement.

If the assistant cannot see, check that your selected XiaoZhi model/service supports images and that the role permits camera tool use. Each camera question captures a still image for the configured vision service. Point the camera only at a scene you intend to send to that service, and check its description yourself.

### Test the RGB LED strip with MCP

Use your voice to control the eight-pixel RGB strip while keeping all Project 5 peripherals connected. Confirm **DIN → S48**, **power → 3V3** and **GND → G** against the Step 2 wiring diagram before powering on.

```{figure} ../../_static/approved/kit11/project5-rgb-strip.png
:alt: Project 5 RGB strip conversation example: ask XiaoZhi to turn all eight LEDs blue using an MCP tool.
:width: 760px
:align: center

Project 5 RGB example — ask for blue and check all eight LEDs. Use the Step 2 diagram for the actual pin connections.
```

1. Wait for standby, then say **Hi ESP** or short-press BOOT.
2. Say “Turn the LED strip blue.” Check that all eight pixels turn blue.
3. Ask for red, then green, and check the strip after each request.
4. Say “Set strip pixel index 0 to red,” then “Set strip pixel index 7 to blue.” These are the first and eighth LEDs.
5. Say “Turn the LED strip off” and confirm the pixels go dark.

The assistant should use `self.strip.set_color`, `self.strip.set_pixel` and `self.strip.off`. A spoken reply should be followed by the visible change on the strip. Project 5 limits each RGB channel to 64/255, and the onboard RGB LED mirrors strip pixel 0. If the strip does not respond, power off and check DIN direction, GPIO48, 3V3 and the ground connection.

**Optional learning projects:** Projects 1–4 below test individual peripherals and camera/servo functions. You can skip them when using the factory Project 5 application. Each project includes its own wiring and firmware selection. We provide the source code in [Step 4](firmware.md) so you can study the implementation and adapt it for your own projects.

(kit11-project1)=

## Project 1 — Test the RGB strip

**External project wiring: RGB strip only.** The display, camera board, microphone and speaker remain fitted to the kit as its base hardware. Connect no servo, DHT11 or ultrasonic module for this project. Project 1 firmware exposes the strip controls and does not start the camera, servo or sensor interfaces.

If another project is installed, use {ref}`Step 4 online <kit11-project-flash-online>` or {ref}`Step 4 offline <kit11-project-flash-offline>`, and select **Project 1**.

```{figure} ../../_static/diagrams/kit11-wire-rgb.png
:alt: Project 1 wiring: connect only the RGB strip DIN to GPIO48, strip power to 3V3 and ground to G.
:width: 960px
:align: center

Project 1 — RGB strip only. Confirm the DIN input before power is connected.
```

With power off, connect **DIN → S48**, **VCC → Shield 3V3**, and **GND → Shield G**. Use the strip input end marked DIN. The strip contains eight pixels numbered 0–7. Connect USB, let XiaoZhi reach standby and use the account, Wi-Fi and binding setup above if it is not already configured.

1. Say “Set all eight strip LEDs to red.” Check all eight pixels.
2. Repeat with green, then blue.
3. Say “Set strip pixel index 3 to blue.” Check that only the fourth LED changes.
4. Try index 0 and index 7, then say “Turn the LED strip off.”

The assistant should call `self.strip.set_color`, `self.strip.set_pixel` and `self.strip.off` for the matching requests. The firmware scales each RGB channel to a maximum of 64/255. GPIO48 also drives the onboard RGB and mirrors strip pixel 0. If the strip flickers, power off and check DIN direction, shared ground and the 3.3 V connection.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_RGB灯带_英文应用场景_v1.png
:alt: Example XiaoZhi dialogue controlling RGB colors and individual pixels through MCP.
:width: 760px
:align: center

Example RGB strip commands. Confirm each color on the physical strip.
```

(kit11-project2)=

## Project 2 — Test the servo

**External project wiring: servo only.** Leave the RGB strip, DHT11 and ultrasonic sensor disconnected. Keep the mainboard camera ribbon, display and audio modules in their normal fitted positions. Project 2 provides the servo tools and regular XiaoZhi voice conversation.

If another project is installed, use {ref}`Step 4 online <kit11-project-flash-online>` or {ref}`Step 4 offline <kit11-project-flash-offline>`, and select **Project 2**.

```{figure} ../../_static/diagrams/kit11-wire-servo.png
:alt: Project 2 wiring: servo signal to GPIO14, power to Shield 3V3 and ground to G.
:width: 960px
:align: center

Project 2 — SG90 servo only. Keep the horn unloaded during the first test.
```

With power off, connect the servo **signal → S14**, **V+ → 3V3**, and **GND → G**. Check the supplied lead labels or pin order before inserting jumpers. The demonstration uses the supplied servo at 3.3 V without a mechanical load. Reconnect CH343 USB-C and configure XiaoZhi if needed.

1. Wait for standby and say “Move the servo to 60 degrees.” Watch the horn.
2. Repeat with 90 degrees, then 120 degrees. Keep fingers clear of the horn.
3. Say “What angle did you command?” and compare the answer with the last request.
4. End at 90 degrees and disconnect power before attaching a mechanism.

The assistant should call `self.servo.set_angle`; the response from `self.servo.get_angle` is the last commanded angle, not measured shaft feedback. The firmware uses 50 Hz PWM and maps 0–180 degrees to 500–2500 μs. Stop if the horn binds or the servo strains.

```{figure} ../../_static/approved/kit11/project2-servo-mcp.png
:alt: Project 2 servo-only MCP conversation: set the SG90 target to 90 degrees and ask for the last commanded angle.
:width: 760px
:align: center

Project 2 servo-only example — command an angle and check the horn movement. Follow the project wiring diagram for the actual signal and power connections.
```

(kit11-project3)=

## Project 3 — Test camera-based conversation

**External project wiring: servo only.** The camera is the GC0308 fitted to the ESP32-S3 CAM board, so no extra camera wire is added. Leave the RGB strip, DHT11 and ultrasonic module disconnected. Project 3 firmware enables the camera conversation and servo MCP tools.

If another project is installed, use {ref}`Step 4 online <kit11-project-flash-online>` or {ref}`Step 4 offline <kit11-project-flash-offline>`, and select **Project 3**.

```{figure} ../../_static/diagrams/kit11-wire-servo.png
:alt: Project 3 wiring: the only external project module is the servo on GPIO14, 3V3 and GND. The camera remains fitted to the S3 CAM board.
:width: 960px
:align: center

Project 3 — connect only the servo externally; keep the camera ribbon seated.
```

With power off, connect servo **signal → S14**, **V+ → 3V3**, and **GND → G**. The camera ribbon and display/audio wiring stay in place. Reconnect CH343 and complete the XiaoZhi setup above if this firmware has no saved account or Wi-Fi settings.

1. Put a recognizable object in even light in front of the camera.
2. Say “Hi ESP. Take a new photo with your camera and describe the object in front of you.”
3. Check the description against the real object's color and shape.
4. Replace the object and explicitly request a new photo.
5. Ask separately: “Move the servo to 90 degrees.” Check the horn's movement.

The camera conversation asks the configured XiaoZhi vision service to analyze a still image from the GC0308. If the assistant says it cannot see, check that the account's selected model/service supports images. A still-image question is not the camera's continuous display mode. Only point the camera at a scene you intend to send to your chosen service, and check the answer yourself.

```{figure} ../../_static/approved/kit11/project5-camera-servo.png
:alt: Example camera-based conversation with a separate servo action. Check the camera answer and observe servo movement independently.
:width: 760px
:align: center

Example camera-based conversation. Confirm the object description, then test servo movement separately.
```

(kit11-project4)=

## Project 4 — Test the ultrasonic sensor

**External project wiring: ultrasonic sensor only.** Leave the RGB strip, servo and DHT11 disconnected. The camera remains physically fitted to the mainboard but Project 4 does not initialize it. Project 4 assigns GPIO48 to TRIG and GPIO46 to ECHO.

If another project is installed, use {ref}`Step 4 online <kit11-project-flash-online>` or {ref}`Step 4 offline <kit11-project-flash-offline>`, and select **Project 4**.

```{figure} ../../_static/diagrams/kit11-wire-ultrasonic.png
:alt: Project 4 wiring only: ultrasonic VCC to Shield 3V3, GND to G, TRIG to GPIO48 and ECHO directly to GPIO46.
:width: 960px
:align: center

Project 4 — ultrasonic sensor only. The supplied module is 3.3–5 V compatible and uses direct ECHO at 3.3 V.
```

Power off before wiring. Connect the supplied **3.3–5 V-compatible** sensor **VCC → 3V3**, **GND → G**, **TRIG → S48**, and **ECHO → S46 directly**. Do not attach the strip to GPIO48 in this project. Reconnect CH343 USB-C and configure the XiaoZhi account and Wi-Fi if needed.

1. Place a broad, flat book or board about 20–30 cm in front of both transducers, facing them squarely.
2. Wait for standby and ask “Use the ultrasonic sensor to measure the distance in centimeters.”
3. Move the target to a second distance, measure it with a ruler and ask again.
4. Compare the direction of the change. A no-echo or out-of-range error means the sensor did not return a valid reading.

The firmware should call `self.ultrasonic.read_distance`. It uses a nominal 343 m/s sound speed and accepts pulses corresponding to 2–400 cm. The worker waits at most 50 ms and rejects stale samples. These limits do not guarantee accuracy over the full range; target shape, angle and room conditions affect the echo. Power off before changing the sensor wires.

```{figure} ../../_static/approved/kit11/project4-ultrasonic-mcp.png
:alt: Example MCP distance measurement dialogue. Compare the reported distance with your ruler measurement.
:width: 760px
:align: center

Example ultrasonic conversation. The numbers in the artwork are illustrative; use your own measured target distance.
```

**Continue:** [Step 4 — online/offline flashing and source downloads](firmware.md).
