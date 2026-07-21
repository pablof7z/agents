#!/usr/bin/env python3
"""Deterministic state mechanics for the Visual Language Partner."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import sys
import uuid
from pathlib import Path
from typing import Any

AGENT_SLUG = "visual-language-partner"
SCHEMA_PREFIX = "visual-language-partner"
RATING_FIELDS = {"clarity", "ownership", "distinctiveness", "repeatability"}


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def compact_time() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def sanitize_slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9._-]+", "-", value.strip().lower()).strip(".-")
    if not slug:
        raise ValueError("Slug must contain at least one letter or number.")
    return slug[:120]


def agent_home() -> Path:
    override = os.environ.get("VISUAL_LANGUAGE_PARTNER_HOME")
    if override:
        return Path(override).expanduser().resolve()
    return (Path.home() / ".agents" / "homes" / AGENT_SLUG).resolve()


def reference_root(home: Path) -> Path:
    installed = home / "references"
    if installed.exists():
        return installed
    return Path(__file__).resolve().parent.parent / "references"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_json(path: Path, data: Any, *, overwrite: bool = True) -> None:
    if path.exists() and not overwrite:
        return
    ensure_dir(path.parent)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def initialize(home: Path) -> dict[str, Any]:
    created: list[str] = []
    copied: list[str] = []
    for relative in (
        "workflows",
        "state",
        "evidence",
        "projects",
        "experiments",
        "checkpoints",
        "archives",
    ):
        path = home / relative
        if not path.exists():
            ensure_dir(path)
            created.append(str(path))

    now = utc_now()
    defaults = (
        (
            home / "state" / "style-hypotheses.json",
            {
                "schema": f"{SCHEMA_PREFIX}/style-hypotheses/v1",
                "updated_at": now,
                "hypotheses": [],
            },
        ),
        (
            home / "state" / "collaboration-preferences.json",
            {
                "schema": f"{SCHEMA_PREFIX}/collaboration-preferences/v1",
                "updated_at": now,
                "preferences": [],
            },
        ),
    )
    for path, payload in defaults:
        if not path.exists():
            write_json(path, payload)
            created.append(str(path))

    ledger = home / "evidence" / "ratings.jsonl"
    if not ledger.exists():
        ledger.touch()
        created.append(str(ledger))

    references = reference_root(home)
    profile_source = references / "templates" / "style-profile.template.md"
    profile_target = home / "state" / "style-profile.md"
    if profile_source.exists() and not profile_target.exists():
        shutil.copy2(profile_source, profile_target)
        copied.append(str(profile_target))

    bundled_workflows = references / "default-workflows"
    if bundled_workflows.exists():
        for source in sorted(bundled_workflows.glob("*.md")):
            target = home / "workflows" / source.name
            if not target.exists():
                shutil.copy2(source, target)
                copied.append(str(target))

    manifest = home / "state" / "home-manifest.json"
    if not manifest.exists():
        write_json(
            manifest,
            {
                "schema": f"{SCHEMA_PREFIX}/home-manifest/v1",
                "agent": AGENT_SLUG,
                "initialized_at": now,
                "reference_root": str(references),
            },
        )
        created.append(str(manifest))
    return {"home": str(home), "created": created, "copied": copied}


def load_payload(args: argparse.Namespace) -> dict[str, Any]:
    sources = sum(bool(value) for value in (args.json_file, args.payload, args.stdin))
    if sources > 1:
        raise ValueError("Use only one of --json-file, --payload, or --stdin.")
    if args.json_file:
        data = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
    elif args.payload:
        data = json.loads(args.payload)
    else:
        raw = sys.stdin.read().strip() if args.stdin or not sys.stdin.isatty() else ""
        data = json.loads(raw) if raw else {}
    if not isinstance(data, dict):
        raise ValueError("Event payload must be a JSON object.")
    return data


def validate_ratings(event: dict[str, Any]) -> None:
    response = event.get("user_response", {})
    if not isinstance(response, dict):
        raise ValueError("user_response must be an object.")
    ratings = response.get("ratings", {})
    if not isinstance(ratings, dict):
        raise ValueError("user_response.ratings must be an object.")
    unknown = set(ratings) - RATING_FIELDS
    if unknown:
        raise ValueError(f"Unknown rating fields: {', '.join(sorted(unknown))}")
    for name, value in ratings.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 1 <= value <= 5:
            raise ValueError(f"Rating {name} must be a number from 1 to 5.")
    if event.get("event_type") == "rating":
        if not event.get("candidate"):
            raise ValueError("A rating event requires a candidate.")
        if not ratings:
            raise ValueError("A rating event requires at least one rating.")


def append_event(home: Path, args: argparse.Namespace) -> dict[str, Any]:
    event = load_payload(args)
    event.setdefault("schema", f"{SCHEMA_PREFIX}/feedback-event/v1")
    event.setdefault("event_id", f"evt-{compact_time()}-{uuid.uuid4().hex[:8]}")
    event.setdefault("timestamp", utc_now())
    event.setdefault("event_type", args.type or "direction")
    if args.project:
        event.setdefault("project", sanitize_slug(args.project))
    if args.candidate:
        event.setdefault("candidate", args.candidate)
    if args.round:
        event.setdefault("round", args.round)
    event.setdefault("context", {})
    event.setdefault("user_response", {})
    event.setdefault("interpretation", {})
    event.setdefault("provenance", {"source": "explicit-user-feedback"})
    validate_ratings(event)

    ledger = home / "evidence" / "ratings.jsonl"
    ensure_dir(ledger.parent)
    with ledger.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, ensure_ascii=False) + "\n")
    return {"event_id": event["event_id"], "ledger": str(ledger), "event": event}


def new_project(home: Path, args: argparse.Namespace) -> dict[str, Any]:
    project_id = sanitize_slug(args.slug)
    project = home / "projects" / project_id
    capsule_path = project / "capsule.json"
    if capsule_path.exists():
        raise FileExistsError(f"Project already exists: {project}")
    ensure_dir(project / "artifacts")
    ensure_dir(project / "rounds")
    now = utc_now()
    capsule = {
        "schema": f"{SCHEMA_PREFIX}/project-capsule/v1",
        "project_id": project_id,
        "title": args.title or project_id.replace("-", " ").title(),
        "idea": args.idea,
        "audience": args.audience,
        "format": args.format,
        "stage": "discovery",
        "created_at": now,
        "updated_at": now,
        "semantic_spine": None,
        "confirmed_rules": [],
        "local_exceptions": [],
        "open_style_questions": [],
        "current_round": None,
    }
    write_json(capsule_path, capsule)
    (project / "decisions.jsonl").touch()
    return {"project": project_id, "path": str(project), "capsule": capsule}


def status(home: Path) -> dict[str, Any]:
    ledger = home / "evidence" / "ratings.jsonl"
    events = 0
    if ledger.exists():
        events = sum(1 for line in ledger.read_text(encoding="utf-8").splitlines() if line.strip())
    projects = sorted(path.parent.name for path in (home / "projects").glob("*/capsule.json"))
    hypotheses_path = home / "state" / "style-hypotheses.json"
    hypotheses = read_json(hypotheses_path).get("hypotheses", []) if hypotheses_path.exists() else []
    return {
        "home": str(home),
        "initialized": (home / "state" / "home-manifest.json").exists(),
        "projects": projects,
        "event_count": events,
        "hypothesis_count": len(hypotheses),
        "style_profile": str(home / "state" / "style-profile.md"),
    }


def validate(home: Path) -> dict[str, Any]:
    errors: list[str] = []
    required = (
        home / "state" / "style-hypotheses.json",
        home / "state" / "collaboration-preferences.json",
        home / "state" / "style-profile.md",
        home / "evidence" / "ratings.jsonl",
    )
    for path in required:
        if not path.exists():
            errors.append(f"Missing {path}")
    for path in required[:2]:
        if path.exists():
            try:
                read_json(path)
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"Invalid JSON in {path}: {exc}")
    ledger = required[3]
    if ledger.exists():
        for index, line in enumerate(ledger.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
                validate_ratings(event)
            except (json.JSONDecodeError, ValueError) as exc:
                errors.append(f"Invalid event at line {index}: {exc}")
    return {"valid": not errors, "errors": errors, **status(home)}


def archive_reset(home: Path, confirmation: str) -> dict[str, Any]:
    if confirmation != AGENT_SLUG:
        raise ValueError(f"Pass --confirm {AGENT_SLUG} to archive and reset state.")
    archive = home / "archives" / compact_time()
    ensure_dir(archive)
    moved: list[str] = []
    for relative in ("workflows", "state", "evidence", "projects", "experiments", "checkpoints"):
        source = home / relative
        if source.exists():
            target = archive / relative
            ensure_dir(target.parent)
            shutil.move(str(source), str(target))
            moved.append(str(target))
    initialized = initialize(home)
    return {"archive": str(archive), "moved": moved, "initialized": initialized}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="Initialize durable state and mutable workflows.")

    project = sub.add_parser("new-project", help="Create a project capsule.")
    project.add_argument("--slug", required=True)
    project.add_argument("--title")
    project.add_argument("--idea")
    project.add_argument("--audience")
    project.add_argument("--format")

    event = sub.add_parser("append-event", help="Append an immutable feedback event.")
    event.add_argument("--project")
    event.add_argument("--type")
    event.add_argument("--candidate")
    event.add_argument("--round")
    event.add_argument("--json-file")
    event.add_argument("--payload")
    event.add_argument("--stdin", action="store_true")

    sub.add_parser("status", help="Summarize durable state.")
    sub.add_parser("validate", help="Validate state and feedback events.")
    reset = sub.add_parser("archive-reset", help="Archive current state and reinitialize.")
    reset.add_argument("--confirm", required=True)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    home = agent_home()
    try:
        if args.command == "init":
            result = initialize(home)
        elif args.command == "new-project":
            initialize(home)
            result = new_project(home, args)
        elif args.command == "append-event":
            initialize(home)
            result = append_event(home, args)
        elif args.command == "status":
            result = status(home)
        elif args.command == "validate":
            result = validate(home)
        elif args.command == "archive-reset":
            result = archive_reset(home, args.confirm)
        else:
            parser.error(f"Unknown command: {args.command}")
            return 2
    except (OSError, ValueError, FileExistsError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result.get("valid", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
