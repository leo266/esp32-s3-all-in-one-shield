# Register, connect Wi-Fi and bind your assistant

Use this guide for the **7- or 11-item audio/display kit** after installing its matching assistant firmware. Prepare an internet-connected 2.4 GHz Wi-Fi network, a phone or computer, and your own XiaoZhi account. The four-item offline preview needs no account.

## 1. Open the public console

Visit [xiaozhi.me](https://xiaozhi.me/). Choose **English** from the language menu if needed, then click **Console**. Use the public backend linked here; no self-hosted server is needed for the supplied customer path.

```{figure} ../_static/annotated/xiaozhi-console.svg
:alt: Actual public homepage: select English, then open Console. Arrows mark the controls.
:width: 760px
:align: center

Actual public homepage: select English, then open Console. Arrows mark the controls.
```

## 2. Select your country and enter your phone number

On the SMS-code sign-in form, open the country-code selector and choose the code for your own number. Enter the number in the phone field. The screenshot shows the empty public form; the displayed default country is not an instruction to use another country's code.

```{figure} ../_static/annotated/xiaozhi-phone.svg
:alt: Actual empty login form: choose the country code, then enter your own phone number.
:width: 760px
:align: center

Actual empty login form: choose the country code, then enter your own phone number.
```

If you already created a username/password account, use the corresponding tab and your own credentials. For a new account, follow the site's SMS verification flow and any first-time profile instructions it presents. Available sign-in methods can change; use the options currently visible on the official page.

## 3. Complete the image code and request an SMS

Enter the image verification code shown in **your current browser**. Click **Send code** and complete any verification requested by the site yourself. When the SMS arrives, type that code into the SMS field. If it expires, request a fresh code after the site's cooldown. The numbers in a screenshot are never reusable verification codes.

```{figure} ../_static/annotated/xiaozhi-sms.svg
:alt: Enter the current image code, request your SMS, then enter the received SMS code.
:width: 760px
:align: center

Enter the current image code, request your SMS, then enter the received SMS code.
```

## 4. Read the terms and sign in

Read the linked terms and privacy notice. If you agree, select the checkbox and click **Login**. Finish any profile or password setup shown by the site. Keep your password and SMS codes private.

```{figure} ../_static/annotated/xiaozhi-login.svg
:alt: Read and decide on the terms yourself, then use Login after completing verification.
:width: 760px
:align: center

Read and decide on the terms yourself, then use Login after completing verification.
```

**Checkpoint:** you should reach your own console, rather than remain on the public login form. If verification fails, check the selected country code, phone number and expiration before retrying.

## 5. Put the device into Wi-Fi setup

Power the assembled assistant and follow its screen/setup message. With no saved network, it creates a hotspot named **Xiaozhi-…**. If a previously saved router is unavailable, restart and short-press **BOOT during startup** to request configuration. A BOOT click in standby starts/stops conversation instead.

```{figure} ../_static/annotated/hardware-connect.svg
:alt: RESET restarts the device. A BOOT click during application startup requests Wi-Fi configuration.
:width: 760px
:align: center

RESET restarts the device. A BOOT click during application startup requests Wi-Fi configuration.
```

Join the **Xiaozhi-…** hotspot from your phone/computer. Stay connected if the operating system warns that this temporary network has no internet. If the setup page does not open automatically, enter **http://192.168.4.1** while still connected to that hotspot.

## 6. Enter your router information

On the device setup page, select or enter your **2.4 GHz** router SSID, enter its password and submit. Use the password for your router, not the XiaoZhi account password. Wait for the device to connect. Then return the phone/computer to its normal internet connection before opening the cloud console again.

**Checkpoint:** the assistant should leave hotspot setup and connect to the service. If it returns to setup, check the SSID/password, signal level and whether the router provides 2.4 GHz service. Do not expect a 5 GHz-only SSID to work.

## 7. Add the device with its six-digit activation code

Keep the assistant online. When activation is required, it displays or announces a **six-digit code**. In your console, create/select an agent (assistant), open its device management and choose **Add Device / Add New Device**. Enter the fresh code from this physical device and confirm. If a product-type choice appears, select the option for open-source hardware.

Wait for binding to finish and confirm the device appears under your agent. It should return to standby. If the code expires, obtain a new one from the device and retry. The activation code is different from the SMS login code, Wi-Fi password and computer COM number.

## 8. Set the agent's name, voice and role

Open the agent/role settings. Give it a recognizable name, choose an available voice and model, and enter a short role description. For this kit, start with:

```text
Answer in English. Keep replies short and clear.
When asked to look, use the camera tool.
When asked to read a sensor or move hardware, call the device tool and use its result.
Never invent a sensor value or claim success when a tool reports an error.
If an online information lookup is unavailable, say so.
```

Save the changes. Reopen the settings to check that they were saved, then reset/reconnect the device if required by the console. Service model and voice choices depend on the account and backend.

## 9. Test the first conversation

Wait for standby. Say **Hi ESP**, then “Hello. Please answer in English.” You can also short-press BOOT in standby. Check all three parts: the microphone recognizes speech, the speaker replies, and the display changes conversation state. Then continue with [camera questions](vision.md), or the [11-item hardware lessons](../kits/kit11/mcp.md).

The homepage and login illustrations above are original captures of the public English interface. Account-only console screens, the local device setup page and actual binding/completion states still require captures from a test session; they are not represented by simulated screenshots. Platform labels may change, so follow the matching current control and verify each checkpoint.

The backend sequence was adapted to this board from the supplied [desktop robot setup reference](https://lafvin-desktop-ai-gimbal-robot.readthedocs.io/en/latest/ConfigureXiaozhi.html), checked against [official Wi-Fi and binding instructions](https://docs.xiaozhi.me/en/getting-started/wifi-and-binding.html) and the local firmware's BOOT handling. Reference products' wiring and firmware are not used for this kit.
