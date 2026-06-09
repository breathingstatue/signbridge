# Model Training

The first target is phrase classification from keypoint sequences.

## Recommended First Pipeline

```text
video -> hand/body keypoints -> normalized sequence -> phrase classifier -> label -> caption phrase
```

The global trainer currently scans all registered sign languages and creates training job plans only when enough consented keypoint data exists.

See `global-training.md`.

## Why Phrase Classification First

- It is easier to validate.
- It needs less data than full translation.
- It works well for repeated church vocabulary.
- It can expose confidence and uncertainty.

## Later Pipeline

```text
video -> keypoints -> sign/gloss sequence -> language model cleanup -> caption text
```

Add the language-model cleanup only after recognition is reliable.

## Model Outputs

Every trained model release should include:

- Model file.
- Label map.
- Expected input format.
- Sign language.
- Output language.
- Evaluation report.
- Known limitations.
