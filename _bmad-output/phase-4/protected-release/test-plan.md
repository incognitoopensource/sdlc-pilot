# Phase 4 protected release — test plan

1. Run `python3 -m unittest discover -v` including the new workflow checks.
2. Run `ruff check toolchain_status tests` and `mypy toolchain_status tests`.
3. Parse `.github/workflows/release.yml` as YAML and verify it is manual-only with pinned
   actions, protected environment jobs, an explicit Gate 3 input, and no deploy/publish
   commands.
4. Verify repository settings evidence: public visibility, branch protection required checks,
   and staging/production environment protections.
5. Record evidence on the PR and stop at Gate 2. No deployment is run.
