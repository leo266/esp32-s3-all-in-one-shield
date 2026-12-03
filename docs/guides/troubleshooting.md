# Troubleshooting

| Symptom | Check and next action |
|---|---|
| Board powers on but no COM port | Use the CH343 socket and a data cable; check driver and Device Manager |
| Download will not connect | Close monitors, select the actual COM port, try BOOT + RESET and a lower baud rate |
| LCD backlight off | Use BL38 connector, check 3.3 V and ground |
| White or empty live-preview screen | Check SPI labels and RST21; verify that the live-preview firmware was selected |
| Incorrect preview colors | Short-press BOOT once; verify after restart because byte-swap choice is not saved |
| Camera probe fails | Disconnect power and inspect ribbon orientation/latch; confirm actual GC0308 module and matched pin map |
| Wi-Fi setup page unavailable | Stay on Xiaozhi hotspot; open http://192.168.4.1; temporarily prevent the phone from switching networks |
| Router not found | Enable 2.4 GHz and check signal, credentials and captive-portal restrictions |
| Activation code rejected | Use a fresh code from the online device and the intended account/agent |
| Hi ESP does not wake | Test BOOT conversation; check INMP441 L/R=GND, WS1, SCK2 and SD42 |
| No sound | Check amplifier pins, 3.3 V supply, speaker output pair and console volume |
| Voice works, camera answer does not | Check vision-capable server/model settings and camera tool invocation |
| Sensor values unavailable | Wait for startup/sampling, inspect power and pin map; do not interpret an error as zero |
| HC-SR04 always times out | Check TRIG43, ECHO46, divider, common ground and a flat target in range |
| Strip only lights one LED | Use the 11-item image and external strip tools; the old status driver supports only onboard RGB |
| Strip flickers | Verify DIN direction, 5 V supply, common ground, wiring length and logic-level buffer |
| Servo resets the board | Use a suitable external 5 V supply, common ground and unloaded test motion |
| No UART logs with 11-item firmware | Expected: GPIO43 is ultrasonic TRIG and the application UART console is disabled |
| Native USB disappears after startup | GPIO19/20 are used by the LCD; use CH343 for flashing |

When switching from AIoT to the 7-item image, disconnect HC-SR04 TRIG from GPIO43 before using UART logs. Disconnect the external strip from GPIO48 if you want independent onboard status behavior. Switching firmware does not automatically rewire the board.

For a reproducible support report record the kit, firmware filename/hash, mainboard/camera type, actual connections, supply, exact error and whether it occurs without external peripherals. Avoid sharing Wi-Fi passwords, activation codes, access tokens or account data.
