# Global Training

Sign Trainer can now scan the full sign-language library and decide which languages are ready for training.

It cannot honestly train the global library until consented datasets exist for those languages.

## Why Not Train Everything Immediately

The library contains sign-language records. It does not contain the video or keypoint data needed to train recognition models.

For each sign language, training needs:

- Consent-based recordings.
- Phrase labels.
- Enough signers.
- Enough clips.
- Extracted keypoint sequences.
- Evaluation data not used in training.
- A matching output language and braille code.

## Default Readiness Thresholds

The first global scanner requires:

- At least 500 clips.
- At least 5 signers.
- At least 20 phrases.
- Consented dataset status.
- A keypoint manifest.
- A matching braille code for the output written language.

These thresholds are conservative starter values and can be adjusted later.

By default, output language and braille code come from `library/language_braille_pairings.json`.

## Commands

From `sign-trainer/`:

```powershell
py -3.10 -m signbridge_trainer.cli global-readiness
```

Write reports:

```powershell
py -3.10 -m signbridge_trainer.cli train-global
```

Dry-run planned jobs:

```powershell
py -3.10 -m signbridge_trainer.cli train-global --dry-run
```

Current expected result:

```text
registeredSignLanguages: 159
readyLanguages: 0
plannedJobs: 0
```

That is correct. We have the registry and orchestration, but not the datasets yet.

## Dataset Manifests

Dataset manifests live in:

```text
data/manifests/datasets.json
```

Each dataset points to keypoint data and declares consent/review status.

## Training Direction

The first real trainer should be:

```text
keypoint sequence -> phrase classifier -> label -> Project A language pack text
```

Full sentence translation should come later.
