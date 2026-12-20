# Phase 4 hardening story — test and verification plan

1. Run `python3 -m unittest discover -v`.
2. Run `ruff check toolchain_status tests` and `mypy toolchain_status tests` with the pinned
   versions.
3. Validate `.github/workflows/ci.yml` syntax and confirm the action SHAs resolve to the
   intended releases.
4. Confirm no workflow step can deploy, merge, release, or access secrets.
5. Record the verification evidence on the story/PR and stop at Gate 2.

## Out of scope

No production deploy, release, or GitHub plan/visibility change is part of this verification.
