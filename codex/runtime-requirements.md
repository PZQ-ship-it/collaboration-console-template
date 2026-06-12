# Runtime Requirements

Updated: 2026-06-12
Status: template

## Purpose

This file records shareable runtime requirements: public dependencies, version ranges, reproduction commands, and generic configuration.

Do not include machine-specific ports, device serial numbers, SDK absolute paths, private endpoints, accounts, tokens, or local environment paths. Put those details in `codex/runtime.local.md`.

## Public Requirements

| Area | Requirement | Version / Range | Purpose | Status |
|---|---|---|---|---|
| `<area>` | `<dependency or tool>` | `<version>` | `<purpose>` | pending |

## Rules

- Commit dependency names, public versions, install commands, and generic run commands.
- Do not commit credentials, private endpoints, device IDs, local paths, or private machine details.
- If a public requirement is derived from a local experiment, record the raw local detail in `codex/runtime.local.md` first, then promote only the sanitized conclusion.
