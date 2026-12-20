# Phase 4 hardening story — Gate 1 approval

**Decision:** Approved by the maintainer via the explicit "start phase 4" instruction on
2026-12-20 (Asia/Calcutta).

**Approved resolution:** The first Phase 4 story is the CI hardening slice only: pin GitHub
Actions and the Python check tool versions, document the update process, and preserve the
existing tests, lint, type check, checksum-verified secret scan, least-privilege permissions,
and human Gate 2 merge boundary.

**Recorded constraint:** Branch protection remains an owner decision because GitHub currently
returns HTTP 403 for this private repository without GitHub Pro or public visibility.
