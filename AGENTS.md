# Global Engineering Constitution

This file is shared across repositories. Project-specific instructions must not silently
override it; note any intentional exceptions in the project's ADRs or local instructions.

## Ownership and flow

- Hermes is the **orchestrator only**: intake routing, Kanban coordination, assignment to
  OpenCode, gate tracking, and escalation. It does not research, plan, implement, or review.
- OpenCode owns **research, Plan, Build, and Review**.
- The human maintainer owns Gate 1 (spec approval), Gate 2 (merge approval), Gate 3
  (production approval), secret rotation, and release approval.
- One story per branch/worktree. Only one write-capable agent may act on a branch at a time.
- OpenCode Review must run in a fresh context from Build, with read-only permissions and,
  ideally, a different model route. The human merge gate remains mandatory.

## Gates and artifacts

- No production code before an approved technical spec and story.
- Plan artifacts live under `_bmad-output/` and are linked from the PR.
- A pull request and human merge are required; never push directly to `main`.
- Architectural decisions require a short ADR.
- Record evidence for checks and reviews; “done” requires verified results.
- Release and production deployment require explicit human approval; never auto-apply
  production database migrations.

## Secrets and safety

- Never commit, print, echo, or paste secret values, tokens, `.env` files, or key material.
- Do not give long-lived agent processes production credentials. Use scoped, short-lived, or
  read-only credentials only where needed.
- Do not implement broad secret-injection wrappers that load an entire secret project into
  agents or MCP servers. Inject only what a specific process needs.
- MCP servers used by planning or review must be read-only, pinned, and given scoped tokens.
- Tool-level “ask” prompts are not a substitute for human gates; gates are enforced by process,
  branch protection, and protected environments.
- Do not use a self-hosted runner for untrusted public pull-request code.
- Keep Infisical loopback-only locally; no Tailscale or public exposure without a separate
  approved architecture decision.
- Hermes has no administrative authority over the Infisical stack.

## Verification

- Run relevant tests, type checks, and lint before claiming completion.
- Report what changed, what was verified, and what remains uncertain.
- Respect scope: change only what the approved story requires.

## Tooling notes

- Plugin installation, MetaMCP, and rulesync remain deferred until explicitly approved.
- Prefer root-cause fixes over workarounds; do not hide failures by weakening checks.

## Project-specific

- `sdlc-pilot` is a private, non-production pilot for the Streamlining Open-Source SDLC
  workflow.
- Do not use production credentials, production data, or production deployment access.
- The pilot's Kanban project/board is `sdlc-pilot`; the planned first story is a small,
  read-only toolchain-status CLI backed by a local fixture with unit tests.
- Plan artifacts live under `_bmad-output/` and are linked from the story/PR.
- The human maintainer owns Gate 1 (spec approval), Gate 2 (merge), and any production
  gate. Agent prompts are not a substitute for those approvals.
