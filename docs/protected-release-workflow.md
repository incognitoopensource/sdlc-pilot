# Protected release workflow

The `sdlc-pilot` repository is a public, non-production pilot. It has no deployment target,
release process automation, or production credentials. The release workflow is a manual,
dry-run design for a future approved deployment.

## GitHub repository controls

The repository was made public on 2026-12-20 after a credential check found no secret-like
files or common credential markers in tracked content. The repository is currently protected:

- `main` requires the `checks` and `secret-scan` status checks and at least one approving PR
  review; admins are included and force pushes/deletions are disabled.
- `staging` and `production` GitHub environments require a reviewer and only allow
  deployments from protected branches. The owner account can self-review because it is the
  only collaborator currently configured.

Do not add secrets to repository files or print credentials while using this workflow.
Repository environment secrets should be added only in a separate approved security change.

## Manual Gate 3 workflow

`.github/workflows/release.yml` is `workflow_dispatch` only:

1. Choose `environment` (`staging` or `production`).
2. Provide the approved `ref` (normally `main`).
3. Set `gate3_approved` only after the human maintainer explicitly approves the production
   action.
4. The `verify` job runs the same tests, lint, and type check as CI and records commit
   evidence.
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
