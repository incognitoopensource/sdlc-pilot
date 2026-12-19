# sdlc-pilot

Private, non-production pilot repository for the Streamlining Open-Source SDLC workflow.

The pilot uses:

- **Hermes** for coordination and Kanban tracking only.
- **OpenCode** for research, planning, implementation, and review.
- **OMNIROUTE** for model routing.
- **Infisical** for AI-tool/application secrets, with loopback-only local access.
- Human approval gates for the technical spec, merge, and any production action.

No production credentials, production data, or production deployment access belong in this
repository.

## Workflow

- One story per branch/worktree and one pull request per story.
- Plan artifacts live under `_bmad-output/`.
- No code is implemented before the technical spec and story are approved at Gate 1.
- A human merge decision and a fresh-context, read-only OpenCode review are required before
  merge.
- See [AGENTS.md](AGENTS.md) for the shared engineering constitution.

## Pilot setup

- GitHub repository: `incognitoopensource/sdlc-pilot` (private)
- Hermes Kanban board/project: `sdlc-pilot`
- Infisical project: `sdlc-pilot` (project ID `83f5cdb2-0366-4b5f-85de-b8ecb11f952d`)
- Planned first story: a small, read-only toolchain-status CLI that reads a local fixture and
  has unit tests. The story is not implemented until Gate 1 and Build are complete.

## Status

The repository is being initialized for Phase 3. The technical spec and first story are
pending planning and Gate 1 approval.
