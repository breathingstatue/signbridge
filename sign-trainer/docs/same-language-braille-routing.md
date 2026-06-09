# Same-Language Braille Routing

The product rule is:

```text
selected sign language -> local written language -> matching braille code
```

Examples:

- American Sign Language -> English text -> Unified English Braille.
- British Sign Language -> English text -> Unified English Braille.
- Finnish Sign Language -> Finnish text -> Finnish Braille.
- Finland-Swedish Sign Language -> Swedish text -> Swedish Braille.

## Important Distinction

Braille is not a separate sign language. Braille is a tactile writing system with language-specific codes and local conventions.

So when the user selects a sign language, Project B should also choose:

- output written language
- braille code
- screen-reader route

## Pairing Library

Default pairings live in:

```text
library/language_braille_pairings.json
```

The trainer validates plans against this pairing file. If a plan says Finnish Sign Language but chooses English braille, validation should fail unless a future explicit translation mode allows it.

## Current Mode

The current mode is:

```text
same-local-language
```

Future modes could include:

- `translate-to-other-written-language`
- `multilingual-output`
- `raw-gloss-output`

Those should be deliberate options, not accidental defaults.
