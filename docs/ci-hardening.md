# CI hardening notes

The pilot CI workflow is `.github/workflows/ci.yml`. It is intentionally limited to
verification and secret scanning; it does not merge, deploy, or release.

## Pinned versions

| Component | Pin | Reason |
| --- | --- | --- |
| `actions/checkout` | `11bd71901bbe5b1630ceea73d27597364c9af683` (`v4.2.2`) | Reviewed commit SHA, not a moving tag. |
| `actions/setup-python` | `82c7e631bb3cdc910f68e0081d67478d79c6982d` (`v5.1.0`) | Reviewed commit SHA, not a moving tag. |
| Python | `3.12` | Supported test and type-check runtime. |
| `ruff` | `0.17.8` | Explicit lint version for reproducible results. |
| `mypy` | `2.5.0` | Explicit type-check version for reproducible results. |
| gitleaks | `v8.30.1` | Release archive verified by its SHA-256 checksum. |

## Updating a pin

1. Check the upstream release and review the changes and security notes.
2. Resolve the release tag to its full commit SHA and confirm the expected version.
3. Open a small workflow-only change with the new pin and version comment.
4. Let the required checks run; review the result and use human Gate 2 before merging.
5. Do not add deployment, release, or secret-access steps to this workflow without a separate
   approval and security decision.

## Branch protection status

Branch protection and repository rulesets are not enabled on this private repository:
GitHub returns HTTP 403 for those controls without GitHub Pro or public visibility. Gate 2 is
currently enforced by the human process and the PR-only workflow, not by a repository rule.
