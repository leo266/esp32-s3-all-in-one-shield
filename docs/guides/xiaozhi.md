# Wi-Fi, XiaoZhi registration and activation

You need the 7- or 11-item audio/display assembly, its matched firmware, an internet-connected 2.4 GHz Wi-Fi network and your own XiaoZhi account. The 4-item offline preview does not need these steps.

## 1. Configure Wi-Fi

1. Power the device and follow the setup message on the screen. With no saved network, the firmware starts an access point named `Xiaozhi-...`.
2. On a phone or computer, join that access point. If the phone warns that it has no internet, remain connected to it during setup.
3. If a setup page does not open, enter **http://192.168.4.1** in the browser. This local address works only while connected to the device hotspot.
4. Select your **2.4 GHz** router network, enter its password and submit the connection form. A 5 GHz-only network is unsuitable.
5. Wait for the device to join the router. Return the phone/computer to its normal internet connection before opening the cloud console.

If the device already has saved Wi-Fi, it attempts to reconnect. In this board's code a BOOT click **during the starting state** enters setup; an ordinary click in standby toggles conversation. If needed, restart and click BOOT during startup. This tutorial does not assume that every long press erases Wi-Fi.

## 2. Register or sign in

1. Open [XiaoZhi](https://xiaozhi.me) on the phone/computer with internet access.
2. Use the site's language selector to choose English if needed, then open **Console**.
3. If you already have an account, sign in. Otherwise select the registration/sign-up option provided by the site. Complete the currently offered email/phone/identity verification in your own account and accept the service terms yourself.
4. Return to the console after verification. If registration does not appear as a separate button, follow the sign-in provider's first-time-account flow shown on the site.

Authentication providers and registration forms can change. The live public site is a JavaScript application; this project does not claim that a particular sign-up provider or password form is permanently available. Do not share account passwords, verification messages or activation codes with others.

## 3. Create an agent and bind the device

1. In the console, create an agent/assistant and give it a recognizable name, such as **My ESP32 Camera**.
2. Keep the physical device online. It displays or announces a **six-digit activation code** when the service asks for activation. Use the code from this device now, not a number printed in a tutorial.
3. Open the agent's device management and choose **Add Device / Add New Device**. Enter the six-digit code and confirm.
4. Wait for the device to complete activation and appear under that agent. Its screen should return to standby.
5. If the code has expired, obtain a fresh code from the device and retry. A code is an activation challenge; it is not the serial COM number or MAC address.

## 4. Configure voice and behavior

Open the agent/role settings. Choose an available language model and voice, enter a role description, then save. A useful starting instruction is:

```text
Answer in English. Keep replies short and clear. When asked to read a sensor or move hardware, call the device tool and use its returned result. Never invent a reading or claim that an action succeeded when the tool reports an error.
```

Restart or reconnect the device if the console requests it. Say **Hi ESP** and check a simple greeting before trying vision or hardware tools. A local wake word is not a cloud-service availability guarantee.

The order of Wi-Fi setup, agent creation, code entry and role configuration was cross-checked against the user-supplied [KS5028 guide](https://docs.keyestudio.com/projects/KS5028/en/latest/s3cam.html#how-to-configure-device-wi-fi). Instructions here are rewritten for this Shield's code and pinout. Console labels may change; use their current equivalents.
