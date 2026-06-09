# Global Support Plan

Global support is not one model. It is a shared accessibility app with local sign-language packs, local community review, and replaceable recognition models.

## Section 1: Product Foundation

Goal: Keep one app shell that can work across countries.

Work:

- Maintain the camera, transcript, screen-reader, and braille-display workflow.
- Keep recognition output separate from text output.
- Add language packs for sign language, region, output language, and phrase mapping.
- Keep manual correction available for worship-service reliability.

Current status: Started. The app now loads language packs from `src/language-packs/`.

## Section 2: Language And Community Tracks

Goal: Make each sign language a reviewed local track.

Work:

- Identify the sign language and output language.
- Find qualified interpreters and Deaf/deafblind reviewers.
- Define worship vocabulary, liturgy, Bible names, common prayers, and emergency phrases.
- Mark each pack as `not-reviewed`, `interpreter-reviewed`, `community-reviewed`, or `pilot-approved`.

Current status: Started with placeholder packs for global testing, ASL, Finnish Sign Language, and BSL.

## Section 3: Data Collection

Goal: Gather consent-based examples for training and testing.

Work:

- Build a recording mode for known phrases.
- Store consent, signer metadata, language, lighting, camera angle, and phrase labels.
- Export video, keypoints, and labels.
- Keep private worship-service video out of training unless explicit consent exists.

Current status: Not started.

## Section 4: Recognition Models

Goal: Replace generic gestures with real sign-language recognition.

Work:

- Start with hand and body keypoints.
- Train phrase-level models before attempting full sentence translation.
- Track confidence and uncertainty.
- Keep one model per sign language or dialect group.

Current status: Not started. The current prototype uses MediaPipe's generic gesture recognizer only.

## Section 5: Caption Language Layer

Goal: Turn model output into useful text for braille users.

Work:

- Output raw recognized phrase for high-confidence known phrases.
- Later, convert sign glosses into natural written language.
- Keep the braille output concise and avoid flooding the display.
- Add optional Mistral/local LLM cleanup only after recognition is stable.

Current status: Basic phrase mapping exists.

## Section 6: Accessibility Validation

Goal: Prove the workflow works with real assistive technology.

Work:

- Test NVDA, JAWS, Narrator, VoiceOver, and Orca where possible.
- Test common braille displays through each screen reader.
- Check whether live regions or focused textarea updates work best per setup.
- Add user-specific output pacing settings.

Current status: App exposes both a focused textarea and an `aria-live` status region.

## Section 7: Church Deployment

Goal: Make it usable by volunteers before and during a service.

Work:

- Add a pre-service checklist.
- Add a camera framing test.
- Add offline model packaging.
- Add quick phrase buttons for common service text.
- Add a fallback mode for manual captioning.

Current status: Manual correction exists. Checklist and offline packaging are not started.

## Section 8: Governance And Safety

Goal: Avoid overclaiming and protect people being recorded.

Work:

- Label unreviewed packs clearly.
- Require consent for training data.
- Keep video local by default.
- Document accuracy limitations.
- Do not present the system as a replacement for interpreters.

Current status: Limitations are documented in README and research notes.
