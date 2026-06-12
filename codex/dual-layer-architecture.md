# Dual-Layer Architecture

Updated: 2026-06-12
Status: active

## Purpose

This console uses a public layer plus a local-only layer.

The public layer supports team collaboration and can be committed. The local layer lets Codex and maintainers use private paths, raw material locations, local runtime details, scan caches, and personal context without publishing them.

## Layer Rules

| Domain | Public File | Local Template | Local Instance |
|---|---|---|---|
| Current operator | `team/roster.md` | `codex/current-operator.local.example.md` | `codex/current-operator.local.md` |
| Member registration | `members/<id>/profile.public.md` | `members/_template/registration.local.template.md` | `members/<id>/registration.local.md` |
| Open roles | `team/open-roles.md`, `roles/<role-id>/` | none | none |
| Path index | `INDEX.md` | `codex/local-index.local.template.md` | `codex/local-index.local.md` |
| Repository registry | `codex/repository-registry.md` | `codex/source-sync.local.template.md` | `codex/source-sync.local.md` |
| Evidence | `evidence/manifest.md` | `codex/evidence.local.template.md` | `codex/evidence.local.md` |
| Runtime | `codex/runtime-requirements.md` | `codex/runtime.local.template.md` | `codex/runtime.local.md` |
| Source sync | `codex/source-sync.md` | `codex/source-sync.local.template.md` | `codex/source-sync.local.md` |
| Tag scan | `codex/tag-contract.md` | `codex/tag-scan-cache.local.template.md` | `codex/tag-scan-cache.local.md` |

## Public Layer

- Use repository-relative paths, sanitized facts, public rules, and reviewable evidence.
- Commit and push public layer files.
- Do not include local absolute paths, device-private details, raw source paths, personal private constraints, tokens, credentials, or caches.

## Local Layer

- Create local files from templates when needed.
- Use them for execution context.
- Keep them ignored by Git.
- Do not summarize or copy private local details into public files.

## Promotion Flow

1. Record raw path, runtime, scan, or private context in the local layer.
2. Extract only the public conclusion.
3. Ask the relevant member to confirm if the detail is sensitive or ambiguous.
4. Write only sanitized repo-relative facts, evidence, and state into the public layer.
