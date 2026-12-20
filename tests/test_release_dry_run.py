"""Tests for the local release dry-run helper."""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "bin" / "release-dry-run"


class ReleaseDryRunTests(unittest.TestCase):
    def run_helper(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(HELPER), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_valid_staging_dry_run_prints_plan_without_deploying(self) -> None:
        result = self.run_helper(
            "--environment", "staging", "--ref", "HEAD", "--gate3-approved", "--repo", str(ROOT)
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Dry-run release plan", result.stdout)
        self.assertIn("No deployment", result.stdout)
        self.assertNotIn("Deployment complete", result.stdout)

    def test_missing_gate3_approval_fails(self) -> None:
        result = self.run_helper("--environment", "production", "--ref", "HEAD")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Gate 3 approval is required", result.stderr)

    def test_blank_ref_fails(self) -> None:
        result = self.run_helper(
            "--environment", "staging", "--ref", " ", "--gate3-approved", "--repo", str(ROOT)
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ref must not be blank", result.stderr)

    def test_invalid_environment_fails(self) -> None:
        result = self.run_helper(
            "--environment", "development", "--ref", "HEAD", "--gate3-approved"
        )
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
