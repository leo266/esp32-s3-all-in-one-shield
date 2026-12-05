# Step 3 — View your camera over its Wi-Fi hotspot

The **opendot AP Camera** application uses the three supplied items: Shield, ESP32-S3 CAM with GC0308, and USB-C cable. Your phone, tablet or Wi-Fi-equipped computer displays the picture in a browser. No LCD, audio modules, router or cloud account is needed.

**Before you begin:** if `ESP32S3 CAM` does not appear after startup, install [AP Camera in Step 4](firmware.md), then return here. This new application is separate from the LCD preview and XiaoZhi programs.

```{figure} ../../_static/approved/kit3/主图.png
:alt: The three supplied items are enough for AP Camera; your phone or computer is the viewer.
:width: 760px
:align: center

The three supplied items are enough for AP Camera; your phone or computer is the viewer.
```

## 3.1 Power the camera

1. Complete [Step 2](connections.md) and leave the camera ribbon seated.
2. Connect **CH343 USB-C** to a computer or suitable USB supply. Begin with USB power alone.
3. After installing firmware, release BOOT and press **RESET** once.
4. Allow about 10 seconds for startup. Begin close to the board and keep the antenna clear of metal.

```{figure} ../../_static/annotated/hardware-connect.svg
:alt: Use CH343 USB-C. Release BOOT before pressing RESET to start the installed application.
:width: 760px
:align: center

Use CH343 USB-C. Release BOOT before pressing RESET to start the installed application.
```

## 3.2 Join the camera Wi-Fi

| Setting | Enter this value |
|---|---|
| Wi-Fi network / SSID | **ESP32S3 CAM** |
| Password | **None — open hotspot** |
| Network | 2.4 GHz local camera hotspot, channel 9 |
| Internet access | Not provided; this is normal |

1. Open Wi-Fi settings on the viewing device and select **ESP32S3 CAM**.
2. Connect directly; **no password is required**.
3. If prompted about **No Internet**, choose **Stay connected** or the equivalent option.
4. Keep this network selected. If a phone automatically switches to mobile data or another Wi-Fi, select ESP32S3 CAM again and choose to remain connected.

```{figure} ../../_static/diagrams/kit3-ap-connect.png
:alt: Join ESP32S3 CAM without a password, then open http://192.168.4.1. Connection guide, not a screenshot of a Wi-Fi settings app.
:width: 1000px
:align: center

Join the camera network first, then open its address. The QR codes provide the same network details and page address where supported.
```

## 3.3 Open the camera page

1. Open Chrome, Edge, Safari or another current browser on the connected device.
2. Type **http://192.168.4.1** in its **address bar** and open it. Include `http://`; the board serves a local HTTP page.
3. The **opendot Wi-Fi Camera** page opens and the picture starts automatically.
4. Check for **Live · camera connected** and an increasing frame count. You should see the object in front of the GC0308.

The complete page is stored on the board. Viewing needs no Internet connection. The page does not request access to your phone's or computer's own camera.

```{figure} ../../_static/annotated/ap-camera-live.svg
:alt: Check the camera picture, live connection indicator and increasing frame count.
:width: 900px
:align: center

Check the camera picture, live connection indicator and increasing frame count.
```

## 3.4 Test a changing picture

1. Put a book or product box in front of the lens in a well-lit area.
2. Move it slowly, then move your hand into and out of view.
3. Confirm the displayed scene changes. Keep the board powered and check the connection for at least one minute.

The current firmware sends **320 × 240 color** frames as a continuous MJPEG stream. GC0308 sends YUV422 pixels to the ESP32-S3 JPEG encoder; JPEG quality is set to 60. The board-side capture-and-encode benchmark averaged **30.6 frames per second** over 1,200 frames. An on-board TCP loopback test delivered **26.2 frames per second**; neither test uses a phone over Wi-Fi. Your browser shows the live stream rate. The actual wireless rate depends on the phone, distance and radio conditions.

For the best live rate, use one viewer at a time, keep the browser page in the foreground, stay near the board, and use bright, even lighting. Small text and fine details may look soft at this resolution. Select **Pause live view** when you do not need a moving picture. This local camera does not record video or act as a USB webcam.

## 3.5 Pause and resume

1. Select **Pause live view**. The status becomes **Paused**, the last picture remains visible and the button changes to **Start live view**.
2. Move the object; the paused picture should remain unchanged.
3. Select **Start live view**. New pictures appear again and the session frame counter restarts.

```{figure} ../../_static/annotated/ap-camera-pause.svg
:alt: Pause freezes the last displayed picture. Start live view resumes fresh images.
:width: 900px
:align: center

Pause freezes the last displayed picture. Start live view resumes fresh images.
```

## 3.6 Save a photo

1. Point the camera at the object to save.
2. Select **Save photo** and allow the download if asked.
3. Open your browser's Downloads list or the device's download folder.
4. Open **opendot-camera-….jpg** and check the image. The button captures a fresh photo, including when live view is paused.

```{figure} ../../_static/annotated/ap-camera-photo.svg
:alt: Save photo downloads a fresh JPEG. It does not record video.
:width: 900px
:align: center

Save photo downloads a fresh JPEG. It does not record video.
```

## 3.7 Reconnect and restart

1. Select **Reconnect** if the picture stops. This restarts the live-view requests.
2. If necessary, select **ESP32S3 CAM** in Wi-Fi settings again and reload **http://192.168.4.1**.
3. Press RESET with BOOT released. The hotspot briefly disappears and starts again; the page retries while the board restarts.
4. If your device did not rejoin automatically, reconnect to the hotspot and reload the page.

```{figure} ../../_static/annotated/ap-camera-reconnect.svg
:alt: Reconnect restarts the camera requests after you have rejoined ESP32S3 CAM.
:width: 900px
:align: center

Reconnect restarts the camera requests after you have rejoined ESP32S3 CAM.
```

## 3.8 Solve common problems

| What you see | What to do |
|---|---|
| No ESP32S3 CAM | Wait, check USB power, release BOOT and press RESET. Install this lesson's BIN if another application is running. |
| Device asks for a password | Confirm the exact hotspot name **ESP32S3 CAM**. This firmware creates an open hotspot. Forget an older saved entry and reconnect if needed. |
| No Internet | Expected. Keep this Wi-Fi to use the local camera. |
| Page does not open | Confirm the viewer is on ESP32S3 CAM and type **http://192.168.4.1** in the address bar. A desktop without Wi-Fi cannot join through the USB programming cable. |
| Camera unavailable | Disconnect power before checking the ribbon, then reconnect USB and press RESET. The recovery page can remain available when the camera is not initialized. |
| Slow or dark picture | Improve lighting, move closer, keep the antenna clear and begin with one active viewer. |
| Photo missing | Check browser Downloads and retry while connected. Save photo creates a JPEG, not a video. |
| Picture stops after the phone sleeps | Keep the page visible; rejoin the camera network and select Reconnect if the operating system changed networks. |

**Continue:** [Step 4 — Install AP Camera and download the source](firmware.md).
