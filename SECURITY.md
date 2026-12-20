# Security Policy

This repository is a private, non-production SDLC pilot. It must not contain production
credentials or production data.

## Reporting a vulnerability

Please report suspected security issues privately rather than opening a public issue.

Use GitHub's private vulnerability reporting for this repository when available, or contact
the repository maintainer privately through GitHub. Do not include secret values in a
report; include only the minimum information needed to reproduce the issue.

## Scope

- Credential or secret exposure in repository files, logs, or workflow configuration.
- Workflow changes that could bypass a human gate, deploy without approval, or expose
  secrets to untrusted code.
- Vulnerabilities in the small `toolchain-status` CLI or its tests.

## Safe handling

- Do not commit credentials or production data while reporting.
- Do not test against production systems.
- Follow the repository's [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md)
  rules.
