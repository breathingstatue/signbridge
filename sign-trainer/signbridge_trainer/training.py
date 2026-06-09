from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from .feeds import describe_bridge
from .library import load_training_plan, validate_training_plan


def describe_training_plan(path: Path) -> dict[str, object]:
    plan = load_training_plan(path)
    errors = validate_training_plan(plan)
    return {
        "valid": not errors,
        "errors": errors,
        "plan": asdict(plan),
        "feedBridge": describe_bridge(plan.input_feed_id, plan.output_feed_id) if not errors else None,
        "pipeline": [
            "input feed",
            "consent and manifest validation",
            "keypoint extraction",
            "sequence normalization",
            plan.model_family,
            "evaluation",
            "Project A release export",
        ],
    }
