---
title: toolchain-status CLI
template: brief
version: 1.0.0
description: "Read-only CLI that prints a toolchain summary from a local fixture, with unit tests."
status: approved
gate1: approved 2026-12-19
created: 2026-12-19
updated: 2026-12-19
---

# toolchain-status CLI

## Executive summary

A small, read-only command-line tool named `toolchain-status` that reads a local JSON fixture describing the local development toolchain and prints a concise summary (tool count and per-tool status) to stdout. It uses only the Python standard library, performs no network access, reads no credentials, and touches no production data. It ships with unit tests. This is the first pilot story (Kanban card `t_34762ad7`) and is read-only for its fixture.

## Problem

Developers on this pilot have no quick, offline way to view a summary of the tools in their local toolchain from a committed fixture. Anything that reaches out to the network, reads secrets, or touches production data is out of scope for this pilot by policy.

## Solution

A Python CLI, `toolchain-status`, that:

- reads a local JSON fixture file describing tools (name, version, status);
- prints a summary table to stdout: total tool count, counts per status (ok/warn/error), and a per-tool line;
- exits 0 on success;
- uses only the Python standard library;
- performs no network access, reads no credentials, and touches no production data.

It is paired with unit tests covering the happy path and the main error cases.

## What makes it different

The honest alternative is doing nothing (developers inspect tools by hand) or reusing a heavy, networked tool inventory product. This is deliberately tiny: stdlib only, read-only, local fixture, no credentials, no network — sized for a single pilot story.

## Who it serves

Primary user: a developer on this pilot who wants a one-command, offline read of the committed toolchain fixture. Great looks like: running `toolchain-status` and immediately seeing how many tools are listed and how many are in each status, with no setup and no secrets involved.

## Success criteria

- `toolchain-status` runs from the repo root and prints a summary table to stdout.
- Exit code is 0 when the fixture is present and well formed.
- Unit tests pass for happy path, empty fixture, missing file, and malformed JSON.
- No network access, no credential reads, no production data.

## Scope

In v1: the CLI, one local JSON fixture (non-secret example data), and unit tests. Out of v1: network access, credential/secret handling, production data, writing or mutating anything, packaging/publishing, and any non-stdlib dependency.
