"""toolchain-status: a small, read-only, standard-library CLI.

Reads a local JSON fixture describing the local development toolchain and
prints a concise summary to stdout. No network access, no credential reads,
and no file writes.
"""

from toolchain_status.cli import (
    DEFAULT_FIXTURE_PATH,
    load_fixture,
    main,
    run,
    summarize,
)

__all__ = [
    "DEFAULT_FIXTURE_PATH",
    "load_fixture",
    "main",
    "run",
    "summarize",
]

__version__ = "1.0.0"
