# Architecture

## Overview

SignBridge is currently a static browser app with external language packs.

```text
Camera -> MediaPipe gesture recognition -> language pack phrase map -> live transcript -> screen reader -> braille display
```

The first prototype recognizes a small set of generic gestures. Language packs turn recognition labels into output text. The UI and braille-output path are designed so the recognition engine can later be replaced with a sign-language-specific model.

## Boundaries

- In scope: Local browser camera, gesture recognition, editable transcript, screen-reader-friendly output, manual correction.
- Out of scope: Production-grade sign-language translation, cloud video processing, direct hardware-specific braille drivers.

## Data

- Input: Live camera frames from the interpreter camera.
- Intermediate: Hand landmarks and gesture category names.
- Configuration: Language pack JSON files with sign language, region, output language, review status, and phrase map.
- Output: Editable text transcript.

The prototype does not intentionally save or transmit video. Transcript downloads are initiated by the operator.

## Integrations

- Browser camera APIs.
- MediaPipe Tasks Vision and Gesture Recognizer model files loaded from hosted URLs.
- Local language pack JSON files.
- Screen reader and braille display software outside the app.

## Risks

- Recognition accuracy: Generic gesture recognition is not equivalent to sign-language interpretation.
- Accessibility reliability: Braille behavior depends on the user's screen reader and display.
- Consent: Filming an interpreter in a worship service should be handled with clear consent and local privacy expectations.
- Lighting and camera placement: Poor framing can make recognition unusable.
