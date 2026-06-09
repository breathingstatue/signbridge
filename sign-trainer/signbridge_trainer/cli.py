from __future__ import annotations

import argparse
import contextlib
import json
import sys
from dataclasses import asdict
from pathlib import Path

from .exporters import export_project_a_language_pack
from .feeds import FeedRegistry
from .global_training import build_global_readiness, plan_global_training_jobs, write_global_reports
from .iso639 import import_sign_languages
from .library import (
    LIBRARY_DIR,
    load_braille_codes,
    load_dictionary_sources,
    load_language_braille_pairings,
    load_movement_templates,
    load_sign_languages,
    load_training_plan,
    validate_training_plan,
)
from .training import describe_training_plan
from .template_matcher import match_sequence_file


def print_json(data: object) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_import_iso(args: argparse.Namespace) -> int:
    count = import_sign_languages(Path(args.output))
    print(f"Imported {count} sign-language records to {args.output}")
    return 0


def cmd_list_sign(args: argparse.Namespace) -> int:
    languages = load_sign_languages()
    if args.json:
      print_json([asdict(language) for language in languages])
    else:
      for language in languages:
          print(f"{language.id}\t{language.name}\t{language.region}\t{language.review_status}")
    return 0


def cmd_list_braille(args: argparse.Namespace) -> int:
    codes = load_braille_codes()
    if args.json:
        print_json([asdict(code) for code in codes])
    else:
        for code in codes:
            print(f"{code.id}\t{code.name}\t{code.language}\t{code.grade}")
    return 0


def cmd_list_pairings(args: argparse.Namespace) -> int:
    pairings = load_language_braille_pairings()
    if args.json:
        print_json([asdict(pairing) for pairing in pairings])
    else:
        sign_languages = {item.id: item for item in load_sign_languages()}
        for pairing in pairings:
            language = sign_languages.get(pairing.sign_language_id)
            name = language.name if language else pairing.sign_language_id
            print(
                f"{pairing.sign_language_id}\t{name}\t{pairing.output_language}\t{pairing.braille_code_id}\t{pairing.mode}"
            )
    return 0


def cmd_list_dictionary_sources(args: argparse.Namespace) -> int:
    sources = load_dictionary_sources()
    if args.json:
        print_json(sources)
    else:
        for source in sources:
            print(
                f"{source['id']}\t{source['status']}\tmetadataTemplates={source['metadataUsableForTemplates']}\tvideosTraining={source['videosUsableForTraining']}"
            )
    return 0


def cmd_list_templates(args: argparse.Namespace) -> int:
    templates = load_movement_templates()
    if args.sign_language:
        templates = [template for template in templates if template.sign_language_id == args.sign_language]
    if args.json:
        print_json([asdict(template) for template in templates])
    else:
        for template in templates:
            print(
                f"{template.id}\t{template.sign_language_id}\t{template.label}\t{template.movement}\t{template.review_status}"
            )
    return 0


def cmd_match_template(args: argparse.Namespace) -> int:
    print_json(match_sequence_file(Path(args.sequence), args.sign_language))
    return 0


def cmd_list_feeds(args: argparse.Namespace) -> int:
    registry = FeedRegistry()
    if args.direction == "input":
        print_json(registry.list_inputs())
    elif args.direction == "output":
        print_json(registry.list_outputs())
    else:
        print_json({"input": registry.list_inputs(), "output": registry.list_outputs()})
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    plan = load_training_plan(Path(args.plan))
    errors = validate_training_plan(plan)
    if errors:
        print_json({"valid": False, "errors": errors})
        return 1
    print_json({"valid": True, "plan": asdict(plan)})
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    print_json(describe_training_plan(Path(args.plan)))
    return 0


def cmd_export_project_a(args: argparse.Namespace) -> int:
    export_project_a_language_pack(
        sign_language_id=args.sign_language,
        braille_code_id=args.braille_code,
        vocabulary_path=Path(args.vocabulary),
        output_path=Path(args.output),
    )
    print(f"Exported Project A language pack to {args.output}")
    return 0


def cmd_global_readiness(args: argparse.Namespace) -> int:
    report = build_global_readiness()
    if args.output:
        from .library import write_json

        write_json(Path(args.output), report)
        print(f"Wrote global readiness report to {args.output}")
    else:
        print_json(report)
    return 0


def cmd_train_global(args: argparse.Namespace) -> int:
    if args.dry_run:
        readiness = build_global_readiness()
        print_json(plan_global_training_jobs(readiness))
        return 0

    paths = write_global_reports(Path(args.output_dir) if args.output_dir else None)
    print_json({name: str(path) for name, path in paths.items()})
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="signbridge-trainer")
    subparsers = parser.add_subparsers(required=True)

    import_parser = subparsers.add_parser("import-iso-sign-languages")
    import_parser.add_argument("--output", default=str(LIBRARY_DIR / "sign_languages.iso6393.json"))
    import_parser.set_defaults(func=cmd_import_iso)

    list_sign = subparsers.add_parser("list-sign-languages")
    list_sign.add_argument("--json", action="store_true")
    list_sign.set_defaults(func=cmd_list_sign)

    list_braille = subparsers.add_parser("list-braille-codes")
    list_braille.add_argument("--json", action="store_true")
    list_braille.set_defaults(func=cmd_list_braille)

    pairings = subparsers.add_parser("list-language-braille-pairings")
    pairings.add_argument("--json", action="store_true")
    pairings.set_defaults(func=cmd_list_pairings)

    dictionary_sources = subparsers.add_parser("list-dictionary-sources")
    dictionary_sources.add_argument("--json", action="store_true")
    dictionary_sources.set_defaults(func=cmd_list_dictionary_sources)

    templates = subparsers.add_parser("list-movement-templates")
    templates.add_argument("--sign-language")
    templates.add_argument("--json", action="store_true")
    templates.set_defaults(func=cmd_list_templates)

    match_template = subparsers.add_parser("match-template")
    match_template.add_argument("sequence")
    match_template.add_argument("--sign-language")
    match_template.set_defaults(func=cmd_match_template)

    feeds = subparsers.add_parser("list-feeds")
    feeds.add_argument("--direction", choices=["input", "output", "all"], default="all")
    feeds.set_defaults(func=cmd_list_feeds)

    validate = subparsers.add_parser("validate-plan")
    validate.add_argument("plan")
    validate.set_defaults(func=cmd_validate)

    plan = subparsers.add_parser("describe-plan")
    plan.add_argument("plan")
    plan.set_defaults(func=cmd_plan)

    export = subparsers.add_parser("export-project-a-pack")
    export.add_argument("--sign-language", required=True)
    export.add_argument("--braille-code", required=True)
    export.add_argument("--vocabulary", required=True)
    export.add_argument("--output", required=True)
    export.set_defaults(func=cmd_export_project_a)

    readiness = subparsers.add_parser("global-readiness")
    readiness.add_argument("--output")
    readiness.set_defaults(func=cmd_global_readiness)

    train_global = subparsers.add_parser("train-global")
    train_global.add_argument("--dry-run", action="store_true")
    train_global.add_argument("--output-dir")
    train_global.set_defaults(func=cmd_train_global)

    return parser


def main() -> int:
    with contextlib.suppress(AttributeError):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
