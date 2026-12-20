# sdlc-pilot

Public, non-production pilot repository for the Streamlining Open-Source SDLC workflow.

The pilot uses:

- **Hermes** for coordination and Kanban tracking only.
- **OpenCode** for research, planning, implementation, and review.
- **OMNIROUTE** for model routing.
- **Infisical** for AI-tool/application secrets, with loopback-only local access.
- Human approval gates for the technical spec, merge, and any production action.
- A local, isolated MetaMCP pilot for read-only documentation, browser QA, and database inspection; it is not yet an OpenCode provider.

No production credentials, production data, or production deployment access belong in this
repository.

## Workflow

- One story per branch/worktree and one pull request per story.
- Plan artifacts live under `_bmad-output/`.
- No code is implemented before the technical spec and story are approved at Gate 1.
- A human merge decision and a fresh-context, read-only OpenCode review are required before
  merge.
- See [AGENTS.md](AGENTS.md) for the shared engineering constitution.

## Status

The Phase 3 pilot story is merged: the read-only `toolchain-status` CLI, fixture, unit
tests, and minimal CI are in `main`. Phase 4 has completed CI hardening, open-source
readiness, protected release-workflow design, local and end-to-end dry-run verification, and
Node.js 24 action-pin updates through PR #7 (`e06eb51`). The repository remains
non-production; no release or deployment has been configured.

See [CHANGELOG.md](CHANGELOG.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md),
[protected-release-workflow.md](docs/protected-release-workflow.md),
[release-dry-run-evidence.md](docs/release-dry-run-evidence.md), and
[release-and-rollback.md](docs/release-and-rollback.md) for the current pilot process.

## License

[MIT](LICENSE)

## Pilot setup

- GitHub repository: `incognitoopensource/sdlc-pilot` (public)
- Hermes Kanban board/project: `sdlc-pilot`
- Infisical project: `sdlc-pilot` (project ID `83f5cdb2-0366-4b5f-85de-b8ecb11f952d`)
- First story: a small, read-only toolchain-status CLI that reads a local fixture and has
  unit tests.
