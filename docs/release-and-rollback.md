# Release and rollback checklist

The pilot has no production deployment configured. A release or deployment requires a
separate human approval and a supported target environment; do not infer one from this
document. The manual workflow is described in
[protected-release-workflow.md](protected-release-workflow.md), and it is dry-run only.

Before any future release:

- [ ] Gate 1 approved the scope and technical spec.
- [ ] Gate 2 approved the merge, and the required CI checks passed.
- [ ] A fresh, read-only review is recorded with its verdict and conditions.
- [ ] No production or application secrets were committed or printed.
- [ ] The release version and changelog entry are explicit.
- [ ] A backup and restore or rollback path is documented and tested for the affected
      system.
- [ ] Gate 3 explicitly approves the production action.
- [ ] The deploy record identifies the commit, environment, approver, and verification.

If a future deployment fails:

1. Stop the rollout and preserve the deploy and CI evidence.
2. Use the documented rollback path; do not improvise destructive database changes.
3. Record the incident, affected version, and recovery evidence.
4. Require a new human gate before retrying a production action.

No release, tag, deployment, or production migration is performed by the current pilot
workflow.

The local MetaMCP pilot is also outside the release path: it runs only on loopback, uses
private endpoints and scoped API keys, and has no OpenCode or production connection.
