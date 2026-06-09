from __future__ import annotations

from dataclasses import asdict
from math import sqrt
from pathlib import Path
from typing import Any

from .library import load_movement_templates, read_json
from .schemas import MovementTemplate


LOCATION_Y = {
    "head": 0.18,
    "face": 0.25,
    "chest": 0.45,
    "waist": 0.78,
    "forward": 0.45,
    "unknown": 0.5,
}

LOCATION_X = {
    "left": 0.25,
    "center": 0.5,
    "chest": 0.5,
    "waist": 0.5,
    "face": 0.5,
    "head": 0.5,
    "forward": 0.5,
    "right": 0.75,
    "unknown": 0.5,
}


def average_hand_point(frame: dict[str, Any]) -> dict[str, float] | None:
    hands = frame.get("hands", {})
    points = []
    for side in ("left", "right"):
        point = hands.get(side)
        if point:
            points.append(point)
    if not points:
        return None
    return {
        "x": sum(float(point["x"]) for point in points) / len(points),
        "y": sum(float(point["y"]) for point in points) / len(points),
        "z": sum(float(point.get("z", 0.0)) for point in points) / len(points),
    }


def count_visible_hands(sequence: dict[str, Any]) -> int:
    frames = sequence.get("frames", [])
    visible = set()
    for frame in frames:
        for side, point in frame.get("hands", {}).items():
            if point:
                visible.add(side)
    return len(visible)


def infer_movement(sequence: dict[str, Any]) -> str:
    frames = sequence.get("frames", [])
    if len(frames) < 2:
        return "hold"
    start = average_hand_point(frames[0])
    end = average_hand_point(frames[-1])
    if not start or not end:
        return "unknown"

    dx = end["x"] - start["x"]
    dy = end["y"] - start["y"]
    distance = sqrt(dx * dx + dy * dy)
    if distance < 0.08:
        return "hold"
    if abs(dy) > abs(dx):
        return "downward" if dy > 0 else "upward"
    if abs(dx) > 0.08:
        return "outward"
    return "hold"


def infer_location(point: dict[str, float] | None) -> str:
    if not point:
        return "unknown"
    y = point["y"]
    if y < 0.3:
        return "face"
    if y < 0.62:
        return "chest"
    return "waist"


def movement_compatible(expected: str, actual: str) -> bool:
    if expected == actual:
        return True
    if expected == "small-downward" and actual in {"downward", "hold"}:
        return True
    if expected == "outward" and actual in {"outward", "hold"}:
        return True
    return False


def hand_count_score(template: MovementTemplate, sequence: dict[str, Any]) -> float:
    visible = count_visible_hands(sequence)
    if template.hands == "any":
        return 1.0 if visible else 0.0
    if template.hands == "both":
        return 1.0 if visible >= 2 else 0.25 if visible == 1 else 0.0
    if template.hands in {"left", "right", "one"}:
        return 1.0 if visible >= 1 else 0.0
    return 0.5


def duration_score(template: MovementTemplate, sequence: dict[str, Any]) -> float:
    duration = int(sequence.get("durationMs", 0))
    if template.min_duration_ms <= duration <= template.max_duration_ms:
        return 1.0
    if duration == 0:
        return 0.0
    nearest = template.min_duration_ms if duration < template.min_duration_ms else template.max_duration_ms
    ratio = min(duration, nearest) / max(duration, nearest)
    return max(0.0, min(1.0, ratio))


def location_score(template: MovementTemplate, sequence: dict[str, Any]) -> float:
    frames = sequence.get("frames", [])
    if not frames:
        return 0.0
    start = infer_location(average_hand_point(frames[0]))
    end = infer_location(average_hand_point(frames[-1]))
    start_score = 1.0 if template.start_location in {start, "unknown"} else 0.35
    end_score = 1.0 if template.end_location in {end, "unknown", "forward"} else 0.35
    return (start_score + end_score) / 2


def movement_score(template: MovementTemplate, sequence: dict[str, Any]) -> float:
    actual = infer_movement(sequence)
    return 1.0 if movement_compatible(template.movement, actual) else 0.0


def handshape_score(template: MovementTemplate, sequence: dict[str, Any]) -> float:
    if template.handshape == "unknown":
        return 0.7
    shapes = []
    for frame in sequence.get("frames", []):
        for point in frame.get("hands", {}).values():
            if point.get("handshape"):
                shapes.append(point["handshape"])
    if not shapes:
        return 0.5
    matches = sum(1 for shape in shapes if shape == template.handshape)
    return matches / len(shapes)


def score_template(template: MovementTemplate, sequence: dict[str, Any]) -> dict[str, Any]:
    parts = {
        "hands": hand_count_score(template, sequence),
        "duration": duration_score(template, sequence),
        "location": location_score(template, sequence),
        "movement": movement_score(template, sequence),
        "handshape": handshape_score(template, sequence),
    }
    score = (
        parts["hands"] * 0.2
        + parts["duration"] * 0.15
        + parts["location"] * 0.25
        + parts["movement"] * 0.3
        + parts["handshape"] * 0.1
    )
    return {
        "template": asdict(template),
        "score": round(score, 4),
        "passesThreshold": score >= template.confidence_threshold,
        "parts": parts,
        "observed": {
            "hands": count_visible_hands(sequence),
            "movement": infer_movement(sequence),
            "startLocation": infer_location(average_hand_point(sequence.get("frames", [{}])[0])),
            "endLocation": infer_location(average_hand_point(sequence.get("frames", [{}])[-1])),
        },
    }


def match_templates(sequence: dict[str, Any], sign_language_id: str | None = None) -> list[dict[str, Any]]:
    templates = load_movement_templates()
    if sign_language_id:
        templates = [template for template in templates if template.sign_language_id == sign_language_id]
    scored = [score_template(template, sequence) for template in templates]
    return sorted(scored, key=lambda item: item["score"], reverse=True)


def match_sequence_file(path: Path, sign_language_id: str | None = None) -> dict[str, Any]:
    sequence = read_json(path)
    matches = match_templates(sequence, sign_language_id)
    best = matches[0] if matches else None
    return {
        "sequenceId": sequence.get("id", str(path)),
        "signLanguageId": sequence.get("signLanguageId"),
        "bestMatch": best,
        "matches": matches,
    }
