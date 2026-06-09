# Camera And Braille Pipeline

## Recommended Church Setup

Start with the simplest reliable setup:

```text
USB webcam or phone camera -> church computer -> SignBridge browser app -> screen reader -> braille display
```

The app should not try to talk directly to most braille displays at first. Braille displays are usually driven by a screen reader. SignBridge writes text into a focused text field and an accessible live region; the screen reader sends that text to the connected braille display.

## Camera Options

### Option 1: USB Webcam

Best first pilot.

Use this when the computer can be placed close enough to the interpreter.

Pros:

- Easiest setup.
- Lowest moving parts.
- Browser can access it directly.
- No phone battery or Wi-Fi stream to manage.

Cons:

- Cable length and placement may be awkward.
- Cheap webcams may struggle with low light or wide distance.

Suggested setup:

- 1080p webcam.
- Tripod or fixed mount.
- Good front lighting.
- Interpreter framed from head to waist.
- Plain background.

In SignBridge:

1. Set `Source type` to `Computer or virtual webcam`.
2. Select the USB webcam from `Camera device`.
3. Press `Start camera`.

### Option 2: Phone As Wireless Webcam

Use this when the interpreter is far from the computer or the phone camera is much better than the webcam.

Possible approaches:

- DroidCam-style phone webcam app.
- Iriun-style phone webcam app.
- VDO.Ninja in a phone browser.
- OBS plus virtual camera if more routing is needed.

Pros:

- Flexible placement.
- Good camera quality.
- Can work on the same Wi-Fi.

Cons:

- More setup steps.
- Wi-Fi quality matters.
- Phone battery and screen timeout matter.
- Some free versions have limits or watermarks.

Recommended phone-webcam app flow:

```text
phone webcam app -> desktop client/driver -> virtual camera device -> SignBridge
```

In SignBridge:

1. Start the phone-webcam app and desktop client.
2. Confirm the phone camera appears as a webcam in the computer.
3. Set `Source type` to `Computer or virtual webcam`.
4. Press `Refresh cameras`.
5. Select the phone camera device.
6. Press `Start camera`.

This is the best way to use DroidCam, Iriun, Camo, or similar tools because the browser sees them like normal webcams.

Recommended VDO.Ninja flow:

```text
phone browser -> VDO.Ninja -> OBS browser source -> OBS Virtual Camera -> SignBridge
```

In SignBridge:

1. Add the VDO.Ninja feed to OBS.
2. Start OBS Virtual Camera.
3. Set `Source type` to `Computer or virtual webcam`.
4. Select `OBS Virtual Camera`.
5. Press `Start camera`.

This route is more steps, but it is often more reliable than asking the browser app to process a remote WebRTC page directly.

### Option 3: Dedicated IP Camera

Use later, not for the first pilot.

Pros:

- Permanent installation.
- Can use wired Ethernet.
- Better for large rooms.

Cons:

- More technical setup.
- Browser support may need an adapter.
- Latency and stream format need testing.

SignBridge has an experimental `Browser-compatible stream URL` source mode. It can preview/process only URLs that the browser can load as a video element and that allow frame access. Many IP cameras use RTSP, MJPEG, or protected streams that browsers cannot process directly.

For IP cameras, the practical route is usually:

```text
IP camera -> OBS or camera bridge -> OBS Virtual Camera -> SignBridge
```

## Easiest Same-Wi-Fi Route

For a first phone-camera test:

1. Put phone and computer on the same Wi-Fi.
2. Open VDO.Ninja or a phone-webcam app on the phone.
3. Send the camera feed to the computer.
4. Prefer exposing it as a virtual camera.
5. In SignBridge, choose the virtual camera or browser camera source.

For the current prototype, a direct USB webcam is still simpler because the browser can use it immediately.

## SignBridge Source Modes

### Computer Or Virtual Webcam

Use for:

- USB webcams.
- Built-in laptop cameras.
- DroidCam/Iriun/Camo-style phone webcam apps.
- OBS Virtual Camera.
- HDMI capture cards that appear as webcams.

This mode supports recognition.

### Browser-Compatible Stream URL

Use only for experiments.

This may work for:

- Direct `.mp4` or browser-readable stream URLs.
- Same-origin test streams.
- Stream URLs configured with permissive CORS.

This usually will not work directly for:

- VDO.Ninja watch pages.
- RTSP camera URLs.
- MJPEG camera URLs.
- Password-protected camera dashboards.

If URL mode fails, route the source through OBS Virtual Camera and use `Computer or virtual webcam`.

## Braille Output Path

Recommended first path:

```text
SignBridge text field -> NVDA/JAWS/Narrator/VoiceOver/Orca -> braille display
```

Windows pilot recommendation:

1. Connect braille display by USB or Bluetooth.
2. Use NVDA first if the user already knows it.
3. Set braille display detection to automatic where supported.
4. Open SignBridge.
5. Press `Focus output`.
6. Keep focus in the live text field.

Why this path:

- It avoids writing hardware-specific braille drivers.
- It works with existing user habits.
- It can support many displays through screen reader drivers.

## When Direct Braille Output Might Be Needed

Direct braille output could be explored later if:

- The screen reader does not refresh fast enough.
- The user needs a custom routing mode.
- The deployment device is Linux-based and can use BRLTTY directly.
- The church wants a dedicated appliance rather than a normal computer.

That should be a later integration layer, not the first pilot.

## Practical Pre-Service Checklist

- Camera is stable and not handheld.
- Interpreter is well-lit.
- Interpreter is framed from head to waist.
- Computer is plugged into power.
- Phone camera, if used, is plugged into power.
- Wi-Fi is tested, if using wireless camera.
- Braille display is connected before the service.
- Screen reader is running.
- SignBridge output field is focused.
- Manual correction operator is ready.
- Fallback communication plan is ready.
