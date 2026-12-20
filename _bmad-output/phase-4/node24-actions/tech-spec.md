# Phase 4 Node.js 24 action pin update — technical spec

## Story

As the pilot maintainer, I want the pinned workflow actions to use Node.js 24-compatible
releases, so the CI and dry-run release workflows remain supported and free of Node.js 20
deprecation warnings.

## Acceptance criteria

- **AC-01** `actions/checkout` is pinned to the reviewed commit SHA for `v7.0.1`
  (`3d3c42e5aac5ba805825da76410c181273ba90b1`) in both workflows, with a version comment.
- **AC-02** `actions/setup-python` is pinned to the reviewed commit SHA for `v7.1.0`
  (`6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`) in both workflows, with a version comment.
- **AC-03** Both actions are verified to use the Node.js 24 runtime (`using: node24`), and
  the pins are documented in `docs/ci-hardening.md`.
- **AC-04** Workflow permissions (`contents: read`), manual-only release behavior,
  dry-run placeholders, and secret handling remain unchanged.
- **AC-05** Existing tests, ruff, mypy, and workflow YAML parsing remain green; tests cover
  the updated pins.
