# Changelog

All notable changes to this pilot are recorded here. The project stays unreleased until a
maintainer explicitly approves a release.

## [Unreleased]

- Added the read-only, standard-library `toolchain-status` CLI, fixture, and unit tests
  through the Phase 3 pilot workflow.
- Added CI checks for unit tests, lint, type checking, and checksum-verified secret scanning.
- Hardened the CI workflow by pinning GitHub Actions to reviewed commit SHAs and pinning the
  `ruff` and `mypy` versions.
- Added open-source readiness documentation and verification for the public pilot.
- Added the protected release-workflow design, local and end-to-end release dry-run verification, and Node.js 24 action pins.

## [0.0.0] - 2026-12-20

- Initial private pilot repository and BMad planning setup.
- Added the open-source readiness documentation, verification, and MetaMCP integration pilot notes.
