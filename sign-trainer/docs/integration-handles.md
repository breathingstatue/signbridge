# Integration Handles

Integration handles connect the language libraries to input and output feeds.

They live in:

```text
library/feed_handles.json
```

## Input Handles

Current input handles:

- `camera-webview`: live camera from Project A.
- `recording-folder`: consented raw video files.
- `keypoint-manifest`: extracted keypoint sequences for model training.

## Output Handles

Current output handles:

- `project-a-language-pack`: JSON language pack consumed by Project A.
- `screen-reader-text`: focused text field that screen readers can route to braille displays.
- `release-folder`: versioned model release bundle.

## Why Handles Matter

The trainer should not hardcode one camera, one file format, or one braille device.

Instead:

```text
sign-language library entry + same-language braille pairing + input handle + trainer + output handle
```

This makes it possible to support:

- Live camera data.
- Recorded training clips.
- Keypoint-only training data.
- Project A app exports.
- Screen reader and braille output.
- Future direct BRLTTY or hardware integrations.
