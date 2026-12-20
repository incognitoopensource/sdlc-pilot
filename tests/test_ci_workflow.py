"""Regression checks for the pilot's hardened CI workflow."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"


class CiWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_actions_are_pinned_to_full_commit_shas(self) -> None:
        uses = re.findall(r"^\s*-\s*uses:\s*(\S+)", self.text, flags=re.MULTILINE)
        self.assertTrue(uses)
        for value in uses:
            match = re.fullmatch(r"[^/@]+/[^/@]+@([0-9a-f]{40})", value)
            self.assertIsNotNone(match, f"action is not pinned to a full SHA: {value}")
        self.assertIn(
            "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
            self.text,
        )
        self.assertIn(
            "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0",
            self.text,
        )

    def test_check_tools_and_gitleaks_are_versioned(self) -> None:
        self.assertIn('RUFF_VERSION: "0.17.8"', self.text)
        self.assertIn('MYPY_VERSION: "2.5.0"', self.text)
        self.assertIn("gitleaks/releases/download/v8.30.1/", self.text)
        self.assertIn("sha256sum -c -", self.text)

    def test_workflow_remains_least_privilege_and_has_no_release_or_deploy_steps(self) -> None:
        self.assertIn("permissions:\n  contents: read", self.text)
        lowered = self.text.lower()
        self.assertNotIn("deploy", lowered)
        self.assertNotIn("gh pr merge", lowered)
        self.assertNotIn("git push", lowered)
        self.assertNotIn("publish", lowered)
        self.assertNotRegex(lowered, r"(?m)^\s*release\s*:")


if __name__ == "__main__":
    unittest.main()
