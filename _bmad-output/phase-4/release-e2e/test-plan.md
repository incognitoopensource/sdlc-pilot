# Phase 4 release end-to-end dry-run — test plan

1. Run `gh workflow run release.yml` with `environment=staging`, `ref=main`,
   `gate3_approved=true`; watch the run and record its URL/result.
2. Run a negative control with `gate3_approved=false`; verify failure at the Gate 3 guard.
3. Confirm the workflow/environment remains dry-run only and no deployment or release exists.
4. Run local tests, ruff, mypy, and workflow YAML checks.
5. Record evidence on the PR and stop at Gate 2.
