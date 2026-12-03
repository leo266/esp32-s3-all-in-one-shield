# Demo 5: combine conversation, vision and hardware

Complete the four individual peripheral lessons first. Keep the same AIoT11 image installed. Start with the servo unloaded and the strip off, then check the device remains stable while it speaks and operates hardware.

```{figure} ../../_static/approved/kit11/03_Xiaozhi_Application.png
:alt: The assistant provides the conversation path; device tools provide the physical readings and actions.
:width: 760px
:align: center

The assistant provides the conversation path; device tools provide the physical readings and actions.
```

## 1. Read two real sensors

Ask “Read the physical temperature and humidity sensor, then measure the distance.” Expect both device tools, explicit units and fresh results. A partial failure should remain visible: a working DHT11 does not make a timed-out ultrasonic reading valid.

## 2. Combine an action with a reading

Ask “Set the strip green, move the servo to 90 degrees, and tell me the measured distance.” Watch the pixels and horn, then compare the distance with the target. Check that the device keeps listening and the display remains on. Repeat several times while the assistant speaks.

The role can request several tools, but this demonstration does not create a deterministic real-time controller. Cloud model choices, connection and tool ordering affect when actions occur.

## 3. Try camera recognition followed by a separate movement

Place a toy vehicle or another recognizable object in view. Ask the assistant to take a new photo and describe it. Check the description yourself. Then issue a separate 90-degree servo command and observe movement.

```{figure} ../../_static/approved/kit11/xiaozhi_MCP_AI识别车辆与舵机开门_英文应用场景_v2_去标志.png
:alt: Illustrated recognition-and-servo use case. Test with an unloaded mechanism and verify the camera answer yourself.
:width: 760px
:align: center

Illustrated recognition-and-servo use case. Test with an unloaded mechanism and verify the camera answer yourself.
```

The illustration suggests a learning project, not a validated access-control or automatic gate system. The stock tools expose capture, servo control and readings; you must request and check each action. Do not rely on a model's object classification to secure a door or protect people.

## 4. Keep sensor facts separate from online answers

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

## 5. Finish the session

Ask the strip to switch off and the servo to return to 90 degrees. Disconnect power before changing wires. After a restart, confirm voice, a new camera capture and each hardware tool again. If a sensor is disconnected, expect its error without losing ordinary conversation.

The [validation record](../../validation.md) separates compilation and software checks from the physical acceptance still required for this new four-peripheral combination.
