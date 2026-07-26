#!/usr/bin/env python3
"""Deterministic durable-state mechanics for the Native Apple Design Partner."""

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

AGENT_SLUG = "native-apple-design-partner"
SCHEMA_PREFIX = "native-apple-design-partner"
HOME_ENV = "NATIVE_APPLE_DESIGN_PARTNER_HOME"
RATING_FIELDS = {
    "task_clarity",
    "native_fit",
    "ownership",
    "distinctiveness",
    "repeatability",
}
EVENT_TYPES = {
    "direction",
    "rating",
    "selection",
    "rejection",
    "correction",
    "edit",
    "observation",
}


def utc_now() -> str:
    return (
        dt.datetime.now(dt.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def compact_time() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def sanitize_slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9._-]+", "-", value.strip().lower()).strip(".-")
    if not slug:
        raise ValueError("Slug must contain at least one letter or number.")
    return slug[:120]


def agent_home() -> Path:
    override = os.environ.get(HOME_ENV)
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
    temporary.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def initialize(home: Path) -> dict[str, Any]:
    created: list[str] = []
    copied: list[str] = []
    for relative in (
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
            home / "state" / "taste-hypotheses.json",
            {
                "schema": f"{SCHEMA_PREFIX}/taste-hypotheses/v1",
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

    ledger = home / "evidence" / "feedback.jsonl"
    if not ledger.exists():
        ledger.touch()
        created.append(str(ledger))

    references = reference_root(home)
    profile_source = references / "templates" / "taste-profile.template.md"
    profile_target = home / "state" / "taste-profile.md"
    if profile_source.exists() and not profile_target.exists():
        shutil.copy2(profile_source, profile_target)
        copied.append(str(profile_target))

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


def validate_event(event: dict[str, Any]) -> None:
    event_type = event.get("event_type")
    if event_type not in EVENT_TYPES:
        allowed = ", ".join(sorted(EVENT_TYPES))
        raise ValueError(f"event_type must be one of: {allowed}.")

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
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not 1 <= value <= 5
        ):
            raise ValueError(f"Rating {name} must be a number from 1 to 5.")

    if event_type == "rating":
        if not event.get("candidate"):
            raise ValueError("A rating event requires a candidate.")
        if not ratings:
            raise ValueError("A rating event requires at least one rating.")

    interpretation = event.get("interpretation", {})
    if not isinstance(interpretation, dict):
        raise ValueError("interpretation must be an object.")


def append_event(home: Path, args: argparse.Namespace) -> dict[str, Any]:
    event = load_payload(args)
    event.setdefault("schema", f"{SCHEMA_PREFIX}/feedback-event/v1")
    event.setdefault("event_id", f"evt-{compact_time()}-{uuid.uuid4().hex[:8]}")
    event.setdefault("timestamp", utc_now())
    event.setdefault("event_type", args.type or "direction")
    if args.project:
        event.setdefault("project", sanitize_slug(args.project))
    if args.platform:
        event.setdefault("platform", sanitize_slug(args.platform))
    if args.screen:
        event.setdefault("screen", args.screen.strip())
    if args.candidate:
        event.setdefault("candidate", args.candidate.strip())
    if args.round:
        event.setdefault("round", args.round.strip())
    event.setdefault("context", {})
    event.setdefault("user_response", {})
    event.setdefault("interpretation", {})
    event.setdefault("provenance", {"source": "explicit-user-feedback"})
    validate_event(event)

    ledger = home / "evidence" / "feedback.jsonl"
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
    platforms = [sanitize_slug(value) for value in args.platforms]
    now = utc_now()
    capsule = {
        "schema": f"{SCHEMA_PREFIX}/project-capsule/v1",
        "project_id": project_id,
        "title": args.title or project_id.replace("-", " ").title(),
        "product": args.product,
        "primary_job": args.primary_job,
        "platforms": platforms,
        "minimum_os": args.minimum_os,
        "stage": "bootstrap",
        "created_at": now,
        "updated_at": now,
        "product_model": {},
        "brand_constraints": [],
        "accessibility_constraints": [],
        "confirmed_rules": [],
        "platform_exceptions": [],
        "open_taste_questions": [],
        "current_round": None,
    }
    write_json(capsule_path, capsule)
    (project / "decisions.jsonl").touch()
    return {"project": project_id, "path": str(project), "capsule": capsule}


def read_events(ledger: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    if not ledger.exists():
        return events
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(event, dict):
                events.append(event)
    return events


def status(home: Path) -> dict[str, Any]:
    ledger = home / "evidence" / "feedback.jsonl"
    events = read_events(ledger)
    projects = sorted(path.parent.name for path in (home / "projects").glob("*/capsule.json"))
    hypotheses_path = home / "state" / "taste-hypotheses.json"
    hypotheses = (
        read_json(hypotheses_path).get("hypotheses", [])
        if hypotheses_path.exists()
        else []
    )
    recent = [
        {
            "event_id": event.get("event_id"),
            "event_type": event.get("event_type"),
            "project": event.get("project"),
            "platform": event.get("platform"),
            "candidate": event.get("candidate"),
        }
        for event in events[-5:]
    ]
    return {
        "home": str(home),
        "initialized": (home / "state" / "home-manifest.json").exists(),
        "projects": projects,
        "event_count": len(events),
        "hypothesis_count": len(hypotheses),
        "taste_profile": str(home / "state" / "taste-profile.md"),
        "recent_events": recent,
    }


def validate(home: Path) -> dict[str, Any]:
    errors: list[str] = []
    required = (
        home / "state" / "taste-hypotheses.json",
        home / "state" / "collaboration-preferences.json",
        home / "state" / "taste-profile.md",
        home / "evidence" / "feedback.jsonl",
    )
    for path in required:
        if not path.exists():
            errors.append(f"Missing {path}")

    for path in required[:2]:
        if path.exists():
            try:
                payload = read_json(path)
                if not isinstance(payload, dict):
                    errors.append(f"Expected an object in {path}")
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"Invalid JSON in {path}: {exc}")

    ledger = required[3]
    if ledger.exists():
        for index, line in enumerate(
            ledger.read_text(encoding="utf-8").splitlines(),
            1,
        ):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
                if not isinstance(event, dict):
                    raise ValueError("event must be an object")
                validate_event(event)
            except (json.JSONDecodeError, ValueError) as exc:
                errors.append(f"Invalid event at line {index}: {exc}")

    for capsule_path in (home / "projects").glob("*/capsule.json"):
        try:
            capsule = read_json(capsule_path)
            if not capsule.get("project_id") or not capsule.get("platforms"):
                errors.append(f"Incomplete project capsule: {capsule_path}")
        except (OSError, json.JSONDecodeError, AttributeError) as exc:
            errors.append(f"Invalid project capsule {capsule_path}: {exc}")

    return {"valid": not errors, "errors": errors, **status(home)}


def archive_reset(home: Path, confirmation: str) -> dict[str, Any]:
    if confirmation != AGENT_SLUG:
        raise ValueError(f"Pass --confirm {AGENT_SLUG} to archive and reset state.")
    archive = home / "archives" / compact_time()
    ensure_dir(archive)
    moved: list[str] = []
    for relative in (
        "state",
        "evidence",
        "projects",
        "experiments",
        "checkpoints",
    ):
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
    sub.add_parser("init", help="Initialize durable taste and project state.")

    project = sub.add_parser("new-project", help="Create a product-design capsule.")
    project.add_argument("--slug", required=True)
    project.add_argument("--title")
    project.add_argument("--product")
    project.add_argument("--primary-job")
    project.add_argument("--platforms", nargs="+", required=True)
    project.add_argument("--minimum-os")

    event = sub.add_parser("append-event", help="Append an immutable feedback event.")
    event.add_argument("--project")
    event.add_argument("--platform")
    event.add_argument("--screen")
    event.add_argument("--type", choices=sorted(EVENT_TYPES))
    event.add_argument("--candidate")
    event.add_argument("--round")
    event.add_argument("--json-file")
    event.add_argument("--payload")
    event.add_argument("--stdin", action="store_true")

    sub.add_parser("status", help="Summarize durable design state.")
    sub.add_parser("validate", help="Validate state, projects, and feedback events.")
    reset = sub.add_parser(
        "archive-reset",
        help="Archive current state and reinitialize.",
    )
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
