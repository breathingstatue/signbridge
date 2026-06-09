# Dictionary Source Policy

Project B separates dictionary metadata from dictionary videos.

## Rule

Do not scrape or train on videos unless the source license or written permission clearly allows it.

Metadata, lexical fields, phonological descriptions, or movement notation may be usable when the license permits it.

## Source Registry

Dictionary sources are tracked in:

```text
library/dictionary_sources.json
```

Each source records:

- language IDs
- metadata license
- video license
- whether metadata can seed movement templates
- whether videos can train models
- whether commercial use is allowed
- review status

## Current Findings

- ASL-LEX metadata is usable for non-commercial template work under CC BY-NC 4.0, but its reference videos are restricted.
- SignWriting resources may be useful for movement notation, but coverage and attribution need review.
- Finnish Signbank is relevant for FinSL and FinSSL, but access/license must be verified before ingestion.
- SpreadTheSign is large and multilingual, but should be treated as proprietary unless a partnership gives permission.
- ASLLVD has useful annotations, but videos have restrictive terms and no redistribution.

## Accuracy Claims

Do not claim a global accuracy number until tested.

The public/community workflow should say:

```text
This is a template-based beta. Please test, correct, and contribute local sign templates.
```

Do not say:

```text
Works 98% globally.
```

until measured across languages, signers, cameras, and braille users.
