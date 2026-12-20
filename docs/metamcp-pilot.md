# Local MetaMCP pilot

The pilot runs an isolated, loopback-only MetaMCP instance for research and QA experiments.
It is not part of the production release path and is not wired into OpenCode.

- App: `http://127.0.0.1:12008`
- Postgres: `127.0.0.1:9433`
- Source: maintained Umbrella fork of MetaMCP, commit `8cf07cd786941bd35d2854438c267523ba430516`
- The archived upstream `metatool-ai/metamcp` release is intentionally not used.
- Private namespaces: `research`, `qa`, `db`, and `sdlc-pilot`.
- `research` mounts Context7; `qa` mounts Playwright (`--headless --isolated`).
- `db` is empty pending a verified read-only Supabase token and policy.
- Endpoints require scoped API keys; query-param and OAuth auth are disabled.
- Registration is disabled and the local operator is the administrator.
- `ALLOW_STDIO_SERVERS=true` is confined to this local pilot container.
- No API key values are stored in this repository.

See the shared kit documentation at `~/ai-dotfiles/docs/metamcp.md` for operational commands
and the Infisical secret names.
