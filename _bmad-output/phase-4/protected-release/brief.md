# Phase 4 protected release — brief

## Objective

Add a manual, human-gated release workflow and document the GitHub protected-environment
model for the now-public `sdlc-pilot` pilot without performing a real deployment.

## Scope

- Add a `workflow_dispatch` release workflow that uses protected `staging` and `production`
  GitHub environments and explicit Gate 3 confirmation.
- Keep the actual deployment step disabled/placeholder until a target environment exists.
- Document repository visibility, branch protection, environment configuration, deployment
  approval, and rollback expectations.
- Add tests for the workflow/manual gate structure.

## Out of scope

- Real deployment, release publishing, production credentials, production data, or production
  migrations.
- Changing application behavior or weakening CI/security checks.
