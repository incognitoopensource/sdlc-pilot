---
title: toolchain-status CLI — test and verification plan
template: test-plan
version: 1.0.0
type: story
card: t_34762ad7
board: sdlc-pilot
status: approved
gate1: approved 2026-12-19
created: 2026-12-19
updated: 2026-12-19
---

# toolchain-status CLI — test and verification plan

## Scope

Unit tests for `toolchain-status` only. No integration, network, credential, or production-data tests. All tests are local and read-only.

## Test environment

- Python standard library only (no third-party dependencies).
- Tests run with the repo root as the current working directory.
- Fixture: `fixtures/toolchain.json` (non-secret example data).
- No network access, no secret reads, no production data.

## Entry criteria

- Gate 1 approved (this spec and the technical spec).
- `fixtures/toolchain.json` committed with non-secret example tool data.

## Test cases

| ID   | Scenario                              | Level  | Expected result                              |
|------|---------------------------------------|--------|----------------------------------------------|
| T-01 | Happy path: well-formed fixture       | Unit   | Exit 0; summary table printed to stdout      |
| T-02 | Empty fixture (zero tools)            | Unit   | Exit 0; total count 0; no per-tool lines     |
| T-03 | Missing fixture file                  | Unit   | Non-zero exit; message on stderr             |
| T-04 | Malformed JSON fixture                | Unit   | Non-zero exit; message on stderr             |
| T-05 | CLI reads only (no writes)            | Unit   | No file created/modified/deleted during run  |
| T-06 | CLI performs no network access        | Unit   | No sockets opened; no URL fetched            |
| T-07 | CLI reads no credentials/secrets      | Unit   | No env/secret files read during run          |

## Exit criteria

- All P0/P1 cases (T-01 through T-04) pass.
- No open high-severity defects.
- Sufficient test coverage agreed (statements, branches).

## Verification method

Run `python -m unittest discover` (or equivalent stdlib runner) from the repo root. Gate 2 merge requires a fresh-context, read-only OpenCode review plus passing tests.

## Gate 1 resolutions (approved 2026-12-19)

- **OQ-04:** Tests live at `tests/test_toolchain_status.py`.
- **OQ-05:** The fixture is a JSON list of `{name, version, status}` objects; `status` is
  one of `ok`, `warn`, or `error`.
