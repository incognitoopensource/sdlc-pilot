"""Checks for the manual, protected release workflow."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "release.yml"


class ReleaseWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_workflow_is_manual_only_and_requires_gate3(self) -> None:
        self.assertIn("workflow_dispatch:", self.text)
        self.assertNotIn("\n  push:", self.text)
        self.assertNotIn("\n  pull_request:", self.text)
        self.assertIn("gate3_approved", self.text)
        self.assertIn("Gate 3 approval is required", self.text)

    def test_workflow_uses_protected_environments_and_pinned_actions(self) -> None:
        for environment in ("environment: staging", "environment: production"):
            self.assertIn(environment, self.text)
        uses = re.findall(r"^\s*-\s*uses:\s*(\S+)", self.text, flags=re.MULTILINE)
        self.assertTrue(uses)
        for value in uses:
            self.assertRegex(value, r"@[0-9a-f]{40}$")

    def test_workflow_is_dry_run_only(self) -> None:
        lowered = self.text.lower()
        self.assertIn("dry-run placeholder", lowered)
        self.assertIn("no deployment was performed", lowered)
        for forbidden in ("kubectl", "terraform apply", "supabase db push", "deploy-command"):
            self.assertNotIn(forbidden, lowered)

    def test_workflow_has_no_write_permissions_for_dry_run(self) -> None:
        self.assertIn("permissions:\n  contents: read", self.text)
        self.assertNotIn("deployments: write", self.text)

    def test_workflow_validates_environment_and_ref(self) -> None:
        self.assertIn("invalid environment", self.text)
        self.assertIn("ref must not be blank", self.text)


if __name__ == "__main__":
    unittest.main()
