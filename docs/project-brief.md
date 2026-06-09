# Project Brief

## Problem

Church attendees who use a braille display may not be able to follow visual sign-language interpretation unless the signed content is also available as live text.

## Audience

Primary audience:

- Braille-display users attending a church service.
- Accessibility volunteers operating a camera and computer.
- Sign-language interpreters who are comfortable being filmed for live local captioning.

## Goals

- Capture a camera feed of the interpreter.
- Convert recognized gestures or signs into editable live text.
- Make the output friendly to screen readers and refreshable braille displays.
- Keep the system local and simple enough for a church volunteer to operate.

## Non-Goals

- Replace a human interpreter.
- Claim production-ready sign-language translation before model training and user testing.
- Store video by default.
- Send worship-service video to a cloud service without explicit consent.

## Success Criteria

- The camera can be started from a local computer.
- Recognized phrases appear in a focused text field.
- A screen reader can expose that text to a braille display.
- An operator can manually correct or add text during a service.
- The recognition layer can be replaced by a stronger model later.
