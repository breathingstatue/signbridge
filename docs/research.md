# Research Notes

## Mistral Hackathon Search

Search date: 2026-05-29.

I looked for the early 2026 Mistral hackathon project described as sign-language identification to text. I did not find a public repository or Hugging Face Space under the Mistral Hack-a-ton organization that directly matched that description.

The closest public artifact found was:

- `mistral-hackaton-2026/pose3d-ministral-3b`
- URL: https://huggingface.co/mistral-hackaton-2026/pose3d-ministral-3b
- Created: 2026-02-28
- License: Apache 2.0

That project is not a sign-language-to-text system. It is a 2D-to-3D whole-body pose lifting model. The useful idea for this project is the same first stage: detect a person from camera input, extract body and hand keypoints, then feed those structured motion features into a downstream text-producing layer.

## Current Prototype Choice

The first implementation uses MediaPipe Gesture Recognizer in the browser. This gives a working local camera prototype with a small starter vocabulary and a replaceable recognition layer.

This is not a production sign-language interpreter. It recognizes a limited set of generic hand gestures until a proper sign-language model or church-specific trained vocabulary is added.

## Direction

The intended path is:

1. Camera captures the interpreter.
2. A pose or hand-landmark model extracts keypoints.
3. A recognition model identifies signs, glosses, or phrases.
4. A language layer optionally turns glosses into readable captions.
5. Captions are sent to screen-reader-friendly text for braille display output.
