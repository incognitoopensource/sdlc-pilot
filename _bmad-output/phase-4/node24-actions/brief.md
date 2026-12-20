# Phase 4 Node.js 24 action pin update — brief

## Objective

Update the pinned `actions/checkout` and `actions/setup-python` action SHAs to current
Node.js 24-compatible releases so the dry-run release and CI workflows clear the Node.js 20
deprecation warning.

## Scope

- Update action pins in `.github/workflows/ci.yml` and `.github/workflows/release.yml` to
  reviewed full commit SHAs for current releases.
- Update pinned-version documentation and any tests that assert the old pins.
- Keep permissions, dry-run behavior, and all other workflow behavior unchanged.
- Do not deploy, release, tag, publish, or change repository/environment policy.

## Out of scope

- Changing Python/ruff/mypy versions or application behavior.
- Real deployment or production credentials.
- Changing repository visibility, branch protection, or environment review settings.
