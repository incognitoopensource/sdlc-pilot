# Phase 4 hardening story — technical spec

## Story

As the pilot maintainer, I want the CI workflow to use pinned GitHub Actions and Python check
tool versions, so that the required checks are reproducible and supply-chain updates are
explicit.

## Acceptance criteria

- **AC-01** `.github/workflows/ci.yml` pins `actions/checkout` and `actions/setup-python` to
  full commit SHAs, with human-readable version comments.
- **AC-02** The workflow installs explicit, pinned `ruff` and `mypy` versions rather than
  `--upgrade`/unversioned packages; CI still runs unit tests, lint, type check, and the
  checksum-verified gitleaks secret scan.
- **AC-03** Workflow permissions remain least-privilege (`contents: read`) and no secret,
  deployment, merge, or release step is added.
- **AC-04** A short maintainer note documents the pinned actions/tools and the review process
  for updating them.
- **AC-05** Existing unit tests, ruff, mypy, and the workflow syntax remain valid.

## Implementation notes

- Use full 40-character SHAs for third-party actions and retain a version comment.
- Pin `ruff` and `mypy` in the workflow installation command. Keep gitleaks v8.30.1 and its
  existing checksum verification.
- Add `docs/ci-hardening.md` with the pinned mapping and update procedure.
