# Tool Registry

Status: template
Updated: 2026-07-12

## Purpose

This registry routes recurring work to approved execution tools. It does not grant permission to bypass authentication, verification challenges, paywalls, platform rules, or privacy boundaries.

## Registry

| Capability | Tool / Skill | Execution Entry | Authentication | Validation | Boundary |
|---|---|---|---|---|---|
| Example public lookup | `<tool-or-skill>` | `<command-or-entry>` | public | source URL and date | official/public sources only |

## Rules

- Prefer official and current sources for version-sensitive facts.
- Keep credentials and machine-specific commands in local-only files.
- Separate “command runs” from “runtime trigger fired” and “service autostarted”.
- Record stable project execution paths in `codex/project-map.md`.
- Add a tool only after a minimal smoke check and a clear privacy boundary.
