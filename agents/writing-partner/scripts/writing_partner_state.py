#!/usr/bin/env python3
"""Deterministic state and workflow mechanics for the Adaptive Writing Partner.

The script intentionally performs file operations only. Interpretation of feedback,
voice inference, workflow routing, and editorial judgment remain model responsibilities.
It uses only the Python standard library.
"""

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
from typing import Any, Iterable

AGENT_SLUG = "writing-partner"
SCHEMA_PREFIX = "writing-partner"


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
    override = os.environ.get("WRITING_PARTNER_HOME")
    if override:
        return Path(override).expanduser().resolve()
    return (Path.home() / ".agents" / "homes" / AGENT_SLUG).resolve()


def installed_reference_root(home: Path) -> Path:
    candidate = home / "references"
    if candidate.exists():
        return candidate
    # Source-checkout fallback: scripts/ sits next to references/.
    return Path(__file__).resolve().parent.parent / "references"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_json(path: Path, data: Any, *, overwrite: bool = True) -> None:
    if path.exists() and not overwrite:
        return
    ensure_dir(path.parent)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def copy_if_missing(source: Path, target: Path) -> bool:
    if target.exists():
        return False
    ensure_dir(target.parent)
    shutil.copy2(source, target)
    return True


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
    ):
        path = home / relative
        if not path.exists():
            ensure_dir(path)
            created.append(str(path))

    now = utc_now()
    defaults: list[tuple[Path, Any]] = [
        (
            home / "state" / "voice-hypotheses.json",
            {
                "schema": f"{SCHEMA_PREFIX}/voice-hypotheses/v1",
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
    ]
    for path, payload in defaults:
        if not path.exists():
            write_json(path, payload)
            created.append(str(path))

    ledger = home / "evidence" / "ledger.jsonl"
    if not ledger.exists():
        ledger.touch()
        created.append(str(ledger))

    reference_root = installed_reference_root(home)
    snapshot_template = reference_root / "templates" / "voice-snapshot.template.md"
    snapshot = home / "state" / "voice-snapshot.md"
    if snapshot_template.exists() and copy_if_missing(snapshot_template, snapshot):
        copied.append(str(snapshot))
    elif not snapshot.exists():
        snapshot.write_text(
            "# Voice Snapshot\n\nRegenerate from source evidence; do not summarize older snapshots.\n",
            encoding="utf-8",
        )
        created.append(str(snapshot))

    default_workflows = reference_root / "default-workflows"
    if default_workflows.exists():
        for source in sorted(default_workflows.glob("*.md")):
            target = home / "workflows" / source.name
            if copy_if_missing(source, target):
                copied.append(str(target))

    manifest_path = home / "state" / "home-manifest.json"
    manifest = {
        "schema": f"{SCHEMA_PREFIX}/home-manifest/v1",
        "agent": AGENT_SLUG,
        "home": str(home),
        "initialized_at": now,
        "reference_root": str(reference_root),
    }
    if not manifest_path.exists():
        write_json(manifest_path, manifest)
        created.append(str(manifest_path))

    return {"home": str(home), "created": created, "copied": copied}


def parse_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    attrs: dict[str, Any] = {}
    current_list: str | None = None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^\s+-\s+", line) and current_list:
            attrs.setdefault(current_list, []).append(re.sub(r"^\s+-\s+", "", line).strip())
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            current_list = None
            continue
        key, value = match.group(1), match.group(2).strip()
        if value == "":
            attrs[key] = []
            current_list = key
        else:
            attrs[key] = value.strip('"\'')
            current_list = None
    return attrs, body


def workflow_records(home: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    workflow_dir = home / "workflows"
    for path in sorted(workflow_dir.glob("*.md")):
        attrs, _ = parse_frontmatter(path)
        records.append(
            {
                "slug": attrs.get("slug", path.stem),
                "summary": attrs.get("summary", ""),
                "status": attrs.get("status", "unknown"),
                "version": attrs.get("version", ""),
                "path": str(path),
            }
        )
    return records


def find_workflow(home: Path, slug: str) -> Path:
    normalized = sanitize_slug(slug)
    exact = home / "workflows" / f"{normalized}.md"
    if exact.exists():
        return exact
    for record in workflow_records(home):
        if record["slug"] == slug or sanitize_slug(str(record["slug"])) == normalized:
            return Path(record["path"])
    raise FileNotFoundError(f'Workflow "{slug}" was not found in {home / "workflows"}.')


def new_project(home: Path, slug: str, title: str | None, fmt: str | None) -> dict[str, Any]:
    project_id = sanitize_slug(slug)
    project_dir = home / "projects" / project_id
    if (project_dir / "capsule.json").exists():
        raise FileExistsError(f"Project already exists: {project_dir}")
    ensure_dir(project_dir / "artifacts")
    ensure_dir(project_dir / "snapshots")
    now = utc_now()
    capsule = {
        "schema": f"{SCHEMA_PREFIX}/project-capsule/v1",
        "project_id": project_id,
        "title": title or project_id.replace("-", " ").title(),
        "created_at": now,
        "updated_at": now,
        "stage": "discovery",
        "format": fmt,
        "audience": None,
        "purpose": None,
        "central_claim": None,
        "core_tension": None,
        "what_others_miss": None,
        "uncertainties": [],
        "non_negotiables": [],
        "agent_introduced_proposals": [],
        "open_questions": [],
        "accepted_decisions": [],
        "voice_mode": None,
        "canonical_artifact": "canonical.md",
        "external_document": None,
    }
    write_json(project_dir / "capsule.json", capsule)
    (project_dir / "canonical.md").write_text(
        f"# {capsule['title']}\n\n<!-- Canonical working artifact. -->\n",
        encoding="utf-8",
    )
    (project_dir / "decisions.jsonl").touch()
    return {"project": project_id, "path": str(project_dir), "capsule": capsule}


def list_projects(home: Path) -> list[dict[str, Any]]:
    projects: list[dict[str, Any]] = []
    for capsule_path in sorted((home / "projects").glob("*/capsule.json")):
        try:
            capsule = read_json(capsule_path)
        except (OSError, json.JSONDecodeError) as exc:
            projects.append({"path": str(capsule_path.parent), "error": str(exc)})
            continue
        projects.append(
            {
                "project_id": capsule.get("project_id", capsule_path.parent.name),
                "title": capsule.get("title"),
                "stage": capsule.get("stage"),
                "updated_at": capsule.get("updated_at"),
                "path": str(capsule_path.parent),
            }
        )
    return projects


def load_payload(args: argparse.Namespace) -> dict[str, Any]:
    sources = sum(
        bool(value)
        for value in (
            getattr(args, "json_file", None),
            getattr(args, "payload", None),
            getattr(args, "stdin", False),
        )
    )
    if sources > 1:
        raise ValueError("Use only one of --json-file, --payload, or --stdin.")
    if getattr(args, "json_file", None):
        data = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
    elif getattr(args, "payload", None):
        data = json.loads(args.payload)
    else:
        if sys.stdin.isatty() and not getattr(args, "stdin", False):
            data = {}
        else:
            raw = sys.stdin.read().strip()
            data = json.loads(raw) if raw else {}
    if not isinstance(data, dict):
        raise ValueError("Event payload must be a JSON object.")
    return data


def append_event(home: Path, args: argparse.Namespace) -> dict[str, Any]:
    payload = load_payload(args)
    now = utc_now()
    event = dict(payload)
    event.setdefault("schema", f"{SCHEMA_PREFIX}/feedback-event/v1")
    event.setdefault("event_id", f"evt-{compact_time()}-{uuid.uuid4().hex[:8]}")
    event.setdefault("timestamp", now)
    if args.project:
        event.setdefault("project", sanitize_slug(args.project))
    if args.type:
        event.setdefault("event_type", args.type)
    event.setdefault("context", {})
    event.setdefault("source_material", {})
    event.setdefault("user_response", {})
    event.setdefault("interpretation", {})
    event.setdefault("provenance", {})

    ledger = home / "evidence" / "ledger.jsonl"
    ensure_dir(ledger.parent)
    with ledger.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False) + "\n")
    return {"event_id": event["event_id"], "ledger": str(ledger), "event": event}


def iter_events(ledger: Path) -> Iterable[dict[str, Any]]:
    if not ledger.exists():
        return []
    events: list[dict[str, Any]] = []
    with ledger.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON in {ledger}:{line_number}: {exc}") from exc
            if not isinstance(value, dict):
                raise ValueError(f"Ledger entry at {ledger}:{line_number} is not an object.")
            events.append(value)
    return events


def capture_workflow(home: Path, slug: str, summary: str, body_file: str | None) -> dict[str, Any]:
    normalized = sanitize_slug(slug)
    path = home / "workflows" / f"{normalized}.md"
    if path.exists():
        raise FileExistsError(f"Workflow already exists: {path}")
    if body_file:
        body = Path(body_file).read_text(encoding="utf-8").strip()
    elif not sys.stdin.isatty():
        body = sys.stdin.read().strip()
    else:
        body = "# " + normalized.replace("-", " ").title() + "\n\n## Objective\n\nDescribe the observed repeatable process."
    content = f"""---
slug: {normalized}
summary: {summary}
version: 1
status: provisional
triggers:
  - to-be-refined-after-real-use
entry_states:
  - unknown
possible_outputs:
  - useful-result
memory_reads:
  - relevant-project-state
memory_writes:
  - raw-evidence-ledger
checkpoints:
  - after-useful-result
skip_rules:
  - Do not make this active until reviewed after real use.
---

{body}

## Review log

- {utc_now()}: Captured as provisional from observed work.
"""
    ensure_dir(path.parent)
    path.write_text(content, encoding="utf-8")
    return {"workflow": normalized, "path": str(path), "status": "provisional"}


def review_workflow(home: Path, slug: str, note: str) -> dict[str, Any]:
    path = find_workflow(home, slug)
    text = path.read_text(encoding="utf-8").rstrip()
    if "\n## Review log\n" not in text:
        text += "\n\n## Review log\n"
    text += f"\n- {utc_now()}: {note.strip()}\n"
    path.write_text(text, encoding="utf-8")
    return {"workflow": slug, "path": str(path), "note": note.strip()}


def checkpoint(home: Path, project: str, event_limit: int, output: str | None) -> dict[str, Any]:
    project_id = sanitize_slug(project)
    project_dir = home / "projects" / project_id
    capsule_path = project_dir / "capsule.json"
    if not capsule_path.exists():
        raise FileNotFoundError(f"Project capsule not found: {capsule_path}")

    voice_path = home / "state" / "voice-hypotheses.json"
    collab_path = home / "state" / "collaboration-preferences.json"
    snapshot_path = home / "state" / "voice-snapshot.md"
    events = list(iter_events(home / "evidence" / "ledger.jsonl"))
    relevant = [event for event in events if event.get("project") in (None, project_id)]

    packet = {
        "schema": f"{SCHEMA_PREFIX}/checkpoint/v1",
        "created_at": utc_now(),
        "project": read_json(capsule_path),
        "canonical_artifact": str(project_dir / "canonical.md"),
        "voice_hypotheses": read_json(voice_path) if voice_path.exists() else None,
        "collaboration_preferences": read_json(collab_path) if collab_path.exists() else None,
        "voice_snapshot_path": str(snapshot_path),
        "recent_relevant_events": relevant[-max(event_limit, 0) :],
        "instructions": [
            "Load the canonical artifact separately when needed.",
            "Treat raw events as source evidence and derived state as revisable.",
            "Do not paste discarded experiments into the lead context.",
        ],
    }
    if output:
        target = Path(output).expanduser().resolve()
    else:
        target = home / "checkpoints" / f"{compact_time()}-{project_id}.json"
    write_json(target, packet)
    return {"checkpoint": str(target), "project": project_id, "events": len(packet["recent_relevant_events"])}


def validate(home: Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    required_json = [
        home / "state" / "voice-hypotheses.json",
        home / "state" / "collaboration-preferences.json",
    ]
    for path in required_json:
        if not path.exists():
            errors.append(f"Missing required state file: {path}")
            continue
        try:
            value = read_json(path)
            if not isinstance(value, dict):
                errors.append(f"Expected object in {path}")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON in {path}: {exc}")

    ledger = home / "evidence" / "ledger.jsonl"
    try:
        list(iter_events(ledger))
    except (OSError, ValueError) as exc:
        errors.append(str(exc))

    workflows = workflow_records(home)
    if not workflows:
        errors.append(f"No workflows found in {home / 'workflows'}")
    for record in workflows:
        if not record["summary"]:
            warnings.append(f"Workflow has no summary: {record['path']}")

    for capsule_path in (home / "projects").glob("*/capsule.json"):
        try:
            capsule = read_json(capsule_path)
            if not capsule.get("project_id"):
                errors.append(f"Project capsule has no project_id: {capsule_path}")
            canonical = capsule_path.parent / str(capsule.get("canonical_artifact", "canonical.md"))
            if not canonical.exists():
                warnings.append(f"Canonical artifact missing: {canonical}")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid project capsule {capsule_path}: {exc}")

    return {"home": str(home), "valid": not errors, "errors": errors, "warnings": warnings}


def print_result(result: Any, *, as_json: bool = True) -> None:
    if as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(result)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", help="Override the writing-partner home directory.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="Initialize mutable workflows and state.")

    list_wf = sub.add_parser("list-workflows", help="List installed mutable workflows.")
    list_wf.add_argument("--json", action="store_true", help="Emit JSON instead of text.")

    show_wf = sub.add_parser("show-workflow", help="Print one workflow file.")
    show_wf.add_argument("slug")

    new = sub.add_parser("new-project", help="Create a project capsule and canonical artifact.")
    new.add_argument("slug")
    new.add_argument("--title")
    new.add_argument("--format")

    list_p = sub.add_parser("list-projects", help="List project capsules.")
    list_p.add_argument("--json", action="store_true")

    event = sub.add_parser("append-event", help="Append a raw feedback event to the ledger.")
    event.add_argument("--project")
    event.add_argument("--type")
    event.add_argument("--json-file")
    event.add_argument("--payload")
    event.add_argument("--stdin", action="store_true")

    capture = sub.add_parser("capture-workflow", help="Create a provisional workflow.")
    capture.add_argument("slug")
    capture.add_argument("--summary", required=True)
    capture.add_argument("--body-file")

    review = sub.add_parser("review-workflow", help="Append an observed review note.")
    review.add_argument("slug")
    review.add_argument("--note", required=True)

    check = sub.add_parser("checkpoint", help="Create a compact context checkpoint.")
    check.add_argument("project")
    check.add_argument("--events", type=int, default=25)
    check.add_argument("--output")

    sub.add_parser("validate", help="Validate runtime state and workflow files.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    home = Path(args.home).expanduser().resolve() if args.home else agent_home()

    try:
        if args.command == "init":
            print_result(initialize(home))
        elif args.command == "list-workflows":
            initialize(home)
            records = workflow_records(home)
            if args.json:
                print_result(records)
            else:
                for record in records:
                    print(f"{record['slug']}: {record['summary']} [{record['status']}]")
        elif args.command == "show-workflow":
            initialize(home)
            print(find_workflow(home, args.slug).read_text(encoding="utf-8"), end="")
        elif args.command == "new-project":
            initialize(home)
            print_result(new_project(home, args.slug, args.title, args.format))
        elif args.command == "list-projects":
            initialize(home)
            records = list_projects(home)
            if args.json:
                print_result(records)
            else:
                for record in records:
                    if "error" in record:
                        print(f"ERROR {record['path']}: {record['error']}")
                    else:
                        print(f"{record['project_id']}: {record.get('title')} [{record.get('stage')}]")
        elif args.command == "append-event":
            initialize(home)
            print_result(append_event(home, args))
        elif args.command == "capture-workflow":
            initialize(home)
            print_result(capture_workflow(home, args.slug, args.summary, args.body_file))
        elif args.command == "review-workflow":
            initialize(home)
            print_result(review_workflow(home, args.slug, args.note))
        elif args.command == "checkpoint":
            initialize(home)
            print_result(checkpoint(home, args.project, args.events, args.output))
        elif args.command == "validate":
            initialize(home)
            result = validate(home)
            print_result(result)
            return 0 if result["valid"] else 1
        else:
            parser.error(f"Unknown command: {args.command}")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
