from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


sys.dont_write_bytecode = True

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    REPOSITORY_ROOT
    / "agents"
    / "native-apple-design-partner"
    / "scripts"
    / "apple_design_state.py"
)
SPEC = importlib.util.spec_from_file_location("apple_design_state", SCRIPT)
assert SPEC and SPEC.loader
state = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(state)


class AppleDesignStateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.home = Path(self.temporary.name).resolve()
        self.environment = mock.patch.dict(
            os.environ,
            {state.HOME_ENV: str(self.home)},
        )
        self.environment.start()

    def tearDown(self) -> None:
        self.environment.stop()
        self.temporary.cleanup()

    def test_initialize_is_idempotent_and_valid(self) -> None:
        first = state.initialize(self.home)
        second = state.initialize(self.home)

        self.assertTrue(first["created"])
        self.assertEqual(second["created"], [])
        self.assertEqual(second["copied"], [])
        result = state.validate(self.home)
        self.assertTrue(result["valid"], result["errors"])
        self.assertTrue((self.home / "state" / "taste-profile.md").exists())

    def test_project_and_rating_event_round_trip(self) -> None:
        state.initialize(self.home)
        project_args = argparse.Namespace(
            slug="Field Notes",
            title="Field Notes",
            product="A research workspace",
            primary_job="Turn interviews into decisions",
            platforms=["ios", "macos"],
            minimum_os="26",
        )
        project = state.new_project(self.home, project_args)
        self.assertEqual(project["capsule"]["platforms"], ["ios", "macos"])

        payload = {
            "user_response": {
                "verbatim": "B is mine, but carry A's typography.",
                "ratings": {
                    "task_clarity": 4,
                    "native_fit": 5,
                    "ownership": 5,
                    "distinctiveness": 4,
                    "repeatability": 4,
                },
            },
            "interpretation": {
                "hypothesis": "Test spatial structure with editorial type.",
                "scope": "product",
                "confidence": "low",
            },
        }
        event_args = argparse.Namespace(
            project="Field Notes",
            platform="macOS",
            screen="Launch workspace",
            type="rating",
            candidate="B",
            round="territory-scan",
            json_file=None,
            payload=json.dumps(payload),
            stdin=False,
        )
        event = state.append_event(self.home, event_args)

        result = state.validate(self.home)
        self.assertTrue(result["valid"], result["errors"])
        self.assertEqual(result["event_count"], 1)
        self.assertEqual(result["projects"], ["field-notes"])
        self.assertEqual(result["recent_events"][0]["event_id"], event["event_id"])

    def test_rating_requires_candidate_and_known_bounded_scores(self) -> None:
        base = {
            "event_type": "rating",
            "candidate": "A",
            "user_response": {"ratings": {"ownership": 5}},
            "interpretation": {},
        }
        state.validate_event(base)

        missing_candidate = dict(base)
        missing_candidate.pop("candidate")
        with self.assertRaisesRegex(ValueError, "requires a candidate"):
            state.validate_event(missing_candidate)

        unknown = {
            **base,
            "user_response": {"ratings": {"premium": 5}},
        }
        with self.assertRaisesRegex(ValueError, "Unknown rating fields"):
            state.validate_event(unknown)

        out_of_range = {
            **base,
            "user_response": {"ratings": {"ownership": 6}},
        }
        with self.assertRaisesRegex(ValueError, "from 1 to 5"):
            state.validate_event(out_of_range)

    def test_validate_reports_corrupt_ledger(self) -> None:
        state.initialize(self.home)
        ledger = self.home / "evidence" / "feedback.jsonl"
        ledger.write_text('{"event_type": "rating"}\nnot-json\n', encoding="utf-8")

        result = state.validate(self.home)
        self.assertFalse(result["valid"])
        self.assertEqual(len(result["errors"]), 2)

    def test_archive_reset_requires_confirmation_and_is_recoverable(self) -> None:
        state.initialize(self.home)
        marker = self.home / "projects" / "sample" / "capsule.json"
        marker.parent.mkdir(parents=True)
        marker.write_text(
            json.dumps({"project_id": "sample", "platforms": ["ios"]}),
            encoding="utf-8",
        )

        with self.assertRaisesRegex(ValueError, state.AGENT_SLUG):
            state.archive_reset(self.home, "wrong")

        result = state.archive_reset(self.home, state.AGENT_SLUG)
        archive = Path(result["archive"])
        self.assertTrue((archive / "projects" / "sample" / "capsule.json").exists())
        self.assertTrue((self.home / "state" / "taste-profile.md").exists())
        self.assertTrue(state.validate(self.home)["valid"])


if __name__ == "__main__":
    unittest.main()
