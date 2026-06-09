from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .schemas import (
    BrailleCode,
    DatasetManifest,
    FeedHandle,
    LanguageBraillePairing,
    MovementTemplate,
    SignLanguage,
    TrainingPlan,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LIBRARY_DIR = PROJECT_ROOT / "library"
LANGUAGE_REGISTRY_DIR = PROJECT_ROOT / "language-registry"
MANIFEST_DIR = PROJECT_ROOT / "data" / "manifests"
TEMPLATE_DIR = PROJECT_ROOT / "templates"


def read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def load_manual_sign_languages() -> list[SignLanguage]:
    path = LANGUAGE_REGISTRY_DIR / "languages.json"
    data = read_json(path)
    return [SignLanguage.from_dict(item) for item in data.get("languages", [])]


def load_iso_sign_languages(path: Path | None = None) -> list[SignLanguage]:
    iso_path = path or LIBRARY_DIR / "sign_languages.iso6393.json"
    if not iso_path.exists():
        return []
    data = read_json(iso_path)
    return [SignLanguage.from_dict(item) for item in data.get("languages", [])]


def load_sign_languages() -> list[SignLanguage]:
    by_id: dict[str, SignLanguage] = {}
    for language in load_iso_sign_languages():
        by_id[language.id] = language
    for language in load_manual_sign_languages():
        by_id[language.id] = language
    return sorted(by_id.values(), key=lambda item: (item.name.lower(), item.id))


def load_braille_codes(path: Path | None = None) -> list[BrailleCode]:
    braille_path = path or LIBRARY_DIR / "braille_codes.json"
    data = read_json(braille_path)
    return [BrailleCode.from_dict(item) for item in data.get("brailleCodes", [])]


def load_language_braille_pairings(path: Path | None = None) -> list[LanguageBraillePairing]:
    pairing_path = path or LIBRARY_DIR / "language_braille_pairings.json"
    data = read_json(pairing_path)
    return [LanguageBraillePairing.from_dict(item) for item in data.get("pairings", [])]


def load_feed_handles(path: Path | None = None) -> list[FeedHandle]:
    feed_path = path or LIBRARY_DIR / "feed_handles.json"
    data = read_json(feed_path)
    return [FeedHandle.from_dict(item) for item in data.get("feeds", [])]


def load_dictionary_sources(path: Path | None = None) -> list[dict[str, Any]]:
    source_path = path or LIBRARY_DIR / "dictionary_sources.json"
    data = read_json(source_path)
    return list(data.get("sources", []))


def load_training_plan(path: Path) -> TrainingPlan:
    return TrainingPlan.from_dict(read_json(path))


def load_dataset_manifests(path: Path | None = None) -> list[DatasetManifest]:
    manifest_path = path or MANIFEST_DIR / "datasets.json"
    if not manifest_path.exists():
        return []
    data = read_json(manifest_path)
    return [DatasetManifest.from_dict(item) for item in data.get("datasets", [])]


def load_movement_templates(path: Path | None = None) -> list[MovementTemplate]:
    template_path = path or TEMPLATE_DIR / "movement_templates.json"
    data = read_json(template_path)
    return [MovementTemplate.from_dict(item) for item in data.get("templates", [])]


def index_by_id(items: list[Any]) -> dict[str, Any]:
    return {item.id: item for item in items}


def validate_training_plan(plan: TrainingPlan) -> list[str]:
    errors: list[str] = []
    sign_languages = index_by_id(load_sign_languages())
    braille_codes = index_by_id(load_braille_codes())
    pairings = {item.sign_language_id: item for item in load_language_braille_pairings()}
    feed_handles = index_by_id(load_feed_handles())

    if plan.sign_language_id not in sign_languages:
        errors.append(f"Unknown signLanguageId: {plan.sign_language_id}")
    if plan.braille_code_id not in braille_codes:
        errors.append(f"Unknown brailleCodeId: {plan.braille_code_id}")
    if plan.sign_language_id in pairings and plan.braille_code_id in braille_codes:
        pairing = pairings[plan.sign_language_id]
        braille_code = braille_codes[plan.braille_code_id]
        if plan.braille_code_id != pairing.braille_code_id:
            errors.append(
                f"brailleCodeId {plan.braille_code_id} does not match default pairing {pairing.braille_code_id}"
            )
        if braille_code.language.lower() != pairing.output_language.lower():
            errors.append(
                f"Braille code language {braille_code.language} does not match output language {pairing.output_language}"
            )
    if plan.input_feed_id not in feed_handles:
        errors.append(f"Unknown inputFeedId: {plan.input_feed_id}")
    elif feed_handles[plan.input_feed_id].direction != "input":
        errors.append(f"Feed is not an input feed: {plan.input_feed_id}")
    if plan.output_feed_id not in feed_handles:
        errors.append(f"Unknown outputFeedId: {plan.output_feed_id}")
    elif feed_handles[plan.output_feed_id].direction != "output":
        errors.append(f"Feed is not an output feed: {plan.output_feed_id}")

    return errors
