# Release Process

Project B releases model artifacts for Project A.

## Release Folder

Use a folder like:

```text
releases/finsl/church-v0.1/
```

## Required Files

Each release should include:

- Model artifact.
- `label-map.json`.
- `language-pack.json`.
- `evaluation.md`.
- `limitations.md`.
- `README.md`.

## Release Rules

- Use semantic or simple version numbers.
- Never overwrite a released model silently.
- Mark unreviewed models clearly.
- Keep raw training video out of release folders unless explicitly approved.
