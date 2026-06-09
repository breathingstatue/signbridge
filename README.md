# SignBridge Church Captioner

A local camera-to-text prototype for church accessibility, designed so recognized text can be sent through a screen reader to a refreshable braille display.

## Purpose

The goal is to help a braille-display user follow a service when a camera is pointed at a sign-language interpreter.

This first version is a prototype. It uses browser camera access and a starter hand-gesture recognizer, then writes stable captions into a screen-reader-friendly text field. It is not yet a production sign-language interpreter.

## Run Locally

Start a static web server from this repository:

```powershell
py -3 -m http.server 8000 --directory src
```

Then open:

```text
http://localhost:8000
```

The first camera start downloads the browser recognition model from MediaPipe's hosted model files.

## Windows App

The app can also be built as a Windows executable:

```powershell
.\desktop\build_exe.ps1
```

The executable is created at:

```text
dist\SignBridge.exe
```

More detail is in `docs/windows-exe.md`.

## Structure

```text
.
|-- assets/              Static assets, reference files, and design inputs
|-- config/              Environment-neutral configuration examples
|-- data/                Sample or seed data that is safe to commit
|-- docs/                Planning, architecture, decisions, and notes
|-- scripts/             Helper automation once a toolchain is chosen
|-- src/                 Static web app source
|-- tests/               Test plans, fixtures, and automated tests
|-- CHANGELOG.md         Notable project changes
|-- CONTRIBUTING.md      Collaboration guidelines
|-- README.md            Project overview
`-- info.txt             Project-making notes
```

## Braille Display Use

1. Connect the braille display.
2. Start the user's screen reader.
3. Open the app.
4. Select `Focus output`.
5. Keep focus in the live text field.

More detail is in `docs/braille-display.md`.

## Global Support

Sign language is not universal. The app now supports language packs so each country or community can have its own sign language, output language, phrase map, and review status.

Current starter packs:

- Global prototype gestures
- ASL church starter
- Finnish Sign Language church starter
- BSL church starter

These are placeholders for testing the app flow. They still need qualified interpreter and Deaf/deafblind community review.

The larger work is divided in `docs/global-support-plan.md`.

## Camera And Braille Pipeline

The recommended first church setup is:

```text
USB webcam or phone camera -> church computer -> SignBridge browser app -> screen reader -> braille display
```

Details are in `docs/camera-and-braille-pipeline.md`.

The app now has source modes for:

- Computer or virtual webcam, including USB webcams, phone-webcam apps, OBS Virtual Camera, and capture cards.
- Experimental browser-compatible stream URLs.

For global sign-language data and model training, use the separate Sign Trainer workspace. The recommended split is documented in `docs/project-b-training-repository.md`.

A starter Sign Trainer folder now exists in `sign-trainer/`.

## Mistral Hackathon Research

I searched for the early 2026 Mistral hackathon sign-language-to-text project. I did not find a public repo or Hugging Face Space that directly matched that description.

The closest public Mistral Hack-a-ton artifact I found was `mistral-hackaton-2026/pose3d-ministral-3b`, which uses camera-derived whole-body keypoints as a structured representation. This project borrows that camera-to-keypoints-to-text architecture direction, but starts with a practical browser prototype.

Research notes are in `docs/research.md`.

## Current Recognition Vocabulary

The starter recognizer maps a small set of MediaPipe gestures to editable phrases:

- `Open_Palm`
- `Closed_Fist`
- `Pointing_Up`
- `Thumb_Up`
- `Thumb_Down`
- `Victory`
- `ILoveYou`

Use the in-app recognition settings to choose a language pack and change the phrase map.

## Current Status

Prototype implemented. The next major step is collecting reviewed phrase data and replacing the starter gesture recognizer with trained sign-language models.

## License

Copyright (c) 2026 Ilari Halonen. All rights reserved.

This project is source-available for review, but it is not open source. No permission is granted to use, copy, modify, distribute, or sell this software without written permission.
