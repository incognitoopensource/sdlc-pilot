# Phase 4 protected release — technical spec

## Story

As the pilot maintainer, I want a documented and workflow-ready manual release path with
protected GitHub environments, so a future deployment requires explicit human approval and
cannot be triggered automatically.

## Acceptance criteria

- **AC-01** Add `.github/workflows/release.yml` using `workflow_dispatch` only, with inputs
  for target environment (`staging` or `production`) and release commit/ref.
- **AC-02** The workflow requires an explicit `gate3_approved` input and runs environment-
  scoped jobs for `staging` and `production`; no deployment runs without the protected
  environment approval.
- **AC-03** The workflow uses minimal permissions and pinned GitHub Actions; it contains no
  secret values, no automatic deploy-on-push/PR path, and no production database migration.
- **AC-04** The current deployment job is an explicit dry-run/placeholder that records
  approval evidence and never actually deploys or releases.
- **AC-05** Add `docs/protected-release-workflow.md` documenting repository visibility,
  branch protection, protected environments, required reviewers, Gate 3 approval, rollback,
  and the fact that no deployment target is configured yet.
- **AC-06** Update existing release/rollback and README documentation to point to the
  workflow and accurately reflect public visibility.
- **AC-07** Add workflow verification tests; existing tests, ruff, and mypy remain green.

## Constraints

- Do not print or commit secrets.
- Do not perform a production action, tag, publish, or deployment.
- Stop at Gate 2.
