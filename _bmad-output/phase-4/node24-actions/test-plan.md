# Phase 4 Node.js 24 action pin update — test plan

1. Verify upstream action tags resolve to the documented full SHAs and `action.yml` uses
   `node24`.
2. Run `python3 -m unittest discover -v`, `ruff check toolchain_status tests`, and
   `mypy toolchain_status tests`.
3. Parse both workflow YAML files; confirm all actions remain full-SHA pinned and the
   workflows remain manual/dry-run only with `contents: read`.
4. Run the manual staging dry-run workflow after merge/PR CI as safe evidence (no
   deployment).
5. Record evidence on the PR and stop at Gate 2.
