# Phase 4 release end-to-end dry-run — brief

## Objective

Exercise the merged manual protected release workflow end to end with `workflow_dispatch`
using dry-run inputs, and verify the Gate 3 guard and protected-environments behavior without
deploying or releasing anything.

## Scope

- Dispatch the manual release workflow on `main` with `environment: staging`, `ref: main`,
  `gate3_approved: true` to verify the happy path.
- Dispatch an invalid dry-run control (gate3 false) to verify the guard rejects it.
- Capture workflow run evidence, result, and any needed documentation/tests.
- Do not deploy, tag, publish, or perform production actions.

## Out of scope

- Replacing the dry-run placeholder with a real deployment.
- Production credentials, production data, or production migrations.
- Changing repository/environment policy or branch protection.
