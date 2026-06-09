# Project B: Global Training And Language Data

## Recommendation

Yes, create a separate Project B for global sign-language data and model training.

Keep Project A focused on the church captioning app:

```text
camera -> recognition -> text -> screen reader -> braille display
```

Make Project B responsible for:

```text
language packs -> consented training data -> model training -> evaluation -> deployable model artifacts
```

## Why Separate It

Project B will have different concerns from the app:

- Consent and privacy.
- Video and keypoint datasets.
- Language/community metadata.
- Training scripts.
- Evaluation reports.
- Model files.
- Versioned releases per sign language.

Keeping this separate makes Project A lighter and safer for church deployment.

## Project B Sections

### 1. Language Registry

Track each sign language separately:

- Language name.
- Region.
- Output written language.
- Dialect/community notes.
- Reviewers.
- Status.

### 2. Vocabulary Packs

Start with phrase-level church vocabulary:

- Prayer phrases.
- Congregational responses.
- Bible book names.
- Liturgy.
- Hymn cues.
- Emergency phrases.

### 3. Consent-Based Recording

Store only recordings with clear consent.

For each clip:

- Signer consent.
- Sign language.
- Phrase label.
- Camera angle.
- Lighting notes.
- Date.
- Allowed use.

### 4. Keypoint Extraction

Extract reusable structured data from video:

- Hand landmarks.
- Pose landmarks.
- Face landmarks if needed and consented.
- Timing information.

This lets models train on keypoints without always needing raw video.

### 5. Training

Train per language or per region.

Start with:

```text
keypoint sequence -> phrase classifier
```

Do not start with unrestricted sentence translation. Phrase-level recognition is more realistic for a first church pilot.

### 6. Evaluation

Measure:

- Accuracy.
- False positives.
- Missed phrases.
- Delay.
- Confidence calibration.
- Performance across signers.
- Braille user comprehension.

### 7. Model Releases

Publish model artifacts with version numbers:

```text
models/finsl/church-v0.1/
models/asl/church-v0.1/
models/bsl/church-v0.1/
```

Each release should include:

- Model file.
- Label map.
- Language pack.
- Evaluation report.
- Known limitations.

## Connection Between Project A And Project B

Project B produces:

- Language pack JSON.
- Recognition model files.
- Label maps.
- Evaluation reports.

Project A consumes:

- Language pack JSON.
- Model files.
- Labels from the model.

This keeps the app simple while allowing global training work to grow.
