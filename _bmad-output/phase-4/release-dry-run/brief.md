# Phase 4 release dry-run — brief

## Objective

Harden the merged manual release workflow so the human-gate and dry-run behavior can be
verified safely without running a deployment.

## Scope

- Add a local dry-run verification helper for the release workflow.
- Harden workflow input/ref validation and make the dry-run behavior explicit and testable.
- Keep the workflow manual-only, protected-environment-scoped, and deployment-free.
- Add tests and documentation; do not perform a real release or deployment.

## Out of scope

- Replacing the dry-run placeholder with a real deployment.
- Production credentials, production data, tags, releases, or migrations.
- Changing branch-protection or environment review policy.
