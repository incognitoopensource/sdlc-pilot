# CI hardening notes

The pilot CI workflow is `.github/workflows/ci.yml`. It is intentionally limited to
verification and secret scanning; it does not merge, deploy, or release.

## Pinned versions

| Component | Pin | Reason |
| --- | --- | --- |
| `actions/checkout` | `3d3c42e5aac5ba805825da76410c181273ba90b1` (`v7.0.1`) | Reviewed commit SHA, not a moving tag; Node.js 24 runtime. |
| `actions/setup-python` | `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` (`v7.1.0`) | Reviewed commit SHA, not a moving tag; Node.js 24 runtime. |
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

The repository is now public and `main` branch protection requires the `checks` and
`secret-scan` status checks (admins included; force pushes/deletions disabled). A required PR
approval is not currently enabled because the owner is the sole collaborator and GitHub does
not allow self-approval. Gate 2 remains a human process decision until a second reviewer is
available.
