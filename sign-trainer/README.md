# Sign Trainer: Global Sign-Language Training

Sign Trainer is the data, language, and model-training side of SignBridge.

Project A is the live church app:

```text
camera -> recognition -> text -> screen reader -> braille display
```

Sign Trainer prepares what Project A needs:

```text
language registry -> consented recordings -> keypoints -> training -> evaluation -> model releases
```

## Trainer Status

Sign Trainer now includes a Python trainer/library skeleton.

It can:

- Import a seed list of sign languages from ISO 639-3. The current generated library contains 159 sign-language records.
- Track braille codes separately from sign languages.
- Pair each selected sign language with a default written output language and braille code.
- Track dictionary sources and whether their metadata/videos can be used.
- Run Level 1 movement-template matching from descriptions and keypoint sequences.
- Validate training plans.
- List integration handles for input and output feeds.
- Export Project A language-pack JSON from a vocabulary file.

It does not train a neural network yet. The next step is keypoint extraction and a phrase classifier.

Global scan commands:

```powershell
py -3.10 -m signbridge_trainer.cli global-readiness
py -3.10 -m signbridge_trainer.cli train-global --dry-run
```

The current expected result is `0` ready languages because no consented datasets have been collected yet.

Whole-library target:

```text
configs/global-all-library-target.json
```

Important language model:

- Sign languages are language communities, such as American Sign Language, British Sign Language, and Finnish Sign Language.
- Braille is not one spoken/sign language. It is a tactile writing system with language-specific codes, grades, and local conventions.
- The trainer links one sign-language model to one output written language and braille code for a given deployment.
- The default routing is same-local-language, such as Finnish Sign Language -> Finnish text -> Finnish Braille.

Run commands from this `sign-trainer/` folder:

```powershell
py -3.10 -m signbridge_trainer.cli list-sign-languages
py -3.10 -m signbridge_trainer.cli list-braille-codes
py -3.10 -m signbridge_trainer.cli list-language-braille-pairings
py -3.10 -m signbridge_trainer.cli list-dictionary-sources
py -3.10 -m signbridge_trainer.cli list-movement-templates --sign-language fse
py -3.10 -m signbridge_trainer.cli match-template samples/keypoints/fse-please-stand.sample.json --sign-language fse
py -3.10 -m signbridge_trainer.cli list-feeds
py -3.10 -m signbridge_trainer.cli describe-plan configs/training-example.json
```

## Why This Is Separate

Global support needs careful handling of sign languages, communities, consent, video data, model training, and evaluation. Those concerns are large enough to deserve their own project.

Project B should produce:

- Reviewed language packs.
- Consent-based phrase datasets.
- Extracted keypoint datasets.
- Trained recognition models.
- Label maps.
- Evaluation reports.
- Versioned model releases for Project A.

## Starter Structure

```text
sign-trainer/
|-- README.md
|-- data/
|   |-- raw/                 Consented raw recordings, usually not committed
|   |-- keypoints/           Extracted pose and hand landmark data
|   `-- manifests/           Consent-safe metadata and dataset indexes
|-- docs/
|   |-- consent-and-privacy.md
|   |-- data-collection.md
|   |-- evaluation.md
|   |-- integration-handles.md
|   |-- global-training.md
|   |-- language-registry.md
|   |-- model-training.md
|   |-- release-process.md
|   |-- same-language-braille-routing.md
|   |-- template-training.md
|   `-- trainer.md
|-- library/
|   |-- braille_codes.json
|   |-- feed_handles.json
|   |-- language_braille_pairings.json
|   `-- sign_languages.iso6393.json
|-- language-registry/
|   `-- languages.json
|-- models/
|   `-- README.md
|-- releases/
|   `-- README.md
|-- scripts/
|   `-- README.md
|-- signbridge_trainer/
|   `-- ...
|-- templates/
|   `-- movement_templates.json
`-- vocabulary/
    |-- church-core-en.json
    `-- church-core-fi.json
```

## First Milestone

Build a phrase-level pilot for one sign language and one church setting.

Recommended first target:

```text
known worship phrase -> consenting interpreter recordings -> keypoints -> phrase classifier -> caption text
```

Do not start with unrestricted sign-language translation. Phrase-level recognition is more realistic and easier to validate.

## Relationship To Project A

Project A consumes files produced by Project B:

- `language-pack.json`
- `model.task`, `model.onnx`, or another deployable model format
- `label-map.json`
- `evaluation.md`

Project A should not contain raw training videos.
