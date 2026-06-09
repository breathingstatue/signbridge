from __future__ import annotations

import csv
import io
import urllib.request
from pathlib import Path

from .library import write_json


ISO_639_3_URL = "https://iso639-3.sil.org/sites/iso639-3/files/downloads/iso-639-3.tab"


def fetch_iso_table(url: str = ISO_639_3_URL) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "SignBridgeTrainer/0.1 (+local research and accessibility tooling)"
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def parse_sign_languages(table_text: str) -> list[dict[str, object]]:
    rows = csv.DictReader(io.StringIO(table_text), delimiter="\t")
    languages: list[dict[str, object]] = []

    for row in rows:
        name = row.get("Ref_Name", "").strip()
        if "sign language" not in name.lower() and "signed" not in name.lower():
            continue

        code = row.get("Id", "").strip()
        if not code:
            continue

        languages.append(
            {
                "id": code,
                "name": name,
                "region": "Unknown",
                "outputLanguages": [],
                "source": "iso-639-3",
                "reviewStatus": "not-reviewed",
                "notes": "Imported from ISO 639-3 registry. Region, output language, and community review must be added locally.",
            }
        )

    return sorted(languages, key=lambda item: (str(item["name"]).lower(), str(item["id"])))


def import_sign_languages(output_path: Path) -> int:
    table = fetch_iso_table()
    languages = parse_sign_languages(table)
    write_json(
        output_path,
        {
            "source": ISO_639_3_URL,
            "notes": "Generated list of ISO 639-3 entries whose reference names contain 'Sign Language' or 'Signed'. Add community metadata before use.",
            "languages": languages,
        },
    )
    return len(languages)
