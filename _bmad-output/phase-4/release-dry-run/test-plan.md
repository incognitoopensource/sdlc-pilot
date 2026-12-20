# Phase 4 release dry-run — test plan

1. Run `python3 -m unittest discover -v`, including helper and workflow tests.
2. Run `ruff check toolchain_status tests` and `mypy toolchain_status tests`.
3. Exercise valid and invalid helper inputs and verify the dry-run plan/exit codes.
4. Parse workflow YAML; verify pinned actions, Gate 3 guard, protected environments, and no
   deployment/publish commands.
5. Record evidence on the PR and stop at Gate 2.
