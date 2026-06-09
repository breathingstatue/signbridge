# Braille Display Use

## Recommended Setup

Most refreshable braille displays receive text through a screen reader rather than directly from an application.

For church use, the simplest setup is:

1. Connect the braille display to the computer.
2. Start the user's screen reader, such as NVDA, JAWS, Narrator, VoiceOver, or Orca.
3. Open the SignBridge web app.
4. Press `Focus output`.
5. Keep keyboard focus in the live text field.

The app writes recognized captions into that focused field and also updates an `aria-live` status region. A screen reader can then route the changing text to the braille display.

## Practical Notes

- Test with the exact braille display and screen reader before a service.
- Keep the interpreter well-lit and framed from head to waist.
- Use a plain background behind the interpreter.
- Have a sighted operator available for manual correction during the prototype stage.
- Keep a fallback human communication plan ready.

## Limitations

The current prototype has a small starter gesture vocabulary. It should not be trusted as the only accessibility channel for a worship service yet.

To become service-ready, it needs a trained model for the sign language and vocabulary used by the interpreter, plus real testing with deafblind or braille-display users.
