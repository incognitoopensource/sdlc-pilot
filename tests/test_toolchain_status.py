"""Unit tests for the ``toolchain-status`` CLI.

Standard-library ``unittest`` only. All tests are local and read-only.
"""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from toolchain_status.cli import load_fixture, run

HAPPY_TOOLS = [
    {"name": "python", "version": "3.12.1", "status": "ok"},
    {"name": "git", "version": "2.43.0", "status": "ok"},
    {"name": "ruff", "version": "0.5.0", "status": "warn"},
    {"name": "docker", "version": "27.1.1", "status": "error"},
]


class CliTestCase(unittest.TestCase):
    """Tests for the read-only CLI behaviour using temporary fixtures."""

    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)

    def _fixture_path(self) -> Path:
        return Path(self._tmpdir.name) / "toolchain.json"

    def _write_fixture(self, data: object) -> Path:
        path = self._fixture_path()
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def _capture_run(self, fixture_path: Path) -> tuple[int, str, str]:
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            exit_code = run(fixture_path)
        return exit_code, stdout.getvalue(), stderr.getvalue()

    def test_happy_path(self) -> None:
        fixture = self._write_fixture(HAPPY_TOOLS)

        exit_code, stdout, stderr = self._capture_run(fixture)

        self.assertEqual(exit_code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("Total tools: 4", stdout)
        self.assertIn("ok: 2", stdout)
        self.assertIn("warn: 1", stdout)
        self.assertIn("error: 1", stdout)
        self.assertIn("python", stdout)
        self.assertIn("3.12.1", stdout)
        self.assertIn("docker", stdout)

    def test_load_fixture_returns_list(self) -> None:
        fixture = self._write_fixture(HAPPY_TOOLS)

        tools = load_fixture(fixture)

        self.assertEqual(tools, HAPPY_TOOLS)

    def test_empty_fixture(self) -> None:
        fixture = self._write_fixture([])

        exit_code, stdout, stderr = self._capture_run(fixture)

        self.assertEqual(exit_code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("Total tools: 0", stdout)
        self.assertIn("ok: 0", stdout)
        self.assertIn("warn: 0", stdout)
        self.assertIn("error: 0", stdout)
        self.assertNotIn("Tools:", stdout)

    def test_missing_fixture_file(self) -> None:
        missing = self._fixture_path()  # never created

        exit_code, stdout, stderr = self._capture_run(missing)

        self.assertNotEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertIn("fixture not found", stderr)

    def test_malformed_json(self) -> None:
        fixture = self._fixture_path()
        fixture.write_text("{ this is not valid json", encoding="utf-8")

        exit_code, stdout, stderr = self._capture_run(fixture)

        self.assertNotEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertIn("invalid fixture JSON", stderr)

    def test_json_that_is_not_a_list(self) -> None:
        fixture = self._write_fixture({"name": "python"})

        exit_code, stdout, stderr = self._capture_run(fixture)

        self.assertNotEqual(exit_code, 0)
        self.assertEqual(stdout, "")
        self.assertIn("invalid fixture JSON", stderr)

    def test_no_file_writes(self) -> None:
        fixture = self._write_fixture(HAPPY_TOOLS)
        before = sorted(p.name for p in Path(self._tmpdir.name).iterdir())

        exit_code, _, _ = self._capture_run(fixture)
        after = sorted(p.name for p in Path(self._tmpdir.name).iterdir())

        self.assertEqual(exit_code, 0)
        self.assertEqual(before, after)

    def test_no_network_access(self) -> None:
        fixture = self._write_fixture(HAPPY_TOOLS)

        with mock.patch("socket.socket", side_effect=AssertionError("socket opened")), mock.patch(
            "urllib.request.urlopen", side_effect=AssertionError("url fetched")
        ):
            exit_code, stdout, _ = self._capture_run(fixture)

        self.assertEqual(exit_code, 0)
        self.assertIn("Total tools: 4", stdout)

    def test_reads_only_fixture(self) -> None:
        fixture = self._write_fixture(HAPPY_TOOLS)
        read_paths: list[Path] = []
        real_read_text = Path.read_text

        def recording_read_text(
            self: Path,
            encoding: str | None = None,
            errors: str | None = None,
        ) -> str:
            read_paths.append(self)
            return real_read_text(self, encoding=encoding, errors=errors)

        with mock.patch.object(Path, "read_text", recording_read_text):
            exit_code, _, _ = self._capture_run(fixture)

        self.assertEqual(exit_code, 0)
        self.assertEqual(read_paths, [fixture])


class EntryPointTestCase(unittest.TestCase):
    """Verify both documented entry points run against the committed fixture."""

    def setUp(self) -> None:
        self.repo_root = Path(__file__).resolve().parent.parent

    def test_repo_root_wrapper(self) -> None:
        wrapper = self.repo_root / "toolchain-status"

        result = subprocess.run(
            [str(wrapper)],
            cwd=str(self.repo_root),
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Total tools:", result.stdout)

    def test_module_entry_point(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "toolchain_status"],
            cwd=str(self.repo_root),
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Total tools:", result.stdout)


if __name__ == "__main__":
    unittest.main()
