# Protected release workflow

The `sdlc-pilot` repository is a public, non-production pilot. It has no deployment target,
release process automation, or production credentials. The release workflow is a manual,
dry-run design for a future approved deployment.

## GitHub repository controls

The repository was made public on 2026-12-20 after a credential check found no secret-like
files or common credential markers in tracked content. The repository is currently protected:

- `main` requires the `checks` and `secret-scan` status checks; admins are included and force
  pushes/deletions are disabled. A required PR approval is not currently enabled because the
  owner is the only collaborator and GitHub does not allow self-approval.
- `staging` and `production` GitHub environments require a reviewer and only allow
  deployments from protected branches. The owner account can self-review because it is the
  only collaborator currently configured.

Do not add secrets to repository files or print credentials while using this workflow.
Repository environment secrets should be added only in a separate approved security change.

## Local dry-run verification

Before dispatching the manual workflow, the human maintainer can run the local helper:

```bash
./bin/release-dry-run --environment staging --ref main --gate3-approved
./bin/release-dry-run --environment production --ref main --gate3-approved
```

The helper resolves the ref locally, validates the environment and Gate 3 confirmation, and
prints a dry-run plan. It never checks out, deploys, tags, publishes, or migrates anything.
Without `--gate3-approved`, or with a blank ref or invalid environment, it exits non-zero and
prints an error.

## Manual Gate 3 workflow

`.github/workflows/release.yml` is `workflow_dispatch` only:

1. Choose `environment` (`staging` or `production`).
2. Provide the approved `ref` (normally `main`).
3. Set `gate3_approved` only after the human maintainer explicitly approves the production
   action.
4. The `verify` job validates the inputs, runs the same tests, lint, and type check as CI,
   runs the local dry-run helper, and records commit evidence.
5. The target environment job waits for the environment reviewer and currently performs only
   a dry-run placeholder. It does not deploy, publish, tag, or migrate anything.

Gate 3 is the human production approval. A workflow dispatch, a review approval, or a green
CI run is not a substitute for Gate 3.

## Before a real deployment

A separate approved change must define the deployment target, replace the placeholder step,
add only the narrowly scoped secrets required by that target, and document a tested rollback
path. Never add automatic production migrations. If the source environment has a database,
back up and test the restore path before the deployment.

## Rollback

If a future deployment fails, stop the rollout, preserve the deploy evidence, use the
documented rollback path, and require a new Gate 3 approval before retrying. See
[release-and-rollback.md](release-and-rollback.md).
