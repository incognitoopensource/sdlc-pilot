"""Checks that the pilot has the required open-source readiness documents."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "LICENSE",
    "README.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "docs/release-and-rollback.md",
)


class OpenSourceReadinessTests(unittest.TestCase):
    def test_required_documents_exist(self) -> None:
        for relative in REQUIRED_FILES:
            path = ROOT / relative
            self.assertTrue(path.is_file(), f"missing readiness document: {relative}")
            self.assertTrue(path.read_text(encoding="utf-8").strip(), relative)

    def test_readme_documents_license_status_and_safety_boundary(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        lowered = readme.lower()
        self.assertIn("MIT", readme)
        self.assertIn("non-production", lowered)
        self.assertTrue("public" in lowered or "private" in lowered)
        self.assertIn("No production credentials", readme)

    def test_security_and_release_docs_include_private_reporting_and_gates(self) -> None:
        security = (ROOT / "SECURITY.md").read_text(encoding="utf-8").lower()
        release = (ROOT / "docs" / "release-and-rollback.md").read_text(encoding="utf-8")
        self.assertIn("private", security)
        self.assertIn("vulnerability", security)
        self.assertIn("Gate 2", release)
        self.assertIn("Gate 3", release)
        self.assertIn("No release", release)

    def test_contributing_and_changelog_are_consistent(self) -> None:
        contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        for command in (
            "python3 -m unittest discover -v",
            "ruff check toolchain_status tests",
            "mypy toolchain_status tests",
        ):
            self.assertIn(command, contributing)
        self.assertIn("Unreleased", changelog)
        self.assertIn("toolchain-status", changelog)


if __name__ == "__main__":
    unittest.main()
