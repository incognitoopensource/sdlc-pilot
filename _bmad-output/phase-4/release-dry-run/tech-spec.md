# Phase 4 release dry-run — technical spec

## Story

As the pilot maintainer, I want a safe, repeatable dry-run verification of the manual release
workflow, so I can confirm the Gate 3 input and protected-environment path before a real
deployment exists.

## Acceptance criteria

- **AC-01** Add `bin/release-dry-run` that validates the workflow inputs (environment,
  ref, Gate 3 confirmation) and prints a dry-run plan without checking out, deploying,
  tagging, or publishing anywhere.
- **AC-02** Reject invalid environments, missing/blank refs, and `gate3_approved` values that
  are not true; print clear errors and exit non-zero without changing repository state.
- **AC-03** Harden `.github/workflows/release.yml` so ref and environment are validated before
  the verify job, the Gate 3 guard remains mandatory, and the environment jobs remain
  protected and dry-run only.
- **AC-04** Add tests for the helper and workflow; keep pinned actions, least-privilege
  permissions, and no deployment/publish commands.
- **AC-05** Document the local dry-run command and its limitations in the protected-release
  documentation and README/release notes.
- **AC-06** Existing tests, ruff, mypy, and workflow YAML parsing remain green.

## Constraints

- No release, deployment, tag, publish, production access, or secret value.
- Stop at Gate 2.
