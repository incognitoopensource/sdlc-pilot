# Contributing

This is a private, non-production pilot repository. Contributions follow the workflow in
[AGENTS.md](AGENTS.md).

## Workflow

1. Open or update a story with a clear problem, scope, and acceptance criteria.
2. Plan the change and record the artifacts under `_bmad-output/`.
3. Obtain human Gate 1 approval before implementation.
4. Use one branch and pull request per story. Only one write-capable agent may work on a
   branch at a time.
5. Run the required checks before requesting review:
   - `python3 -m unittest discover -v`
   - `ruff check toolchain_status tests`
   - `mypy toolchain_status tests`
6. Obtain a fresh, read-only OpenCode review, then human Gate 2 merge approval.
7. Do not merge, deploy, or release without the required human gate.

## Secrets and safety

- Never commit, print, echo, or paste tokens, credentials, `.env` files, or private keys.
- Do not use production credentials or production data in this repository.
- Do not add deployment, release, or secret-access steps without a separate approved
  security decision.
- Report vulnerabilities privately using the process in [SECURITY.md](SECURITY.md).

## Change expectations

- Keep changes small and scoped to the approved story.
- Add or update tests for behavior changes.
- Keep documentation accurate about what is implemented and what remains a pilot.
