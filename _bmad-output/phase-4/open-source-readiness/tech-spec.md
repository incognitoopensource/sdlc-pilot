# Phase 4 open-source readiness — technical spec

## Story

As the pilot maintainer, I want the repository to include safe, accurate open-source
community and release-readiness documents, so the pilot can be published later without
missing governance or release guidance.

## Acceptance criteria

- **AC-01** `LICENSE` exists with a clear license; the selected license is recorded in
  `README.md`. Pending license selection, the story must not invent a license without the
  maintainer's decision.
- **AC-02** `README.md` accurately describes the completed Phase 3 pilot and the current
  Phase 4 status, without claiming the repository is public or production-ready.
- **AC-03** `CONTRIBUTING.md` documents the branch/PR workflow, human gates, verification
  commands, and the fact that secrets must not be committed.
- **AC-04** `SECURITY.md` documents private vulnerability reporting guidance without
  inventing a security contact address; contributors are told to use GitHub's private
  vulnerability reporting or contact the maintainer privately.
- **AC-05** `CODE_OF_CONDUCT.md` uses a concise contributor covenant-compatible policy and
  states how concerns are reported privately.
- **AC-06** `CHANGELOG.md` starts with an unreleased entry and records the current
  `toolchain-status` and CI-hardening work.
- **AC-07** `docs/release-and-rollback.md` documents a manual, gated release/rollback
  checklist, explicitly saying no production deployment is configured yet.
- **AC-08** `tests/test_open_source_readiness.py` verifies the required files and key safety
  statements. Existing tests, ruff, and mypy remain green.

## Constraints

- Keep everything non-secret; never include real contact values, credentials, or production
  details.
- Do not change repository visibility, branch protection, workflows, or application behavior.
- Stop at Gate 2. No release or deployment is performed.
