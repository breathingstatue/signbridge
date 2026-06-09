# 0003: Add Language Pack Architecture

## Status

Accepted

## Context

Sign language is not universal. A global version needs separate local configurations for sign language, region, output language, vocabulary, review status, and eventually model labels.

## Decision

Load language packs from JSON files under `src/language-packs/`.

Each pack contains:

- Sign language
- Region
- Output language
- Community review status
- Notes
- Gesture or model-label to text mapping

The app lets an operator choose a pack and customize its phrase map locally.

## Consequences

- The app can grow toward multiple countries without rewriting the UI.
- Placeholder packs can be clearly marked as unreviewed.
- Future model outputs can replace generic gesture names while keeping the same text-output workflow.
