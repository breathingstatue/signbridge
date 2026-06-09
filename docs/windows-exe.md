# Windows Executable

Project A can be packaged as a Windows desktop app.

The desktop app uses:

- Python wrapper.
- Local HTTP server bound to `127.0.0.1`.
- Microsoft Edge WebView2 through `pywebview`.
- The existing SignBridge HTML/CSS/JavaScript app.

This keeps the camera and accessibility work in the existing browser-based app while giving volunteers a normal `.exe` to open.

## Build

From the repository root:

```powershell
.\desktop\build_exe.ps1
```

If PowerShell blocks local scripts, run:

```cmd
desktop\build_exe.cmd
```

The build output is:

```text
dist\SignBridge.exe
```

## Camera Sources

The `.exe` should see the same camera devices as Edge/WebView2:

- USB webcams.
- Built-in laptop cameras.
- DroidCam/Iriun/Camo-style virtual cameras.
- OBS Virtual Camera.
- Capture cards that expose a webcam device.

## Notes

- Windows may ask for camera permission.
- Microsoft Edge WebView2 Runtime must be installed. It is already present on most Windows 10/11 machines.
- If a phone camera app does not appear, start its desktop client first, then reopen SignBridge or press `Refresh cameras`.
- The app still downloads the MediaPipe recognition model on first use unless the model is later bundled for offline use.
