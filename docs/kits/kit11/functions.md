# Step 3 — Use and test the factory voice, vision and MCP firmware

**The 11-item kit ships with its matched firmware already installed. Use the factory application after Step 2; flashing is not the first-use step.** If no application starts after checking the wiring and power, [go to Step 4](firmware.md) to restore it, then return here.

Before the peripheral cases, use {ref}`this kit's illustrated GPIO and wiring instructions <kit11-peripheral-wiring>`. They show the exact header positions and separate power/ground connections for every module.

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

Open the agent's role settings. Give it a recognizable name, set **English** as the dialogue language, choose an available voice and model, and enter the behavior you want.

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

### 3.1.10 Test the first conversation

Wait for standby. Say **Hi ESP**, then “Hello. Please answer in English.” You can also short-press BOOT in standby. Check speech recognition, speaker playback and the display's conversation state.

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

```{figure} ../../_static/approved/kit11/03_Xiaozhi_Application.png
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

```{figure} ../../_static/approved/kit11/xiaozhi_AI多语言对话_英文应用场景_v1.png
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

```{figure} ../../_static/approved/kit11/xiaozhi_AI天气对话_英文应用场景_v1.png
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

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI识别车辆与舵机开门_英文应用场景_v2_去标志.png
:alt: Illustrated vehicle-recognition case. First test only the camera description; request physical movement separately.
:width: 760px
:align: center

Illustrated vehicle-recognition case. First test only the camera description; request physical movement separately.
```

The assistant takes a still image for a cloud request. Its screen does not continuously show the offline live-preview application. It does not save these test photos to TF. Point the camera only at information you intend to send to your chosen service, and verify model answers yourself.

## Choose the peripheral tests for your installed firmware

| Installed firmware | Follow these peripheral cases |
|---|---|
| **RGB** | 3.6 servo, 3.7 DHT11, 3.9 RGB strip, then the RGB example in 3.10 |
| **Ultrasonic** | 3.6 servo, 3.7 DHT11, 3.8 distance, then the ultrasonic example in 3.10 |

Both profiles retain all conversation and camera cases above. Short-press **BOOT** from standby to start listening; press it again to stop. You can also say **Hi ESP**. If you want the other GPIO48 function, power off, change the wiring in Step 2 and install the matching image in Step 4.

## 3.6 Test the SG90 servo


Use either **AIoT11 RGB or ultrasonic firmware**, already connected to Wi-Fi and bound to your agent. Keep the horn unloaded for the first test. One tool command changes the target angle; this servo provides no shaft-position feedback to the ESP32.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_温湿度与舵机_英文应用场景_v1.png
:alt: Illustrated servo and room-sensor use. Begin with small unloaded movements.
:width: 760px
:align: center

Illustrated servo and room-sensor use. Begin with small unloaded movements.
```

### 1. Connect before applying power

Connect signal to **S14**, supplied-servo power to Shield **3V3**, and ground to Shield **G**. Read the lead labels or verified cable pinout and use individual jumpers. This is the supplied unit's unloaded 3.3 V demonstration. Keep the display and audio connections unchanged.

### 2. Try three positions

Power the assembly and wait for standby. Say **Hi ESP**, then “Move the servo to 60 degrees.” Watch the horn, then ask for 90 degrees and 120 degrees. Allow each move to finish before the next command. Keep fingers and loose wires away from the horn.

| Spoken request | Device operation | Check yourself |
|---|---|---|
| Move the servo to 60 degrees | `self.servo.set_angle`, angle 60 | Horn changes direction toward the first position |
| Move the servo to 90 degrees | Same tool, angle 90 | Horn returns toward its center |
| Move the servo to 120 degrees | Same tool, angle 120 | Horn moves to the other side |
| What angle did you command? | `self.servo.get_angle` | Response matches the last command |

The firmware uses 50 Hz PWM and maps 0–180 to 500–2500 µs. Different SG90 clones can reach their mechanical stops before the commanded endpoint. Use the middle range first and stop if the horn is blocked or the servo strains.

### 3. Understand the result

The returned angle is the last **commanded** value. If it says 90 while the servo is disconnected, that value is still not a measured shaft angle. A text reply saying “done” also needs the visible movement check.

If nothing moves, disconnect power and check GPIO14, common ground, the 5 V supply and whether the agent actually called the servo tool. If the board resets when the servo starts, inspect the power arrangement rather than increasing software retries. End the test at 90 degrees and remove power before fitting a mechanism.


## 3.7 Read DHT11 room temperature and humidity


Use the same AIoT11 application. The DHT11 measures conditions near the module, while an online weather answer describes information from a backend service. Ask explicitly for the physical device sensor.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_温湿度与舵机_英文应用场景_v1.png
:alt: Illustrated local sensor query. Values in the artwork are examples, not recorded measurements.
:width: 760px
:align: center

Illustrated local sensor query. Values in the artwork are examples, not recorded measurements.
```

### 1. Wire the carrier with power off

Read the carrier's **VCC / DATA / GND** or **+ / OUT / −** labels. Connect VCC to **3.3 V**, DATA to **GPIO3** and GND to common ground. A three-pin carrier normally has a pull-up; verify it, and add about 4.7–10 kΩ from DATA to 3.3 V if absent. Never pull this ESP32 signal up to 5 V.

### 2. Request a fresh reading

Power on, wait for the assistant to reach standby and allow several seconds for the first sample. Say “Read the real device's DHT11 temperature and humidity.” The agent should call **`self.environment.read`** and report degrees Celsius and relative humidity percent from its result.

Read the reported `age_ms` if the interface exposes the tool result. The firmware samples every three seconds and rejects successful values older than six seconds. It checks the full 40-bit frame and checksum. A failed latest sample returns an error even when an earlier sample succeeded.

### 3. Compare and repeat

Place the module away from the ESP32, regulator and direct breath. Let it settle, compare with a nearby room thermometer/hygrometer if available, and repeat after several seconds. It is a room-condition demonstration; brief warm breath or handling can change the local reading.

### 4. Check a disconnected-sensor error

Turn all power off, disconnect DATA, then power back on. After the startup period, repeat the query. Expect an explicit unavailable/read error rather than a new plausible number. Power off before reconnecting. If the assistant gives a weather forecast instead, change the request to require the device tool and review the agent role.

GPIO3 has a strapping-related role affecting JTAG selection. This allocation belongs to the supplied application and does not establish simultaneous external JTAG compatibility.


## 3.8 Measure distance with HC-SR04


Use the **ultrasonic firmware** and a large, flat target facing the sensor. This is a demonstration of distance measurement, with practical limits from target shape, direction and ambient conditions.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_超声波测距_英文应用场景_v1.png
:alt: Illustrated distance query. Compare your own result with a ruler; artwork numbers are examples.
:width: 760px
:align: center

Illustrated distance query. Compare your own result with a ruler; artwork numbers are examples.
```

### 1. Use ultrasonic firmware and connect the four wires

Power off and disconnect the RGB strip. Connect the supplied 3.3–5 V-compatible module **VCC → Shield 3V3**, **GND → G**, **TRIG → S48**, and **ECHO → S46 directly**. Install **opendot-aiot11-ultrasonic.bin** if the other profile is installed. GPIO0 stays free for BOOT.

```{figure} ../../_static/diagrams/kit11-wire-ultrasonic.png
:alt: Ultrasonic profile: four direct connections, TRIG48 / ECHO46, with 3.3 V power.
:width: 1000px
:align: center

Ultrasonic profile: four direct connections, TRIG48 / ECHO46, with 3.3 V power.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wire-ultrasonic.svg>`.

### 2. Place a target and ask

Power on and wait for standby. Put a flat book or board approximately 20–30 cm in front of the two transducers, facing them squarely. Say “Use the ultrasonic sensor to measure the distance in centimeters.” The agent should call **`self.ultrasonic.read_distance`**.

Move the target farther away, measure its position with a ruler and request another reading. The reported distance should change in the same direction. Do not use an angled cloth or tiny object for the first check; these can return a poor echo.

### 3. Understand limits and errors

The software uses a nominal 343 m/s sound speed and accepts 2–400 cm. These bounds are not a guarantee of accuracy throughout that range. Its worker pauses 250 ms between cycles, bounds its echo wait at 50 ms and rejects samples older than 1.5 seconds. Missing/out-of-range echoes return errors rather than 0 cm.

Move the target away or to an angle and repeat. An explicit missing-echo error is preferable to an invented distance. Power off before changing or disconnecting ECHO wiring.

UART0 remains available on CH343, and BOOT remains the listening button. The RGB tools are deliberately absent from ultrasonic firmware, so the strip must be disconnected.

## 3.9 Control the eight-pixel RGB strip


Use the **RGB firmware**. The strip has **eight addressable WS2812 pixels**, numbered **0–7**. You can change the whole strip, one pixel, or switch it off without reinstalling firmware.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI对话_RGB灯带_英文应用场景_v1.png
:alt: Illustrated strip commands. The firmware controls eight pixels and limits channel brightness.
:width: 760px
:align: center

Illustrated strip commands. The firmware controls eight pixels and limits channel brightness.
```

### 1. Connect power and the data input

Power off and disconnect the ultrasonic module. Connect strip **DIN → S48**, **power → Shield 3V3**, and **GND → G**. Read DIN/DOUT and the strip arrows: data goes into DIN. Install **opendot-aiot11-rgb.bin** if the ultrasonic profile is installed.

```{figure} ../../_static/diagrams/kit11-wire-rgb.png
:alt: RGB profile: DIN48, Shield 3V3 and ground. Use the strip input end.
:width: 1000px
:align: center

RGB profile: DIN48, Shield 3V3 and ground. Use the strip input end.
```

{download}`Open this diagram as a scalable SVG <../../_static/diagrams/kit11-wire-rgb.svg>`.

### 2. Set all pixels

Power on and wait for standby. Say “Set all eight strip LEDs to red.” The agent should call **`self.strip.set_color`** with red=255, green=0, blue=0. Then try green and blue. Check all eight pixels rather than only the first one.

### 3. Change one pixel

Say “Set strip pixel index 3 to blue.” The tool **`self.strip.set_pixel`** should change the **fourth** LED, leaving the other seven at their previous color. Repeat with index 0 and index 7 to check both ends.

### 4. Switch the strip off

Say “Turn the LED strip off.” The tool **`self.strip.off`** should darken all eight LEDs. The strip also starts off after a restart.

### What to expect

RGB tool arguments run from 0–255, but the firmware scales output to a maximum 64/255 per channel to reduce load. That limit does not establish a guaranteed power-supply current. Pixels use GRB on the data wire; tool arguments remain RGB.

GPIO48 also feeds the mainboard's RGB LED, which mirrors strip pixel 0. The old automatic status LED driver is disabled so it cannot compete with your strip commands. The display remains on **BL38**, so strip changes do not need to change the LCD wiring.

If colors flicker or only part of the strip responds, power off and check DIN orientation, shared ground, the supplied 3.3 V setup and supply quality and that exactly eight pixels are connected. End the test with the strip off.


## 3.10 Combine conversation, camera and hardware


Complete the individual tests for your installed profile first. Keep the servo unloaded and confirm the display remains on while the device speaks and operates hardware. GPIO48 supports the strip **or** ultrasonic TRIG in one installed image.

```{figure} ../../_static/approved/kit11/03_Xiaozhi_Application.png
:alt: Conversation, camera and the selected peripheral tools work in the same assistant application.
:width: 760px
:align: center

Conversation, camera and the selected peripheral tools work in the same assistant application.
```

### 1. Combine actions in RGB firmware

With the strip connected and the ultrasonic module disconnected, ask “Read the physical temperature and humidity sensor, set the strip green, and move the servo to 90 degrees.” Watch the pixels and horn, and check that the answer uses the DHT11 reading and units. Repeat while the assistant speaks. End with “Turn the strip off.”

### 2. Combine readings in ultrasonic firmware

Power off, change to the ultrasonic wiring in Step 2 and install the matching image using Step 4. Ask “Read the physical temperature and humidity sensor, measure the distance, and move the servo to 90 degrees.” Compare distance changes with your target and watch the horn. A failed sensor reading must remain an error; another working sensor does not validate it.

The role may request several tools, but cloud connection and tool ordering affect when actions occur. A reply is not proof of physical movement: observe the hardware.

### 3. Try camera recognition followed by a separate movement

Place a toy vehicle or another recognizable object in view. Ask the assistant to take a new photo and describe it. Check the description yourself. Then issue a separate 90-degree servo command and observe movement.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI识别车辆与舵机开门_英文应用场景_v2_去标志.png
:alt: Illustrated recognition-and-servo use case. Test with an unloaded mechanism and verify the camera answer yourself.
:width: 760px
:align: center

Illustrated recognition-and-servo use case. Test with an unloaded mechanism and verify the camera answer yourself.
```

The illustration suggests a learning project, not a validated access-control or automatic gate system. The stock tools expose capture, servo control and readings; you must request and check each action. Do not rely on a model's object classification to secure a door or protect people.

### 4. Keep sensor facts separate from online answers

You can also ask general questions or practice languages. If you ask about weather, require the agent to distinguish an available online lookup from the local DHT11 result.

```{figure} ../../_static/approved/kit11/xiaozhi_AI天气对话_英文应用场景_v1.png
:alt: Weather conversation is a backend feature; DHT11 reports conditions around your module.
:width: 760px
:align: center

Weather conversation is a backend feature; DHT11 reports conditions around your module.
```

```{figure} ../../_static/approved/kit11/xiaozhi_AI多语言对话_英文应用场景_v1.png
:alt: Language practice uses the same microphone and speaker while the hardware tools remain available.
:width: 760px
:align: center

Language practice uses the same microphone and speaker while the hardware tools remain available.
```

### 5. Finish the session

In RGB firmware, switch the strip off. In either profile, return the servo to 90 degrees. Disconnect power before changing wires. After a restart, confirm voice, a new camera capture and each hardware tool again. If a sensor is disconnected, expect its error without losing ordinary conversation.

The [software and physical validation record](../../validation.md) separates compilation and software checks from the COM9 hardware tests and their limits for the two separate firmware profiles.

**Continue:** [Step 4 — Restore firmware and download the source](firmware.md).
