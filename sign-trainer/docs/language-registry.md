# Language Registry

The language registry tracks each sign-language community separately.

Sign language is not universal. Do not treat ASL, BSL, Finnish Sign Language, or any other sign language as interchangeable.

The generated ISO seed library is:

```text
library/sign_languages.iso6393.json
```

It is imported from the SIL ISO 639-3 table and currently contains 159 sign-language records.

## Record For Each Language

- Language name.
- Local name if different.
- Region or country.
- Output written language.
- Dialect or community notes.
- Reviewers.
- Review status.
- Contact notes for interpreters or community partners.

## Review Status

- `not-reviewed`: Placeholder entry.
- `interpreter-reviewed`: Checked by a qualified interpreter.
- `community-reviewed`: Checked by Deaf/deafblind community reviewers.
- `pilot-approved`: Approved for a specific limited pilot.

## Rule

Do not move a language pack into real use without interpreter and community review.

Use ISO 639-3 IDs for Project B where possible. Examples:

- `ase`: American Sign Language.
- `bfi`: British Sign Language.
- `fse`: Finnish Sign Language.
- `fss`: Finland-Swedish Sign Language.
