# Requirements

## Functional Requirements

- The app shall open a local camera feed.
- The app shall detect hand gestures from the camera feed.
- The app shall map recognized gestures to editable text phrases.
- The app shall write recognized text to a focusable transcript field.
- The app shall expose new text through an `aria-live` region.
- The app shall allow manual text correction or phrase entry.
- The app shall allow the transcript to be copied, cleared, and downloaded.
- The app shall allow an operator to choose a sign-language pack.
- The app shall allow the starter gesture-to-phrase map to be edited.

## Non-Functional Requirements

- Reliability: The app should fail clearly when camera access or model loading is unavailable.
- Performance: Recognition should run locally in the browser at interactive speed on a modern laptop.
- Security: Video should stay local in the browser for the prototype.
- Accessibility: The output field must be keyboard-focusable, screen-reader-readable, and suitable for braille display routing.
- Maintainability: The recognition layer and language packs should be replaceable without rebuilding the braille-output workflow.

## Open Questions

- Which sign language and vocabulary will the interpreter use?
- Which braille display and screen reader will be used in church?
- Is internet available at the church for first-run model loading?
- Should the app later run fully offline?
- Should final captions be saved after a service, and who may access them?
