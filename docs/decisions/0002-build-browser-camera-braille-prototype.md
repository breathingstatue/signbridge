# 0002: Build Browser Camera-to-Braille Prototype

## Status

Accepted

## Context

The project needs to support a church setting where a camera watches a sign-language interpreter and recognized text should reach a braille display.

Direct braille display APIs vary by operating system and screen reader. A browser text field with accessible live-region updates is the fastest practical bridge because braille displays commonly receive text from screen readers.

## Decision

Build the first prototype as a local browser app:

- Camera input through the browser.
- Browser-based hand gesture recognition.
- Live editable transcript output.
- Focusable text field and `aria-live` updates for screen readers and braille displays.
- Manual correction field for an operator.

## Consequences

- The app can run locally with a simple static web server.
- It does not yet require API keys or a backend.
- Recognition is limited until a sign-language-specific model is added.
- The recognition layer can be replaced later with a stronger model using the same UI and braille output surface.
