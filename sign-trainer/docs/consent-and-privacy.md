# Consent And Privacy

Project B may handle sensitive video data. Treat it carefully.

## Principles

- Record only with informed consent.
- Explain how recordings may be used.
- Keep worship-service recordings out of training unless explicit consent exists.
- Prefer keypoint datasets over raw video when possible.
- Do not publish identifying video without written permission.
- Allow contributors to withdraw data where practical.

## Consent Metadata

For each recording, track:

- Signer identifier or anonymous code.
- Consent status.
- Allowed uses.
- Sign language.
- Phrase label.
- Recording date.
- Location type.
- Camera angle.
- Lighting notes.
- Whether raw video may be shared.
- Whether extracted keypoints may be shared.

## Storage Rule

Raw video should usually stay out of git. Store metadata manifests and small sample fixtures only when they are safe to publish.
