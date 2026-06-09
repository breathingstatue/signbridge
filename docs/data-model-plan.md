# Data And Model Plan

## Phase 1: Phrase-Level Pilot

Start with known worship phrases rather than full open-ended translation.

Example phrase groups:

- Greetings
- Prayer openings and closings
- Common congregational responses
- Bible book names
- Hymn cues
- Emergency or service instructions

## Phase 2: Recording Mode

Add a mode where an operator selects a phrase and records several examples from consenting interpreters.

Capture:

- Video clip
- Extracted hand and pose keypoints
- Phrase label
- Sign language
- Output language
- Signer consent
- Lighting and camera notes

## Phase 3: Training

Train a phrase recognizer per sign language or local community.

Recommended first target:

```text
camera frames -> hand/body keypoints -> phrase classifier -> caption phrase
```

This is easier and safer than attempting unrestricted sign-language translation immediately.

## Phase 4: Evaluation

Evaluate with examples from signers not used during training.

Track:

- Phrase accuracy
- False positives
- Missed phrases
- Confidence calibration
- Braille user comprehension
- Delay from sign to text output

## Phase 5: Natural Caption Layer

Only after phrase/gloss recognition is reliable, add a language layer that turns recognized glosses into natural written language.

This layer may use Mistral or another model, but it must preserve meaning and should never invent sermon or liturgy content.
