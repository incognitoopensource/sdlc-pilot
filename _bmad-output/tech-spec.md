---
title: toolchain-status CLI — technical spec and story
template: tech-spec
version: 1.0.0
type: story
card: t_34762ad7
board: sdlc-pilot
status: draft
created: 2026-12-19
updated: 2026-12-19
---

# toolchain-status CLI — technical spec and story

## Context

Kanban card `t_34762ad7` on board `sdlc-pilot`: a small, read-only `toolchain-status` CLI that prints a summary from a local fixture and has unit tests. It must exercise the workflow without production secrets, production data, or production deployment access.

- **Reader:** developers on the pilot who need an offline, one-command read of the committed toolchain fixture.
- **Form factor:** Python CLI, standard library only.
- **Data:** one local JSON fixture (non-secret example data), read-only.
- **Out of scope:** network access, credentials/secrets, production data, file writes or mutation, packaging/publishing, non-stdlib dependencies.

## Invariants

- **INV-01 — local read-only:** The CLI shall only read the local fixture and write to stdout and stderr.
- **INV-02 — no production surface:** The CLI shall perform no network access, read no credentials or secret files, and touch no production data.

## User journey

1. The developer runs `toolchain-status` from the repo root.
2. The CLI reads the local fixture `fixtures/toolchain.json`.
3. The CLI prints a summary table to stdout: total tool count, a count per status (ok/warn/error), and one line per tool (name, version, status).
4. The CLI exits 0.

## Requirements

- **REQ-01 — fixture path:** The CLI shall read the local JSON fixture at `fixtures/toolchain.json` relative to the current working directory.
- **REQ-02 — per-tool output:** The CLI shall print one line per tool listing its name, version, and status.
- **REQ-03 — aggregate output:** The CLI shall print the total tool count and a count per status (ok, warn, error).
- **REQ-04 — success exit:** The CLI shall exit 0 when the fixture is present and well formed.
- **REQ-05 — missing file:** The CLI shall exit non-zero and print a message to stderr when the fixture file is missing.
- **REQ-06 — malformed JSON:** The CLI shall exit non-zero and print a message to stderr when the fixture JSON is malformed.
- **REQ-07 — no network:** The CLI shall perform no network access.
- **REQ-08 — no credentials:** The CLI shall read no credentials or secret files.
- **REQ-09 — no writes:** The CLI shall not create, modify, or delete any file.

## Acceptance criteria

Gate 1 decision material. The human maintainer approves this spec; acceptance is verified at Build by the unit-test suite.

- **AC-01:** `toolchain-status` runs from the repo root and prints a summary table to stdout.
- **AC-02:** Exit code is 0 when the fixture is present and well formed.
- **AC-03:** Unit tests pass for the happy path, an empty fixture, a missing file, and malformed JSON.
- **AC-04:** No network access, no credential reads, and no production data are used.

## Open questions

- **OQ-01:** Exact filename and location of the fixture (proposed `fixtures/toolchain.json`, relative to CWD) — confirm before Build writes code.
- **OQ-02:** Exact command name and entry point (proposed `toolchain-status`, run as `python -m toolchain_status` or a console script) — confirm before Build writes code.
- **OQ-03:** Whether the unit tests use only stdlib `unittest` (proposed) or a third-party runner — stdlib preferred to keep the story smallest.
