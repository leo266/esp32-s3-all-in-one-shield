# Camera-based conversation

Complete a normal voice conversation and [device activation](xiaozhi.md) first. Both the 7- and 11-item firmware expose **self.camera.take_photo**.

1. Place a clearly recognizable object about an arm's length in front of the camera under even lighting. Keep it still.
2. Say **Hi ESP**, then “Look through your camera and describe the object in front of you.”
3. The server must request the camera tool and supply a usable visual-analysis interface. The firmware captures RGB565 VGA data, encodes a JPEG and uses that interface for the answer.
4. Compare the answer with the object yourself. Repeat with a different object. A plausible answer alone does not establish that a new photo was captured.

If the assistant says it cannot see, open the agent configuration and inspect the currently available model/vision or camera options. Enable a vision-capable configuration if offered, save and reconnect. Do not add a random external MCP URL to fix missing camera support. Server-side tool availability depends on the selected service and model.

The 7-item validated firmware can provide camera/JPEG diagnostic messages over UART. The 11-item build reserves TX0 for HC-SR04 and has no application UART logging. For it, check the cloud's device/tool information if available and verify with actual objects.

This operation captures still images for a cloud request. It neither saves a photo to TF nor restores the separate offline live-preview screen. Avoid pointing the camera at information you do not want the configured cloud service to receive.
