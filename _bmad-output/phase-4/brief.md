# Phase 4 hardening story — brief

## Objective

Make the existing `sdlc-pilot` CI checks reproducible and supply-chain-aware while preserving
the current read-only `toolchain-status` behavior and the human Gate 2 merge boundary.

## Scope

- Pin the GitHub Actions used by `.github/workflows/ci.yml` to reviewed commit SHAs.
- Pin the Python check tools (`ruff`, `mypy`) to explicit versions.
- Keep least-privilege `contents: read` permissions and the pinned/checksummed gitleaks scan.
- Document how the pinned versions are reviewed and updated.
- Do not change application behavior or weaken any existing check.

## Out of scope

- Production workflow changes, secret changes, releases, and performance testing.
- Enabling branch protection (the private repository currently returns HTTP 403 for the
  GitHub branch protection/rulesets API without GitHub Pro).
