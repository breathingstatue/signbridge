from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


ReviewStatus = str


@dataclass(frozen=True)
class SignLanguage:
    id: str
    name: str
    region: str = "Unknown"
    output_languages: tuple[str, ...] = ()
    source: str = "manual"
    review_status: ReviewStatus = "not-reviewed"
    notes: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SignLanguage":
        return cls(
            id=str(data["id"]),
            name=str(data["name"]),
            region=str(data.get("region", "Unknown")),
            output_languages=tuple(data.get("outputLanguages", data.get("output_languages", []))),
            source=str(data.get("source", "manual")),
            review_status=str(data.get("reviewStatus", data.get("review_status", "not-reviewed"))),
            notes=str(data.get("notes", "")),
        )


@dataclass(frozen=True)
class BrailleCode:
    id: str
    name: str
    language: str
    region: str = "Global"
    grade: str = "unspecified"
    screen_readers: tuple[str, ...] = ()
    review_status: ReviewStatus = "not-reviewed"
    notes: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "BrailleCode":
        return cls(
            id=str(data["id"]),
            name=str(data["name"]),
            language=str(data["language"]),
            region=str(data.get("region", "Global")),
            grade=str(data.get("grade", "unspecified")),
            screen_readers=tuple(data.get("screenReaders", data.get("screen_readers", []))),
            review_status=str(data.get("reviewStatus", data.get("review_status", "not-reviewed"))),
            notes=str(data.get("notes", "")),
        )


@dataclass(frozen=True)
class LanguageBraillePairing:
    sign_language_id: str
    output_language: str
    braille_code_id: str
    mode: str = "same-local-language"
    review_status: ReviewStatus = "not-reviewed"
    notes: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "LanguageBraillePairing":
        return cls(
            sign_language_id=str(data["signLanguageId"]),
            output_language=str(data["outputLanguage"]),
            braille_code_id=str(data["brailleCodeId"]),
            mode=str(data.get("mode", "same-local-language")),
            review_status=str(data.get("reviewStatus", "not-reviewed")),
            notes=str(data.get("notes", "")),
        )


@dataclass(frozen=True)
class FeedHandle:
    id: str
    kind: str
    direction: str
    protocol: str
    description: str
    config: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "FeedHandle":
        return cls(
            id=str(data["id"]),
            kind=str(data["kind"]),
            direction=str(data["direction"]),
            protocol=str(data["protocol"]),
            description=str(data.get("description", "")),
            config=dict(data.get("config", {})),
        )


@dataclass(frozen=True)
class TrainingPlan:
    id: str
    sign_language_id: str
    braille_code_id: str
    input_feed_id: str
    output_feed_id: str
    vocabulary_id: str
    model_family: str = "keypoint_phrase_classifier"
    notes: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TrainingPlan":
        return cls(
            id=str(data["id"]),
            sign_language_id=str(data["signLanguageId"]),
            braille_code_id=str(data["brailleCodeId"]),
            input_feed_id=str(data["inputFeedId"]),
            output_feed_id=str(data["outputFeedId"]),
            vocabulary_id=str(data["vocabularyId"]),
            model_family=str(data.get("modelFamily", "keypoint_phrase_classifier")),
            notes=str(data.get("notes", "")),
        )


@dataclass(frozen=True)
class DatasetManifest:
    id: str
    sign_language_id: str
    vocabulary_id: str
    clip_count: int = 0
    signer_count: int = 0
    phrase_count: int = 0
    keypoint_manifest: str = ""
    consent_status: str = "unknown"
    review_status: ReviewStatus = "not-reviewed"
    notes: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "DatasetManifest":
        return cls(
            id=str(data["id"]),
            sign_language_id=str(data["signLanguageId"]),
            vocabulary_id=str(data["vocabularyId"]),
            clip_count=int(data.get("clipCount", 0)),
            signer_count=int(data.get("signerCount", 0)),
            phrase_count=int(data.get("phraseCount", 0)),
            keypoint_manifest=str(data.get("keypointManifest", "")),
            consent_status=str(data.get("consentStatus", "unknown")),
            review_status=str(data.get("reviewStatus", "not-reviewed")),
            notes=str(data.get("notes", "")),
        )


@dataclass(frozen=True)
class MovementTemplate:
    id: str
    sign_language_id: str
    label: str
    text: str
    hands: str = "any"
    handshape: str = "unknown"
    start_location: str = "unknown"
    end_location: str = "unknown"
    movement: str = "hold"
    repetition: int = 1
    min_duration_ms: int = 200
    max_duration_ms: int = 3000
    confidence_threshold: float = 0.65
    source: str = "manual"
    review_status: ReviewStatus = "not-reviewed"
    notes: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "MovementTemplate":
        return cls(
            id=str(data["id"]),
            sign_language_id=str(data["signLanguageId"]),
            label=str(data["label"]),
            text=str(data["text"]),
            hands=str(data.get("hands", "any")),
            handshape=str(data.get("handshape", "unknown")),
            start_location=str(data.get("startLocation", "unknown")),
            end_location=str(data.get("endLocation", "unknown")),
            movement=str(data.get("movement", "hold")),
            repetition=int(data.get("repetition", 1)),
            min_duration_ms=int(data.get("minDurationMs", 200)),
            max_duration_ms=int(data.get("maxDurationMs", 3000)),
            confidence_threshold=float(data.get("confidenceThreshold", 0.65)),
            source=str(data.get("source", "manual")),
            review_status=str(data.get("reviewStatus", "not-reviewed")),
            notes=str(data.get("notes", "")),
        )
