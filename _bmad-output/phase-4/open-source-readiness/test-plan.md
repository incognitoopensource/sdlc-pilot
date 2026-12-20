# Phase 4 open-source readiness — test plan

1. Run `python3 -m unittest discover -v` and confirm the new readiness tests pass with the
   existing tests.
2. Run `ruff check toolchain_status tests` and `mypy toolchain_status tests`.
3. Verify every required document exists and contains the required safety/gate language.
4. Confirm no secrets, production values, visibility changes, or deployment actions were
   introduced.
5. Record evidence on the PR and stop at Gate 2.
