# Language Pack Schema

Language packs are JSON files in `src/language-packs/`.

Each pack describes one local configuration for recognition output and braille-display text.

## Fields

```json
{
  "id": "finsl-church-starter",
  "name": "FinSL church starter",
  "signLanguage": "Finnish Sign Language",
  "region": "Finland",
  "outputLanguage": "Finnish",
  "communityReview": "not-reviewed",
  "notes": "Human-readable limitations and review notes.",
  "phrases": {
    "Open_Palm": "Aamen."
  }
}
```

## Review Status Values

- `not-reviewed`: Placeholder or developer-created pack.
- `interpreter-reviewed`: Checked by a qualified interpreter.
- `community-reviewed`: Checked by Deaf/deafblind community reviewers.
- `pilot-approved`: Approved for a specific limited pilot setting.

## Current Limitation

The current `phrases` keys are MediaPipe generic gesture names. Later, these keys should become real sign-recognition model labels, such as stable phrase IDs or sign gloss IDs.

Example future label:

```json
{
  "CHURCH_PRAYER_BEGIN": "Let us pray."
}
```
