from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from .library import (
    PROJECT_ROOT,
    index_by_id,
    load_braille_codes,
    load_dataset_manifests,
    load_language_braille_pairings,
    load_sign_languages,
    write_json,
)


DEFAULT_THRESHOLDS = {
    "minClipCount": 500,
    "minSignerCount": 5,
    "minPhraseCount": 20,
}


def choose_braille_code(output_language: str) -> str | None:
    target = output_language.strip().lower()
    for code in load_braille_codes():
        if code.language.lower() == target:
            return code.id
    return None


def paired_output_for_language(sign_language_id: str) -> tuple[str, str] | tuple[None, None]:
    pairings = {item.sign_language_id: item for item in load_language_braille_pairings()}
    pairing = pairings.get(sign_language_id)
    if pairing:
        return pairing.output_language, pairing.braille_code_id
    return None, None


def dataset_ready(dataset, thresholds: dict[str, int]) -> tuple[bool, list[str]]:
    blockers: list[str] = []
    if dataset.consent_status != "consented":
        blockers.append("dataset consentStatus must be consented")
    if dataset.clip_count < thresholds["minClipCount"]:
        blockers.append(f"clipCount {dataset.clip_count} < {thresholds['minClipCount']}")
    if dataset.signer_count < thresholds["minSignerCount"]:
        blockers.append(f"signerCount {dataset.signer_count} < {thresholds['minSignerCount']}")
    if dataset.phrase_count < thresholds["minPhraseCount"]:
        blockers.append(f"phraseCount {dataset.phrase_count} < {thresholds['minPhraseCount']}")
    if not dataset.keypoint_manifest:
        blockers.append("keypointManifest is missing")
    return not blockers, blockers


def build_global_readiness(thresholds: dict[str, int] | None = None) -> dict[str, object]:
    active_thresholds = thresholds or DEFAULT_THRESHOLDS
    languages = load_sign_languages()
    datasets = load_dataset_manifests()

    datasets_by_language: dict[str, list[object]] = {}
    for dataset in datasets:
        datasets_by_language.setdefault(dataset.sign_language_id, []).append(dataset)

    records: list[dict[str, object]] = []
    ready_count = 0

    for language in languages:
        language_datasets = datasets_by_language.get(language.id, [])
        paired_output_language, paired_braille_code_id = paired_output_for_language(language.id)
        output_language = paired_output_language or (language.output_languages[0] if language.output_languages else "")
        braille_code_id = paired_braille_code_id or (choose_braille_code(output_language) if output_language else None)
        blockers: list[str] = []

        if not language_datasets:
            blockers.append("no dataset manifest")
        if not braille_code_id:
            blockers.append("no matching braille code for output language")

        ready_datasets: list[dict[str, object]] = []
        blocked_datasets: list[dict[str, object]] = []
        for dataset in language_datasets:
            is_ready, dataset_blockers = dataset_ready(dataset, active_thresholds)
            entry = asdict(dataset)
            if is_ready:
                ready_datasets.append(entry)
            else:
                entry["blockers"] = dataset_blockers
                blocked_datasets.append(entry)

        is_ready = bool(ready_datasets) and bool(braille_code_id)
        if is_ready:
            ready_count += 1

        records.append(
            {
                "signLanguageId": language.id,
                "signLanguage": language.name,
                "region": language.region,
                "outputLanguages": list(language.output_languages),
                "selectedOutputLanguage": output_language,
                "brailleCodeId": braille_code_id,
                "ready": is_ready,
                "blockers": blockers,
                "readyDatasets": ready_datasets,
                "blockedDatasets": blocked_datasets,
            }
        )

    return {
        "thresholds": active_thresholds,
        "summary": {
            "registeredSignLanguages": len(languages),
            "datasetManifests": len(datasets),
            "readyLanguages": ready_count,
            "blockedLanguages": len(languages) - ready_count,
        },
        "languages": records,
    }


def plan_global_training_jobs(readiness: dict[str, object]) -> dict[str, object]:
    jobs: list[dict[str, object]] = []
    for record in readiness["languages"]:  # type: ignore[index]
        if not record["ready"]:  # type: ignore[index]
            continue
        for dataset in record["readyDatasets"]:  # type: ignore[index]
            jobs.append(
                {
                    "id": f"{record['signLanguageId']}-{dataset['vocabulary_id']}",
                    "signLanguageId": record["signLanguageId"],
                    "brailleCodeId": record["brailleCodeId"],
                    "datasetId": dataset["id"],
                    "vocabularyId": dataset["vocabulary_id"],
                    "modelFamily": "keypoint_phrase_classifier",
                    "status": "planned",
                }
            )

    return {
        "summary": {
            "plannedJobs": len(jobs),
            "note": "No neural training is run by this command yet. It produces safe job plans only.",
        },
        "jobs": jobs,
    }


def write_global_reports(output_dir: Path | None = None) -> dict[str, Path]:
    target = output_dir or PROJECT_ROOT / "training-runs" / "global"
    readiness = build_global_readiness()
    jobs = plan_global_training_jobs(readiness)
    readiness_path = target / "readiness.json"
    jobs_path = target / "jobs.json"
    write_json(readiness_path, readiness)
    write_json(jobs_path, jobs)
    return {"readiness": readiness_path, "jobs": jobs_path}
