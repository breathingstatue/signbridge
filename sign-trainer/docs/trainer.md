# Trainer

Sign Trainer now has a Python trainer/library skeleton.

It does not train a neural network yet. It creates the structure needed before training:

- Sign-language registry.
- Braille-code registry.
- Feed integration handles.
- Training-plan validation.
- Project A language-pack export.
- ISO 639-3 sign-language import.

## Commands

Run commands from `sign-trainer/`:

```powershell
py -3.10 -m signbridge_trainer.cli list-sign-languages
py -3.10 -m signbridge_trainer.cli list-braille-codes
py -3.10 -m signbridge_trainer.cli list-language-braille-pairings
py -3.10 -m signbridge_trainer.cli list-feeds
py -3.10 -m signbridge_trainer.cli validate-plan configs/training-example.json
py -3.10 -m signbridge_trainer.cli describe-plan configs/training-example.json
py -3.10 -m signbridge_trainer.cli global-readiness
py -3.10 -m signbridge_trainer.cli train-global --dry-run
```

## Import Sign Languages

To rebuild the ISO 639-3 sign-language seed library:

```powershell
py -3.10 -m signbridge_trainer.cli import-iso-sign-languages
```

The importer fetches the ISO 639-3 table from SIL and keeps records whose reference names include `Sign Language` or `Signed`.

The current generated library contains 159 sign-language records.

Project B uses ISO 639-3 language IDs where possible. For example, Finnish Sign Language is `fse`.

## Export A Project A Pack

```powershell
py -3.10 -m signbridge_trainer.cli export-project-a-pack `
  --sign-language fse `
  --braille-code fi-braille `
  --vocabulary vocabulary/church-core-fi.json `
  --output releases/finsl/church-core-fi.language-pack.json
```

The output can later be copied into Project A's `src/language-packs/`.
