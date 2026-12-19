"""Core implementation of the ``toolchain-status`` CLI.

The CLI is intentionally small and read-only:

- It reads a single local JSON fixture and writes only to stdout/stderr.
- It performs no network access, reads no credentials, and touches no
  production data.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

# Fixture path relative to the current working directory.
DEFAULT_FIXTURE_PATH = Path("fixtures/toolchain.json")


def load_fixture(path: Path) -> list[dict[str, str]]:
    """Read and parse the fixture file.

    Returns the list of tool entries. Raises :class:`FileNotFoundError` when
    the fixture is missing, :class:`ValueError` when the file is not valid
    JSON, and :class:`TypeError` when the JSON is not a list.
    """
    text = path.read_text(encoding="utf-8")
    data = json.loads(text)
    if not isinstance(data, list):
        raise TypeError("fixture must be a JSON list of tool objects")
    return data


def summarize(tools: Sequence[dict[str, str]]) -> str:
    """Render the summary table for the given tool entries."""
    counts = Counter(tool.get("status", "") for tool in tools)

    lines = ["Toolchain status", "-" * 16, ""]
    lines.append(f"Total tools: {len(tools)}")
    lines.append(f"ok: {counts.get('ok', 0)}")
    lines.append(f"warn: {counts.get('warn', 0)}")
    lines.append(f"error: {counts.get('error', 0)}")

    if tools:
        name_width = max(len(tool.get("name", "")) for tool in tools)
        version_width = max(len(tool.get("version", "")) for tool in tools)
        lines.append("")
        lines.append("Tools:")
        for tool in tools:
            name = tool.get("name", "")
            version = tool.get("version", "")
            status = tool.get("status", "")
            lines.append(f"  {name:<{name_width}}  {version:<{version_width}}  {status}")

    return "\n".join(lines) + "\n"


def run(fixture_path: Path = DEFAULT_FIXTURE_PATH) -> int:
    """Run the CLI against ``fixture_path`` and return the exit code."""
    try:
        tools = load_fixture(fixture_path)
    except FileNotFoundError:
        print(f"error: fixture not found: {fixture_path}", file=sys.stderr)
        return 1
    except (ValueError, TypeError) as exc:
        print(f"error: invalid fixture JSON: {exc}", file=sys.stderr)
        return 1

    sys.stdout.write(summarize(tools))
    return 0


def main() -> int:
    """CLI entry point."""
    return run()
