# Phase 4 release end-to-end dry-run — technical spec

## Story

As the maintainer, I want the manual release workflow exercised end to end in dry-run mode,
so I have evidence that the Gate 3 confirmation and protected environments work before any
real deployment is planned.

## Acceptance criteria

- **AC-01** Dispatch `.github/workflows/release.yml` with `staging`, `main`, and
  `gate3_approved=true`; record the run URL and result.
- **AC-02** Dispatch a negative control with `gate3_approved=false`; verify the workflow is
  rejected by the Gate 3 guard (no deployment).
- **AC-03** Verify the environment jobs remain protected and dry-run only; no deployment,
  release, tag, publish, or migration occurs.
- **AC-04** Add evidence/record documentation and any regression tests or docs adjustments;
  existing checks remain green.
- **AC-05** Stop at Gate 2 for the resulting documentation change.
