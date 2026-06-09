# Level 1 Template Training

Level 1 is explainable movement-template recognition.

It does not require a large video dataset. It uses human-readable movement templates and compares them against live or recorded keypoint sequences.

## Pipeline

```text
dictionary description or human template
-> movement template JSON
-> live keypoints
-> template matcher
-> phrase label
-> Project A text/braille output
```

## Template File

Templates live in:

```text
templates/movement_templates.json
```

Each template can describe:

- sign language
- phrase label
- output text
- hands
- handshape
- start location
- end location
- movement
- repetition
- duration
- confidence threshold
- source and review status

## Sample Keypoint Sequence

Synthetic sample sequences live in:

```text
samples/keypoints/
```

The current sample is deliberately simple and is used to test the matcher mechanics.

## Commands

List templates:

```powershell
py -3.10 -m signbridge_trainer.cli list-movement-templates --sign-language fse
```

Match a keypoint sequence:

```powershell
py -3.10 -m signbridge_trainer.cli match-template samples/keypoints/fse-please-stand.sample.json --sign-language fse
```

## Limits

These starter templates are placeholders. They are useful for building the recognition pipeline, but they are not validated Finnish Sign Language descriptions.

Before any real use:

- A qualified signer/interpreter must review templates.
- Local users should test them.
- Templates should be calibrated with real interpreter examples.
