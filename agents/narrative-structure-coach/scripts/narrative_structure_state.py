#!/usr/bin/env python3
"""Deterministic state mechanics for the Narrative Structure Coach.

The helper manages provenance, evidence references, status gates, immutable
evaluation snapshots, and artifact integrity. Interpretation and editorial
judgment remain agent responsibilities.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import uuid
from contextlib import contextmanager, nullcontext
from pathlib import Path
from typing import Any

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt

AGENT_SLUG = "narrative-structure-coach"
SCHEMA = "narrative-structure-coach"
DIMENSIONS = {
    "arc", "opening", "stakes", "beats", "turns", "ending", "pacing",
    "information-release", "scene-reflection", "paragraphs", "transitions",
    "cadence", "clarity", "other",
}
HYPOTHESIS_STATUSES = {"candidate", "supported", "validated", "retired"}
POLARITIES = {"support", "counterexample"}
COMPLETENESS = {"complete", "excerpt"}
EVALUATION_ARTIFACTS = (
    "content-packet.md",
    "packet-construction.md",
    "model-prediction.md",
    "neutral-control.md",
    "answer-key.md",
    "adjudication.md",
)
HYPOTHESIS_HASH_FIELDS = (
    "dimension",
    "mechanism",
    "scope",
    "support_observation_ids",
    "counter_observation_ids",
    "falsifier",
    "genericity_check",
)
MUTATING_CORPUS_COMMANDS = {
    "add-source",
    "freeze-split",
    "observe",
    "hypothesis",
    "new-evaluation",
    "freeze-evaluation",
    "score",
    "complete-evaluation",
    "invalidate-evaluation",
}


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def slug(value: str) -> str:
    result = re.sub(r"[^a-z0-9._-]+", "-", value.strip().lower()).strip(".-")
    if not result:
        raise ValueError("Identifier must contain a letter or number.")
    return result[:120]


def required_text(value: str, label: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError(f"{label} must not be empty.")
    return value


def home() -> Path:
    override = os.environ.get("NARRATIVE_STRUCTURE_HOME") or os.environ.get("AGENT_HOME")
    if override:
        return Path(override).expanduser().resolve()
    return (Path.home() / ".agents" / "homes" / AGENT_SLUG).resolve()


def references(root: Path) -> Path:
    installed = root / "references"
    if installed.exists():
        return installed
    return Path(__file__).resolve().parent.parent / "references"


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    """Atomically replace JSON using a unique temporary in the destination directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        temporary.replace(path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def append_jsonl(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False) + "\n")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def hypothesis_content_hash(record: dict[str, Any]) -> str:
    content = {field: record.get(field) for field in HYPOTHESIS_HASH_FIELDS}
    encoded = json.dumps(
        content, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return sha256_bytes(encoded)


def initialize(root: Path) -> dict[str, Any]:
    created: list[str] = []
    copied: list[str] = []
    for relative in ("runbooks", "state", "corpora", "projects"):
        target = root / relative
        if not target.exists():
            target.mkdir(parents=True)
            created.append(str(target))
    reference_root = references(root)
    default_runbooks = reference_root / "default-runbooks"
    if default_runbooks.exists():
        for source in sorted(default_runbooks.glob("*.md")):
            target = root / "runbooks" / source.name
            if not target.exists():
                shutil.copy2(source, target)
                copied.append(str(target))
    manifest = root / "state" / "home-manifest.json"
    if not manifest.exists():
        write_json(manifest, {
            "schema": f"{SCHEMA}/home-manifest/v1",
            "agent": AGENT_SLUG,
            "home": str(root),
            "reference_root": str(reference_root),
            "initialized_at": now(),
        })
        created.append(str(manifest))
    return {"home": str(root), "created": created, "copied": copied}


def corpus_dir(root: Path, corpus: str) -> Path:
    path = root / "corpora" / slug(corpus)
    if not (path / "manifest.json").exists():
        raise FileNotFoundError(f'Corpus "{corpus}" does not exist: {path}')
    return path


@contextmanager
def corpus_lock(root: Path, corpus: str):
    """Serialize complete durable-state mutations for one existing corpus."""
    path = root / "corpora" / slug(corpus)
    if not path.is_dir():
        raise FileNotFoundError(f'Corpus "{corpus}" does not exist: {path}')
    lock_path = path / ".state.lock"
    if fcntl is not None:
        with lock_path.open("a+", encoding="utf-8") as handle:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        return

    with lock_path.open("a+b") as handle:  # Windows: lock the first byte.
        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write(b"\0")
            handle.flush()
        handle.seek(0)
        msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        try:
            yield
        finally:
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)


def create_corpus(root: Path, corpus: str, subject: str, description: str | None) -> dict[str, Any]:
    identifier = slug(corpus)
    path = root / "corpora" / identifier
    if path.exists():
        raise FileExistsError(f"Corpus already exists: {path}")
    for relative in ("evidence", "notes", "models", "evaluations", "checkpoints"):
        (path / relative).mkdir(parents=True, exist_ok=True)
    timestamp = now()
    write_json(path / "manifest.json", {
        "schema": f"{SCHEMA}/corpus/v2",
        "corpus_id": identifier,
        "subject": required_text(subject, "subject"),
        "description": description,
        "created_at": timestamp,
        "updated_at": timestamp,
        "split_frozen_at": None,
        "sources": [],
    })
    (path / "evidence" / "observations.jsonl").touch()
    write_json(path / "models" / "hypotheses.json", {
        "schema": f"{SCHEMA}/hypotheses/v2",
        "updated_at": timestamp,
        "hypotheses": [],
    })
    (path / "models" / "hypothesis-history.jsonl").touch()
    template = references(root) / "templates" / "structural-model.template.md"
    if template.exists():
        shutil.copy2(template, path / "models" / "structural-model.md")
    else:
        (path / "models" / "structural-model.md").write_text("# Structural Model\n", encoding="utf-8")
    return {"corpus": identifier, "path": str(path)}


def find_source(manifest: dict[str, Any], source_id: str) -> dict[str, Any]:
    wanted = slug(source_id)
    for source in manifest.get("sources", []):
        if source.get("source_id") == wanted:
            return source
    raise KeyError(f'Unknown source "{source_id}".')


def add_source(args: argparse.Namespace, root: Path) -> dict[str, Any]:
    path = corpus_dir(root, args.corpus)
    manifest_path = path / "manifest.json"
    manifest = read_json(manifest_path)
    identifier = slug(args.source_id)
    canonical_work_id = slug(args.canonical_work_id)
    sources = manifest.get("sources", [])
    duplicate_checks = (
        ("source_id", identifier, "Source ID"),
        ("canonical_work_id", canonical_work_id, "Canonical work ID"),
        ("locator", required_text(args.locator, "locator"), "Locator"),
        ("content_hash", required_text(args.content_hash, "content hash"), "Content hash"),
    )
    for field, value, label in duplicate_checks:
        if any(item.get(field) == value for item in sources):
            raise FileExistsError(f'{label} "{value}" already exists in this corpus.')
    if manifest.get("split_frozen_at"):
        raise ValueError("Corpus split is frozen; sources cannot be added or revised.")
    record = {
        "source_id": identifier,
        "canonical_work_id": canonical_work_id,
        "title": required_text(args.title, "title"),
        "locator": required_text(args.locator, "locator"),
        "content_hash": required_text(args.content_hash, "content hash"),
        "completeness": args.completeness,
        "access_basis": required_text(args.access_basis, "access basis"),
        "access_quality": required_text(args.access_quality, "access quality"),
        "topic": required_text(args.topic, "topic"),
        "length": args.length,
        "edition": args.edition,
        "translation": args.translation,
        "kind": required_text(args.kind, "kind"),
        "split": args.split,
        "published": args.published,
        "added_at": now(),
    }
    manifest["sources"].append(record)
    manifest["updated_at"] = now()
    write_json(manifest_path, manifest)
    note = path / "notes" / f"{identifier}.md"
    template = references(root) / "templates" / "source-note.template.md"
    content = template.read_text(encoding="utf-8") if template.exists() else "# Source Note\n"
    prefix = (
        f"<!-- source_id: {identifier}; canonical_work_id: {canonical_work_id}; "
        f"split: {args.split} -->\n\n"
    )
    note.write_text(prefix + content, encoding="utf-8")
    return {"corpus": slug(args.corpus), "source": record, "note": str(note)}


def freeze_split(root: Path, corpus: str) -> dict[str, Any]:
    path = corpus_dir(root, corpus)
    manifest_path = path / "manifest.json"
    manifest = read_json(manifest_path)
    discovery = {item["canonical_work_id"] for item in manifest["sources"] if item["split"] == "discovery"}
    holdout = {item["canonical_work_id"] for item in manifest["sources"] if item["split"] == "holdout"}
    if len(discovery) < 3 or len(holdout) < 2:
        raise ValueError(
            "Freeze requires at least three independent discovery works and two independent holdout works."
        )
    if manifest.get("split_frozen_at"):
        return {"corpus": slug(corpus), "split_frozen_at": manifest["split_frozen_at"], "changed": False}
    manifest["split_frozen_at"] = now()
    manifest["updated_at"] = now()
    write_json(manifest_path, manifest)
    return {"corpus": slug(corpus), "split_frozen_at": manifest["split_frozen_at"], "changed": True}


def read_jsonl(path: Path, label: str) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    if not path.exists():
        return result
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid {label} JSON on line {line_number}: {error}") from error
        if not isinstance(item, dict):
            raise ValueError(f"Invalid {label} JSON on line {line_number}: expected an object")
        result.append(item)
    return result


def observations(path: Path) -> list[dict[str, Any]]:
    return read_jsonl(path / "evidence" / "observations.jsonl", "observation")


def add_observation(
    root: Path, corpus: str, source_id: str, dimension: str, claim: str,
    anchor: str, polarity: str, confidence: str,
) -> dict[str, Any]:
    path = corpus_dir(root, corpus)
    manifest = read_json(path / "manifest.json")
    if not manifest.get("split_frozen_at"):
        raise ValueError("Freeze discovery and holdout splits before recording observations.")
    source = find_source(manifest, source_id)
    if source["split"] != "discovery":
        raise ValueError("Holdout material cannot enter the discovery observation ledger.")
    record = {
        "observation_id": f"obs-{uuid.uuid4().hex[:12]}",
        "source_id": source["source_id"],
        "dimension": dimension,
        "claim": required_text(claim, "claim"),
        "anchor": required_text(anchor, "anchor"),
        "polarity": polarity,
        "confidence": confidence,
        "created_at": now(),
    }
    append_jsonl(path / "evidence" / "observations.jsonl", record)
    return record


def hypotheses(path: Path) -> list[dict[str, Any]]:
    return read_json(path / "models" / "hypotheses.json").get("hypotheses", [])


def evaluation_scores(evaluation_path: Path) -> list[dict[str, Any]]:
    return read_jsonl(evaluation_path / "scores.jsonl", f"score in {evaluation_path}")


def completed_evaluations(path: Path) -> set[str]:
    completed: set[str] = set()
    for manifest_path in (path / "evaluations").glob("*/manifest.json"):
        try:
            manifest = read_json(manifest_path)
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        if manifest.get("status") == "complete":
            completed.add(manifest.get("evaluation_id", manifest_path.parent.name))
    return completed


def artifact_integrity_errors(evaluation_path: Path, manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    prereg = evaluation_path / "preregistration.md"
    expected_prereg = manifest.get("preregistration_sha256")
    if not expected_prereg or not prereg.exists() or sha256_file(prereg) != expected_prereg:
        errors.append("preregistration hash mismatch")
    expected_artifacts = manifest.get("artifact_sha256", {})
    if not isinstance(expected_artifacts, dict):
        expected_artifacts = {}
        errors.append("artifact hash registry is malformed")
    for name in EVALUATION_ARTIFACTS:
        artifact = evaluation_path / name
        if not artifact.exists() or expected_artifacts.get(name) != sha256_file(artifact):
            errors.append(f"artifact hash mismatch: {name}")
    scores_path = evaluation_path / "scores.jsonl"
    if not scores_path.exists() or manifest.get("scores_sha256") != sha256_file(scores_path):
        errors.append("scores hash mismatch")
    return errors


def score_for(scores: list[dict[str, Any]], hypothesis_id: str) -> dict[str, Any] | None:
    matches = [item for item in scores if item.get("hypothesis_id") == hypothesis_id]
    return matches[0] if len(matches) == 1 else None


def qualifying_evaluations(
    path: Path, hypothesis: dict[str, Any], evaluation_ids: list[str] | None = None
) -> dict[str, str]:
    """Return qualifying evaluation IDs mapped to independent canonical holdout works."""
    qualifying: dict[str, str] = {}
    allowed = set(evaluation_ids) if evaluation_ids is not None else None
    for manifest_path in sorted((path / "evaluations").glob("*/manifest.json")):
        try:
            manifest = read_json(manifest_path)
            evaluation_id = manifest.get("evaluation_id")
            if allowed is not None and evaluation_id not in allowed:
                continue
            if manifest.get("status") != "complete" or manifest.get("independent_workers") is not True:
                continue
            snapshots = {
                item.get("hypothesis_id"): item
                for item in manifest.get("hypothesis_snapshots", [])
                if isinstance(item, dict)
            }
            snapshot = snapshots.get(hypothesis.get("hypothesis_id"))
            if not snapshot or snapshot.get("content_sha256") != hypothesis.get("content_sha256"):
                continue
            if artifact_integrity_errors(manifest_path.parent, manifest):
                continue
            score = score_for(evaluation_scores(manifest_path.parent), hypothesis["hypothesis_id"])
            if score is None or score.get("lift", -99) < manifest.get("minimum_lift", 1):
                continue
            canonical = manifest.get("holdout_canonical_work_id")
            if canonical:
                qualifying[evaluation_id] = canonical
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
            continue
    return qualifying


def upsert_hypothesis(args: argparse.Namespace, root: Path) -> dict[str, Any]:
    path = corpus_dir(root, args.corpus)
    manifest = read_json(path / "manifest.json")
    source_by_id = {item["source_id"]: item for item in manifest.get("sources", [])}
    ledger = {item["observation_id"]: item for item in observations(path)}
    support = list(dict.fromkeys(args.support or []))
    counter = list(dict.fromkeys(args.counter or []))
    overlap = sorted(set(support) & set(counter))
    if overlap:
        raise ValueError(f"Support and counterexample sets must be disjoint: {', '.join(overlap)}")
    missing = [item for item in support + counter if item not in ledger]
    if missing:
        raise ValueError(f"Unknown observation IDs: {', '.join(missing)}")
    bad_support = [item for item in support if ledger[item].get("polarity") != "support"]
    bad_counter = [item for item in counter if ledger[item].get("polarity") != "counterexample"]
    if bad_support:
        raise ValueError(f"Support references must have support polarity: {', '.join(bad_support)}")
    if bad_counter:
        raise ValueError(f"Counter references must have counterexample polarity: {', '.join(bad_counter)}")
    if not support:
        raise ValueError("Candidate hypotheses require at least one support observation.")
    canonical_support = {
        source_by_id[ledger[item]["source_id"]]["canonical_work_id"] for item in support
    }
    if args.status in {"supported", "validated"} and (len(support) < 3 or len(canonical_support) < 3):
        raise ValueError(
            "Supported and validated hypotheses require three support observations from three canonical works."
        )
    identifier = slug(args.hypothesis_id)
    payload_path = path / "models" / "hypotheses.json"
    payload = read_json(payload_path)
    existing = next(
        (item for item in payload.get("hypotheses", []) if item.get("hypothesis_id") == identifier),
        None,
    )
    if existing and existing.get("status") == "retired" and args.status != "retired":
        raise ValueError(f'Retired hypothesis "{identifier}" cannot be revived.')
    if args.status == "retired" and not args.retirement_reason:
        raise ValueError("Retired hypotheses require a nonempty retirement reason.")
    timestamp = now()
    record = {
        "hypothesis_id": identifier,
        "revision": int(existing.get("revision", 0)) + 1 if existing else 1,
        "dimension": args.dimension,
        "mechanism": required_text(args.mechanism, "mechanism"),
        "scope": required_text(args.scope, "scope"),
        "support_observation_ids": support,
        "counter_observation_ids": counter,
        "evaluation_ids": list(dict.fromkeys(slug(item) for item in (args.evaluation or []))),
        "confidence": args.confidence,
        "status": args.status,
        "retirement_reason": (
            required_text(args.retirement_reason, "retirement reason")
            if args.status == "retired" else None
        ),
        "falsifier": required_text(args.falsifier, "falsifier"),
        "genericity_check": required_text(args.genericity_check, "genericity check"),
        "created_at": existing.get("created_at", timestamp) if existing else timestamp,
        "updated_at": timestamp,
    }
    record["content_sha256"] = hypothesis_content_hash(record)
    if args.status == "validated":
        qualifying = qualifying_evaluations(path, record, record["evaluation_ids"])
        if len(set(qualifying.values())) < 2:
            raise ValueError(
                "Validated status requires qualifying independent evaluations on two canonical holdout works."
            )
    retained = [item for item in payload.get("hypotheses", []) if item.get("hypothesis_id") != identifier]
    retained.append(record)
    payload["hypotheses"] = sorted(retained, key=lambda item: item["hypothesis_id"])
    payload["updated_at"] = timestamp
    write_json(payload_path, payload)
    append_jsonl(path / "models" / "hypothesis-history.jsonl", record)
    return record


def preregistration_text(evaluation: dict[str, Any]) -> str:
    snapshot_lines = []
    for item in evaluation["hypothesis_snapshots"]:
        snapshot_lines.extend((
            f"## {item['hypothesis_id']}",
            f"- revision: {item['revision']}",
            f"- content_sha256: {item['content_sha256']}",
            f"- dimension: {item['dimension']}",
            f"- mechanism: {item['mechanism']}",
            f"- scope: {item['scope']}",
            "",
        ))
    return "\n".join((
        "# Evaluation Preregistration",
        "",
        f"- evaluation_id: {evaluation['evaluation_id']}",
        f"- holdout_source_id: {evaluation['holdout_source_id']}",
        f"- holdout_canonical_work_id: {evaluation['holdout_canonical_work_id']}",
        f"- mode: {evaluation['mode']}",
        f"- minimum_lift: {evaluation['minimum_lift']}",
        "",
        *snapshot_lines,
        "## Frozen protocol",
        "- packet rules: REQUIRED: define packet inclusion and exclusion rules",
        "- rubric: REQUIRED: define the scoring rubric",
        "- worker allowlists: REQUIRED: name allowed workers and role separation",
        "- success threshold: REQUIRED: define success",
        "- failure threshold: REQUIRED: define failure",
        "- ambiguity threshold: REQUIRED: define ambiguity handling",
        "- model/settings: REQUIRED: freeze model identity and settings",
        "- rights/retention: REQUIRED: record rights basis and retention policy",
        "",
    ))


def preregistration_frozen_errors(text: str, evaluation: dict[str, Any]) -> list[str]:
    expected = [
        f"- evaluation_id: {evaluation.get('evaluation_id')}",
        f"- holdout_source_id: {evaluation.get('holdout_source_id')}",
        f"- holdout_canonical_work_id: {evaluation.get('holdout_canonical_work_id')}",
        f"- mode: {evaluation.get('mode')}",
        f"- minimum_lift: {evaluation.get('minimum_lift')}",
    ]
    for item in evaluation.get("hypothesis_snapshots", []):
        expected.extend((
            f"## {item.get('hypothesis_id')}",
            f"- revision: {item.get('revision')}",
            f"- content_sha256: {item.get('content_sha256')}",
            f"- dimension: {item.get('dimension')}",
            f"- mechanism: {item.get('mechanism')}",
            f"- scope: {item.get('scope')}",
        ))
    return [line for line in expected if line not in text]


def create_evaluation(args: argparse.Namespace, root: Path) -> dict[str, Any]:
    path = corpus_dir(root, args.corpus)
    corpus_manifest = read_json(path / "manifest.json")
    if not corpus_manifest.get("split_frozen_at"):
        raise ValueError("Freeze discovery and holdout splits before creating evaluations.")
    source = find_source(corpus_manifest, args.source)
    if source["split"] != "holdout":
        raise ValueError("Evaluations require a source assigned to holdout before analysis.")
    identifier = slug(args.evaluation_id)
    current = {item["hypothesis_id"]: item for item in hypotheses(path)}
    normalized = list(dict.fromkeys(slug(item) for item in args.hypothesis))
    if not normalized:
        raise ValueError("An evaluation must pre-register at least one hypothesis.")
    unknown = [item for item in normalized if item not in current]
    if unknown:
        raise ValueError(f"Unknown hypothesis IDs: {', '.join(unknown)}")
    disallowed = [item for item in normalized if current[item].get("status") not in {"supported", "validated"}]
    if disallowed:
        raise ValueError(
            "Evaluations accept only supported or validated hypotheses: " + ", ".join(disallowed)
        )
    target = path / "evaluations" / identifier
    if target.exists():
        raise FileExistsError(f"Evaluation already exists: {target}")
    target.mkdir(parents=True)
    snapshots = [{
        "hypothesis_id": item,
        "revision": current[item]["revision"],
        "content_sha256": current[item]["content_sha256"],
        "dimension": current[item]["dimension"],
        "mechanism": current[item]["mechanism"],
        "scope": current[item]["scope"],
    } for item in normalized]
    timestamp = now()
    evaluation = {
        "schema": f"{SCHEMA}/evaluation/v2",
        "evaluation_id": identifier,
        "holdout_source_id": source["source_id"],
        "holdout_canonical_work_id": source["canonical_work_id"],
        "mode": args.mode,
        "hypothesis_ids": normalized,
        "hypothesis_snapshots": snapshots,
        "minimum_lift": args.minimum_lift,
        "status": "planned",
        "independent_workers": None,
        "created_at": timestamp,
        "preregistered_at": None,
        "preregistration_sha256": None,
        "completed_at": None,
        "invalidated_at": None,
        "invalidation_reason": None,
    }
    write_json(target / "manifest.json", evaluation)
    (target / "scores.jsonl").touch()
    (target / "preregistration.md").write_text(preregistration_text(evaluation), encoding="utf-8")
    return {"evaluation": evaluation, "path": str(target)}


def freeze_evaluation(root: Path, corpus: str, evaluation_id: str) -> dict[str, Any]:
    path = corpus_dir(root, corpus) / "evaluations" / slug(evaluation_id)
    manifest_path = path / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Evaluation does not exist: {path}")
    manifest = read_json(manifest_path)
    if manifest.get("status") != "planned":
        raise ValueError(
            f"Only planned evaluations can be preregistered; status is {manifest.get('status')}."
        )
    preregistration_path = path / "preregistration.md"
    if not preregistration_path.exists():
        raise ValueError("Missing evaluation artifact: preregistration.md")
    preregistration = preregistration_path.read_text(encoding="utf-8")
    if len(preregistration.strip()) < 100:
        raise ValueError("Preregistration must be nontrivial and nonempty.")
    if re.search(r"\bREQUIRED\b", preregistration):
        raise ValueError("Preregistration still contains REQUIRED markers.")
    missing_frozen = preregistration_frozen_errors(preregistration, manifest)
    if missing_frozen:
        raise ValueError(
            "Preregistration changed frozen evaluation details: " + ", ".join(missing_frozen)
        )
    if evaluation_scores(path):
        raise ValueError("An evaluation cannot be preregistered after scores have been recorded.")
    manifest["status"] = "preregistered"
    manifest["preregistered_at"] = now()
    manifest["preregistration_sha256"] = sha256_file(preregistration_path)
    write_json(manifest_path, manifest)
    return manifest


def require_frozen_preregistration(path: Path, manifest: dict[str, Any]) -> str:
    preregistration_path = path / "preregistration.md"
    expected = manifest.get("preregistration_sha256")
    if not isinstance(expected, str) or not expected:
        raise ValueError("Evaluation has no frozen preregistration hash.")
    if not preregistration_path.exists() or sha256_file(preregistration_path) != expected:
        raise ValueError("Preregistration hash does not match the frozen evaluation manifest.")
    return preregistration_path.read_text(encoding="utf-8")


def record_score(args: argparse.Namespace, root: Path) -> dict[str, Any]:
    path = corpus_dir(root, args.corpus) / "evaluations" / slug(args.evaluation_id)
    manifest_path = path / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Evaluation does not exist: {path}")
    manifest = read_json(manifest_path)
    if manifest.get("status") != "preregistered":
        raise ValueError(
            f"Scores require a preregistered evaluation; status is {manifest.get('status')}."
        )
    require_frozen_preregistration(path, manifest)
    hypothesis_id = slug(args.hypothesis)
    snapshots = {item["hypothesis_id"]: item for item in manifest.get("hypothesis_snapshots", [])}
    if hypothesis_id not in snapshots:
        raise ValueError(f'Hypothesis "{hypothesis_id}" was not preregistered for this evaluation.')
    expected_dimension = snapshots[hypothesis_id].get("dimension")
    if args.dimension != expected_dimension:
        raise ValueError(
            f'Dimension "{args.dimension}" does not match preregistered dimension "{expected_dimension}".'
        )
    scores = evaluation_scores(path)
    if any(
        item.get("hypothesis_id") == hypothesis_id and item.get("dimension") == args.dimension
        for item in scores
    ):
        raise ValueError(f'Duplicate score for hypothesis "{hypothesis_id}" and dimension "{args.dimension}".')
    record = {
        "hypothesis_id": hypothesis_id,
        "dimension": args.dimension,
        "model_score": args.model,
        "control_score": args.control,
        "lift": args.model - args.control,
        "notes": required_text(args.notes, "notes"),
        "recorded_at": now(),
    }
    append_jsonl(path / "scores.jsonl", record)
    return record


def validate_score_rows(
    scores: list[dict[str, Any]], snapshots: dict[str, dict[str, Any]]
) -> list[str]:
    errors: list[str] = []
    seen: set[tuple[Any, Any]] = set()
    for index, item in enumerate(scores, start=1):
        hypothesis_id = item.get("hypothesis_id")
        dimension = item.get("dimension")
        pair = (hypothesis_id, dimension)
        if pair in seen:
            errors.append(f"duplicate hypothesis/dimension score at row {index}")
        seen.add(pair)
        if hypothesis_id not in snapshots:
            errors.append(f"score row {index} names an unregistered hypothesis")
        elif dimension != snapshots[hypothesis_id].get("dimension"):
            errors.append(f"score row {index} dimension differs from its snapshot")
        model = item.get("model_score")
        control = item.get("control_score")
        if type(model) is not int or not 0 <= model <= 4:
            errors.append(f"score row {index} model_score is outside 0..4")
        if type(control) is not int or not 0 <= control <= 4:
            errors.append(f"score row {index} control_score is outside 0..4")
        if type(model) is int and type(control) is int and item.get("lift") != model - control:
            errors.append(f"score row {index} lift arithmetic is invalid")
    return errors


def complete_evaluation(root: Path, corpus: str, evaluation_id: str, independent: bool) -> dict[str, Any]:
    path = corpus_dir(root, corpus) / "evaluations" / slug(evaluation_id)
    manifest_path = path / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Evaluation does not exist: {path}")
    manifest = read_json(manifest_path)
    if manifest.get("status") != "preregistered":
        raise ValueError(
            f"Only preregistered evaluations can be completed; status is {manifest.get('status')}."
        )
    preregistration = require_frozen_preregistration(path, manifest)
    required_paths = (path / "preregistration.md",) + tuple(path / name for name in EVALUATION_ARTIFACTS)
    missing = [item.name for item in required_paths if not item.exists()]
    if missing:
        raise ValueError(f"Missing evaluation artifacts: {', '.join(missing)}")
    if len(preregistration.strip()) < 100:
        raise ValueError("Preregistration must be nontrivial and nonempty.")
    if re.search(r"\bREQUIRED\b", preregistration):
        raise ValueError("Preregistration still contains REQUIRED markers.")
    missing_frozen = preregistration_frozen_errors(preregistration, manifest)
    if missing_frozen:
        raise ValueError(
            "Preregistration changed frozen evaluation details: " + ", ".join(missing_frozen)
        )
    scores = evaluation_scores(path)
    snapshots = {
        item["hypothesis_id"]: item for item in manifest.get("hypothesis_snapshots", [])
    }
    score_errors = validate_score_rows(scores, snapshots)
    if score_errors:
        raise ValueError("Invalid evaluation scores: " + "; ".join(score_errors))
    scored = {item.get("hypothesis_id") for item in scores}
    if scored != set(snapshots):
        missing_scores = sorted(set(snapshots) - scored)
        extras = sorted(scored - set(snapshots))
        details = []
        if missing_scores:
            details.append("missing: " + ", ".join(missing_scores))
        if extras:
            details.append("unexpected: " + ", ".join(extras))
        raise ValueError("Exactly one score is required for every preregistered hypothesis (" + "; ".join(details) + ").")
    for artifact in required_paths:
        if len(artifact.read_text(encoding="utf-8").strip()) < 40:
            raise ValueError(f"Evaluation artifact is empty or trivial: {artifact.name}")
    manifest["status"] = "complete"
    manifest["independent_workers"] = independent
    manifest["completed_at"] = now()
    manifest["artifact_sha256"] = {
        name: sha256_file(path / name) for name in EVALUATION_ARTIFACTS
    }
    manifest["scores_sha256"] = sha256_file(path / "scores.jsonl")
    write_json(manifest_path, manifest)
    return manifest


def invalidate_evaluation(root: Path, corpus: str, evaluation_id: str, reason: str) -> dict[str, Any]:
    path = corpus_dir(root, corpus) / "evaluations" / slug(evaluation_id)
    manifest_path = path / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Evaluation does not exist: {path}")
    manifest = read_json(manifest_path)
    if manifest.get("status") not in {"planned", "preregistered", "complete"}:
        raise ValueError(
            "Only planned, preregistered, or complete evaluations can be invalidated; "
            f"status is {manifest.get('status')}."
        )
    manifest["status"] = "invalidated"
    manifest["invalidated_at"] = now()
    manifest["invalidation_reason"] = required_text(reason, "invalidation reason")
    write_json(manifest_path, manifest)
    return manifest


def status(root: Path, corpus: str | None) -> dict[str, Any]:
    initialize(root)
    identifiers = [slug(corpus)] if corpus else sorted(
        item.name for item in (root / "corpora").iterdir() if item.is_dir()
    )
    reports: list[dict[str, Any]] = []
    for identifier in identifiers:
        path = corpus_dir(root, identifier)
        manifest = read_json(path / "manifest.json")
        current = hypotheses(path)
        reports.append({
            "corpus_id": identifier,
            "subject": manifest["subject"],
            "split_frozen": bool(manifest.get("split_frozen_at")),
            "discovery_works": len({
                item["canonical_work_id"] for item in manifest["sources"] if item["split"] == "discovery"
            }),
            "holdout_works": len({
                item["canonical_work_id"] for item in manifest["sources"] if item["split"] == "holdout"
            }),
            "observations": len(observations(path)),
            "hypotheses_by_status": {
                state: sum(item["status"] == state for item in current)
                for state in ("candidate", "supported", "validated", "retired")
            },
            "completed_evaluations": len(completed_evaluations(path)),
        })
    return {"home": str(root), "corpora": reports}


def validate_corpus(directory: Path) -> list[str]:
    errors: list[str] = []
    prefix = directory.name
    try:
        manifest = read_json(directory / "manifest.json")
    except (OSError, ValueError, json.JSONDecodeError) as error:
        return [f"{prefix}: invalid corpus manifest: {error}"]
    sources = manifest.get("sources")
    if not isinstance(sources, list):
        return [f"{prefix}: sources must be a list"]
    required_source_fields = {
        "source_id", "canonical_work_id", "title", "locator", "content_hash",
        "completeness", "access_basis", "access_quality", "topic", "kind", "split", "added_at",
    }
    for field in ("source_id", "canonical_work_id", "locator", "content_hash"):
        values = [item.get(field) for item in sources if isinstance(item, dict)]
        duplicates = sorted({str(value) for value in values if value is not None and values.count(value) > 1})
        if duplicates:
            errors.append(f"{prefix}: duplicate source {field}: {', '.join(duplicates)}")
    source_by_id: dict[str, dict[str, Any]] = {}
    for index, source in enumerate(sources, start=1):
        if not isinstance(source, dict):
            errors.append(f"{prefix}: source row {index} is not an object")
            continue
        missing = sorted(required_source_fields - set(source))
        if missing:
            errors.append(f"{prefix}: source {index} missing fields: {', '.join(missing)}")
        if source.get("completeness") not in COMPLETENESS:
            errors.append(f"{prefix}: source {index} has invalid completeness")
        if source.get("split") not in {"discovery", "holdout"}:
            errors.append(f"{prefix}: source {index} has invalid split")
        for field in required_source_fields - {"completeness", "split"}:
            if not isinstance(source.get(field), str) or not source.get(field, "").strip():
                errors.append(f"{prefix}: source {index} has empty or invalid {field}")
        if isinstance(source.get("source_id"), str):
            source_by_id[source["source_id"]] = source
    if manifest.get("split_frozen_at"):
        discovery_works = {
            item.get("canonical_work_id") for item in sources if item.get("split") == "discovery"
        }
        holdout_works = {
            item.get("canonical_work_id") for item in sources if item.get("split") == "holdout"
        }
        if len(discovery_works) < 3:
            errors.append(f"{prefix}: frozen split has fewer than three discovery canonical works")
        if len(holdout_works) < 2:
            errors.append(f"{prefix}: frozen split has fewer than two holdout canonical works")
    try:
        obs = observations(directory)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        errors.append(f"{prefix}: {error}")
        obs = []
    obs_by_id: dict[str, dict[str, Any]] = {}
    for index, item in enumerate(obs, start=1):
        observation_id = item.get("observation_id")
        if not isinstance(observation_id, str) or not observation_id:
            errors.append(f"{prefix}: observation row {index} has invalid ID")
        elif observation_id in obs_by_id:
            errors.append(f"{prefix}: duplicate observation ID {observation_id}")
        else:
            obs_by_id[observation_id] = item
        source = source_by_id.get(item.get("source_id"))
        if not source:
            errors.append(f"{prefix}: observation {observation_id} has unknown source")
        elif source.get("split") != "discovery":
            errors.append(f"{prefix}: holdout observation leaked into discovery ledger")
        if item.get("polarity") not in POLARITIES:
            errors.append(f"{prefix}: observation {observation_id} has invalid polarity")
        if item.get("dimension") not in DIMENSIONS:
            errors.append(f"{prefix}: observation {observation_id} has invalid dimension")
        if item.get("confidence") not in {"low", "medium", "high"}:
            errors.append(f"{prefix}: observation {observation_id} has invalid confidence")
    if obs and not manifest.get("split_frozen_at"):
        errors.append(f"{prefix}: observations exist before the corpus split was frozen")
    try:
        current = hypotheses(directory)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        errors.append(f"{prefix}: invalid hypotheses: {error}")
        current = []
    current_by_id: dict[str, dict[str, Any]] = {}
    for item in current:
        identifier = item.get("hypothesis_id")
        if not isinstance(identifier, str) or not identifier:
            errors.append(f"{prefix}: hypothesis has invalid ID")
            continue
        if identifier in current_by_id:
            errors.append(f"{prefix}: duplicate current hypothesis {identifier}")
        current_by_id[identifier] = item
        support = item.get("support_observation_ids", [])
        counter = item.get("counter_observation_ids", [])
        if not isinstance(support, list) or not isinstance(counter, list):
            errors.append(f"{prefix}: hypothesis {identifier} evidence references must be lists")
            continue
        if set(support) & set(counter):
            errors.append(f"{prefix}: hypothesis {identifier} support/counter sets overlap")
        if len(support) != len(set(support)) or len(counter) != len(set(counter)):
            errors.append(f"{prefix}: hypothesis {identifier} has duplicate evidence references")
        for ref in support:
            if ref not in obs_by_id:
                errors.append(f"{prefix}: hypothesis {identifier} has unknown support observation {ref}")
            elif obs_by_id[ref].get("polarity") != "support":
                errors.append(f"{prefix}: hypothesis {identifier} uses a counterexample as support")
        for ref in counter:
            if ref not in obs_by_id:
                errors.append(f"{prefix}: hypothesis {identifier} has unknown counter observation {ref}")
            elif obs_by_id[ref].get("polarity") != "counterexample":
                errors.append(f"{prefix}: hypothesis {identifier} uses support as a counterexample")
        if not support:
            errors.append(f"{prefix}: hypothesis {identifier} lacks required support")
        canonical_support = {
            source_by_id[obs_by_id[ref]["source_id"]]["canonical_work_id"]
            for ref in support
            if ref in obs_by_id and obs_by_id[ref].get("source_id") in source_by_id
        }
        if item.get("status") in {"supported", "validated"} and (
            len(support) < 3 or len(canonical_support) < 3
        ):
            errors.append(f"{prefix}: hypothesis {identifier} fails the three-canonical-work evidence gate")
        if item.get("status") not in HYPOTHESIS_STATUSES:
            errors.append(f"{prefix}: hypothesis {identifier} has invalid status")
        if item.get("status") == "retired" and (
            not isinstance(item.get("retirement_reason"), str)
            or not item.get("retirement_reason", "").strip()
        ):
            errors.append(f"{prefix}: retired hypothesis {identifier} lacks a retirement reason")
        if item.get("dimension") not in DIMENSIONS:
            errors.append(f"{prefix}: hypothesis {identifier} has invalid dimension")
        if item.get("content_sha256") != hypothesis_content_hash(item):
            errors.append(f"{prefix}: hypothesis {identifier} content hash mismatch")
        if type(item.get("revision")) is not int or item.get("revision", 0) < 1:
            errors.append(f"{prefix}: hypothesis {identifier} has invalid revision")
        for timestamp_field in ("created_at", "updated_at"):
            if not isinstance(item.get(timestamp_field), str) or not item.get(timestamp_field):
                errors.append(f"{prefix}: hypothesis {identifier} has invalid {timestamp_field}")
    history_path = directory / "models" / "hypothesis-history.jsonl"
    try:
        history = read_jsonl(history_path, "hypothesis history")
    except (OSError, ValueError, json.JSONDecodeError) as error:
        errors.append(f"{prefix}: {error}")
        history = []
    history_by_id: dict[str, list[dict[str, Any]]] = {}
    for index, item in enumerate(history, start=1):
        identifier = item.get("hypothesis_id")
        history_by_id.setdefault(str(identifier), []).append(item)
        if item.get("content_sha256") != hypothesis_content_hash(item):
            errors.append(f"{prefix}: hypothesis history row {index} content hash mismatch")
        if item.get("status") == "retired" and (
            not isinstance(item.get("retirement_reason"), str)
            or not item.get("retirement_reason", "").strip()
        ):
            errors.append(f"{prefix}: retired hypothesis history row {index} lacks a retirement reason")
    for identifier, versions in history_by_id.items():
        revisions = [item.get("revision") for item in versions]
        if revisions != list(range(1, len(versions) + 1)):
            errors.append(f"{prefix}: hypothesis {identifier} history revisions are not contiguous")
        retired_at = next((index for index, item in enumerate(versions) if item.get("status") == "retired"), None)
        if retired_at is not None and any(item.get("status") != "retired" for item in versions[retired_at + 1:]):
            errors.append(f"{prefix}: retired hypothesis {identifier} was revived")
        if identifier in current_by_id and versions and versions[-1] != current_by_id[identifier]:
            errors.append(f"{prefix}: current hypothesis {identifier} differs from history tip")
    for identifier in current_by_id:
        if identifier not in history_by_id:
            errors.append(f"{prefix}: current hypothesis {identifier} has no version history")
    evaluation_manifests: list[tuple[Path, dict[str, Any]]] = []
    for evaluation_dir in sorted((directory / "evaluations").glob("*")):
        if not evaluation_dir.is_dir():
            continue
        manifest_path = evaluation_dir / "manifest.json"
        try:
            evaluation = read_json(manifest_path)
        except (OSError, ValueError, json.JSONDecodeError) as error:
            errors.append(f"{prefix}: invalid evaluation {evaluation_dir.name}: {error}")
            continue
        evaluation_manifests.append((evaluation_dir, evaluation))
        evaluation_id = evaluation.get("evaluation_id", evaluation_dir.name)
        source = source_by_id.get(evaluation.get("holdout_source_id"))
        if not source or source.get("split") != "holdout":
            errors.append(f"{prefix}: evaluation {evaluation_id} has invalid holdout source")
        elif source.get("canonical_work_id") != evaluation.get("holdout_canonical_work_id"):
            errors.append(f"{prefix}: evaluation {evaluation_id} holdout canonical work mismatch")
        evaluation_status = evaluation.get("status")
        if evaluation_status not in {"planned", "preregistered", "complete", "invalidated"}:
            errors.append(f"{prefix}: evaluation {evaluation_id} has invalid status")
        minimum_lift = evaluation.get("minimum_lift")
        if type(minimum_lift) is not int or not 1 <= minimum_lift <= 4:
            errors.append(f"{prefix}: evaluation {evaluation_id} has invalid minimum_lift")
        snapshot_list = evaluation.get("hypothesis_snapshots", [])
        if not isinstance(snapshot_list, list) or not snapshot_list:
            errors.append(f"{prefix}: evaluation {evaluation_id} has no snapshots")
            snapshot_list = []
        snapshots: dict[str, dict[str, Any]] = {}
        for snapshot in snapshot_list:
            if not isinstance(snapshot, dict):
                errors.append(f"{prefix}: evaluation {evaluation_id} has malformed snapshot")
                continue
            hypothesis_id = snapshot.get("hypothesis_id")
            if hypothesis_id in snapshots:
                errors.append(f"{prefix}: evaluation {evaluation_id} has duplicate snapshot {hypothesis_id}")
            snapshots[hypothesis_id] = snapshot
            required_snapshot = {"hypothesis_id", "revision", "content_sha256", "dimension", "mechanism", "scope"}
            if not required_snapshot <= set(snapshot):
                errors.append(f"{prefix}: evaluation {evaluation_id} snapshot {hypothesis_id} is incomplete")
            recorded_versions = history_by_id.get(str(hypothesis_id), [])
            recorded = next(
                (item for item in recorded_versions if item.get("revision") == snapshot.get("revision")),
                None,
            )
            if recorded is None:
                errors.append(
                    f"{prefix}: evaluation {evaluation_id} snapshot {hypothesis_id} has no matching history revision"
                )
            else:
                for field in ("content_sha256", "dimension", "mechanism", "scope"):
                    if snapshot.get(field) != recorded.get(field):
                        errors.append(
                            f"{prefix}: evaluation {evaluation_id} snapshot {hypothesis_id} has mismatched {field}"
                        )
        if evaluation.get("hypothesis_ids") != list(snapshots):
            errors.append(f"{prefix}: evaluation {evaluation_id} hypothesis IDs differ from snapshots")
        try:
            scores = evaluation_scores(evaluation_dir)
        except (OSError, ValueError, json.JSONDecodeError) as error:
            errors.append(f"{prefix}: evaluation {evaluation_id}: {error}")
            scores = []
        errors.extend(
            f"{prefix}: evaluation {evaluation_id}: {message}"
            for message in validate_score_rows(scores, snapshots)
        )
        if evaluation_status == "planned" and scores:
            errors.append(f"{prefix}: planned evaluation {evaluation_id} has scores before preregistration")
        had_frozen_preregistration = evaluation_status in {"preregistered", "complete"} or (
            evaluation_status == "invalidated"
            and bool(evaluation.get("preregistered_at") or evaluation.get("preregistration_sha256"))
        )
        if had_frozen_preregistration:
            if not isinstance(evaluation.get("preregistered_at"), str) or not evaluation.get("preregistered_at"):
                errors.append(f"{prefix}: evaluation {evaluation_id} lacks preregistered_at")
            prereg = evaluation_dir / "preregistration.md"
            expected_prereg_hash = evaluation.get("preregistration_sha256")
            if (
                not isinstance(expected_prereg_hash, str)
                or not expected_prereg_hash
                or not prereg.exists()
                or sha256_file(prereg) != expected_prereg_hash
            ):
                errors.append(f"{prefix}: evaluation {evaluation_id} preregistration hash mismatch")
            elif evaluation_status == "preregistered":
                preregistration = prereg.read_text(encoding="utf-8")
                if len(preregistration.strip()) < 100:
                    errors.append(f"{prefix}: evaluation {evaluation_id} preregistration is trivial or empty")
                if re.search(r"\bREQUIRED\b", preregistration):
                    errors.append(f"{prefix}: evaluation {evaluation_id} preregistration has REQUIRED markers")
        if evaluation.get("status") == "complete":
            if evaluation.get("independent_workers") not in {True, False}:
                errors.append(f"{prefix}: evaluation {evaluation_id} lacks independent worker declaration")
            if {item.get("hypothesis_id") for item in scores} != set(snapshots) or len(scores) != len(snapshots):
                errors.append(f"{prefix}: evaluation {evaluation_id} lacks exactly one score per snapshot")
            errors.extend(
                f"{prefix}: evaluation {evaluation_id}: {message}"
                for message in artifact_integrity_errors(evaluation_dir, evaluation)
            )
            prereg = evaluation_dir / "preregistration.md"
            if prereg.exists():
                preregistration = prereg.read_text(encoding="utf-8")
                if len(preregistration.strip()) < 100:
                    errors.append(f"{prefix}: evaluation {evaluation_id} preregistration is trivial or empty")
                if re.search(r"\bREQUIRED\b", preregistration):
                    errors.append(f"{prefix}: evaluation {evaluation_id} preregistration has REQUIRED markers")
        if evaluation.get("status") == "invalidated" and evaluation.get("completed_at"):
            errors.extend(
                f"{prefix}: evaluation {evaluation_id}: {message}"
                for message in artifact_integrity_errors(evaluation_dir, evaluation)
            )
        if evaluation.get("status") == "planned":
            prereg = evaluation_dir / "preregistration.md"
            if not prereg.exists():
                errors.append(f"{prefix}: evaluation {evaluation_id} lacks preregistration")
        prereg = evaluation_dir / "preregistration.md"
        if prereg.exists():
            missing_frozen = preregistration_frozen_errors(
                prereg.read_text(encoding="utf-8"), evaluation
            )
            if missing_frozen:
                errors.append(
                    f"{prefix}: evaluation {evaluation_id} preregistration changed frozen details"
                )
    for identifier, item in current_by_id.items():
        if item.get("status") == "validated":
            referenced = item.get("evaluation_ids", [])
            qualifying = qualifying_evaluations(directory, item, referenced)
            if len(set(qualifying.values())) < 2:
                errors.append(
                    f"{prefix}: validated hypothesis {identifier} lacks qualifying tests on two canonical holdout works"
                )
    return errors


def validate(root: Path) -> dict[str, Any]:
    errors: list[str] = []
    try:
        initialize(root)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        return {"valid": False, "errors": [str(error)], "home": str(root)}
    for directory in sorted(item for item in (root / "corpora").iterdir() if item.is_dir()):
        try:
            errors.extend(validate_corpus(directory))
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
            errors.append(f"{directory.name}: unexpected validation error: {error}")
    return {"valid": not errors, "errors": errors, "home": str(root)}


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--home", type=Path, help="Override the Narrative Structure Coach home.")
    result.add_argument("--json", action="store_true", help="Accepted for compatibility; output is always JSON.")
    sub = result.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    new_corpus = sub.add_parser("new-corpus")
    new_corpus.add_argument("corpus")
    new_corpus.add_argument("--subject", required=True)
    new_corpus.add_argument("--description")
    source = sub.add_parser("add-source")
    source.add_argument("corpus")
    source.add_argument("source_id")
    source.add_argument("--canonical-work-id", required=True)
    source.add_argument("--title", required=True)
    source.add_argument("--locator", required=True)
    source.add_argument("--content-hash", required=True)
    source.add_argument("--completeness", choices=sorted(COMPLETENESS), required=True)
    source.add_argument("--access-basis", required=True)
    source.add_argument("--access-quality", required=True)
    source.add_argument("--topic", required=True)
    source.add_argument("--length")
    source.add_argument("--edition")
    source.add_argument("--translation")
    source.add_argument("--kind", required=True)
    source.add_argument("--split", choices=("discovery", "holdout"), required=True)
    source.add_argument("--published")
    freeze = sub.add_parser("freeze-split")
    freeze.add_argument("corpus")
    observe = sub.add_parser("observe")
    observe.add_argument("corpus")
    observe.add_argument("source_id")
    observe.add_argument("--dimension", choices=sorted(DIMENSIONS), required=True)
    observe.add_argument("--claim", required=True)
    observe.add_argument("--anchor", required=True)
    observe.add_argument("--polarity", choices=sorted(POLARITIES), default="support")
    observe.add_argument("--confidence", choices=("low", "medium", "high"), default="medium")
    hypothesis = sub.add_parser("hypothesis")
    hypothesis.add_argument("corpus")
    hypothesis.add_argument("hypothesis_id")
    hypothesis.add_argument("--dimension", choices=sorted(DIMENSIONS), required=True)
    hypothesis.add_argument("--mechanism", required=True)
    hypothesis.add_argument("--scope", required=True)
    hypothesis.add_argument("--support", action="append")
    hypothesis.add_argument("--counter", action="append")
    hypothesis.add_argument("--evaluation", action="append")
    hypothesis.add_argument("--confidence", choices=("low", "medium", "high"), required=True)
    hypothesis.add_argument("--status", choices=sorted(HYPOTHESIS_STATUSES), required=True)
    hypothesis.add_argument("--retirement-reason")
    hypothesis.add_argument("--falsifier", required=True)
    hypothesis.add_argument("--genericity-check", required=True)
    evaluation = sub.add_parser("new-evaluation")
    evaluation.add_argument("corpus")
    evaluation.add_argument("evaluation_id")
    evaluation.add_argument("--source", required=True)
    evaluation.add_argument("--mode", choices=("reconstruction", "discrimination", "diagnostic-transfer", "ablation"), required=True)
    evaluation.add_argument("--hypothesis", action="append", default=[])
    evaluation.add_argument("--minimum-lift", type=int, choices=range(1, 5), default=1)
    freeze_evaluation_parser = sub.add_parser("freeze-evaluation")
    freeze_evaluation_parser.add_argument("corpus")
    freeze_evaluation_parser.add_argument("evaluation_id")
    score = sub.add_parser("score")
    score.add_argument("corpus")
    score.add_argument("evaluation_id")
    score.add_argument("--hypothesis", required=True)
    score.add_argument("--dimension", choices=sorted(DIMENSIONS), required=True)
    score.add_argument("--model", type=int, choices=range(5), required=True)
    score.add_argument("--control", type=int, choices=range(5), required=True)
    score.add_argument("--notes", required=True)
    complete = sub.add_parser("complete-evaluation")
    complete.add_argument("corpus")
    complete.add_argument("evaluation_id")
    complete.add_argument("--independent", action=argparse.BooleanOptionalAction, required=True)
    invalidate = sub.add_parser("invalidate-evaluation")
    invalidate.add_argument("corpus")
    invalidate.add_argument("evaluation_id")
    invalidate.add_argument("--reason", required=True)
    status_parser = sub.add_parser("status")
    status_parser.add_argument("--corpus")
    sub.add_parser("validate")
    return result


def main() -> int:
    args = parser().parse_args()
    root = args.home.expanduser().resolve() if args.home else home()
    try:
        mutation_context = (
            corpus_lock(root, args.corpus)
            if args.command in MUTATING_CORPUS_COMMANDS
            else nullcontext()
        )
        with mutation_context:
            output = dispatch(args, root)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
        print(json.dumps({"error": str(error), "command": args.command}), file=sys.stderr)
        return 1
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


def dispatch(args: argparse.Namespace, root: Path) -> dict[str, Any]:
    """Dispatch one command; callers hold the corpus mutation lock when required."""
    if args.command == "init":
        output = initialize(root)
    elif args.command == "new-corpus":
        initialize(root)
        output = create_corpus(root, args.corpus, args.subject, args.description)
    elif args.command == "add-source":
        output = add_source(args, root)
    elif args.command == "freeze-split":
        output = freeze_split(root, args.corpus)
    elif args.command == "observe":
        output = add_observation(root, args.corpus, args.source_id, args.dimension, args.claim, args.anchor, args.polarity, args.confidence)
    elif args.command == "hypothesis":
        output = upsert_hypothesis(args, root)
    elif args.command == "new-evaluation":
        output = create_evaluation(args, root)
    elif args.command == "freeze-evaluation":
        output = freeze_evaluation(root, args.corpus, args.evaluation_id)
    elif args.command == "score":
        output = record_score(args, root)
    elif args.command == "complete-evaluation":
        output = complete_evaluation(root, args.corpus, args.evaluation_id, args.independent)
    elif args.command == "invalidate-evaluation":
        output = invalidate_evaluation(root, args.corpus, args.evaluation_id, args.reason)
    elif args.command == "status":
        output = status(root, args.corpus)
    elif args.command == "validate":
        output = validate(root)
        if not output["valid"]:
            print(json.dumps(output, indent=2), file=sys.stderr)
            raise SystemExit(1)
    else:
        raise AssertionError(args.command)
    return output


if __name__ == "__main__":
    raise SystemExit(main())
