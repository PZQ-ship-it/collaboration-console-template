# Dual-Layer Architecture

Updated: 2026-07-12
Status: active

## Purpose

This console uses a public layer plus a local-only layer.

The public layer supports single-person operation, team collaboration, and multi-project routing. The local layer lets Codex and maintainers use private paths, raw material locations, local runtime details, scan caches, and personal context without publishing them.

## Layer Rules

| Domain | Public File | Local Template | Local Instance |
|---|---|---|---|
| Affairs index | `INDEX.md`, `inbox/`, `tasks/`, `projects/`, `areas/`, `calendar/`, `references/`, `reports/` | none | none |
| Task governance | `tasks/graph/*.md`, `codex/workflows/task-state-contract.md`, generated task views | none | none |
| Work traces | `reports/work-traces/`, `reports/templates/` | none | none |
| Automation contracts | `codex/workflows/`, reusable scripts | none | none |
| Tool routing | `codex/tool-registry.md` | `codex/local-index.local.template.md` | `codex/local-index.local.md` |
| Execution map | `codex/project-map.md` | `codex/local-index.local.template.md` | `codex/local-index.local.md` |
| Current operator | `team/roster.md` | `codex/current-operator.local.example.md` | `codex/current-operator.local.md` |
| Member registration | `members/<id>/profile.public.md` | `members/_template/registration.local.template.md` | `members/<id>/registration.local.md` |
| Open roles | `team/open-roles.md`, `roles/<role-id>/` | none | none |
| Repository registry | `codex/repository-registry.md` | `codex/source-sync.local.template.md` | `codex/source-sync.local.md` |
| Evidence | `evidence/manifest.md` | `codex/evidence.local.template.md` | `codex/evidence.local.md` |
| Runtime | `codex/runtime-requirements.md` | `codex/runtime.local.template.md` | `codex/runtime.local.md` |
| Source sync | `codex/source-sync.md` | `codex/source-sync.local.template.md` | `codex/source-sync.local.md` |
| Tag scan | `codex/tag-contract.md` | `codex/tag-scan-cache.local.template.md` | `codex/tag-scan-cache.local.md` |

## Operator Rules

- If exactly one human member is registered, Codex may use that member as the default current operator.
- If multiple human members are registered, Codex should use `codex/current-operator.local.md` or ask for `member-id`.
- Open roles are not operators.
- `codex/current-operator.local.md` is optional in single-person mode and useful in team mode.

## Public Layer

- Use repository-relative paths, public remote URLs, sanitized facts, public rules, and reviewable evidence.
- Commit and push public layer files.
- Use `codex/project-map.md` for shareable execution routing.
- Store only sanitized task state, evidence pointers, traces, contracts, and generic scripts.
- Do not include private local paths, device-private details, raw source paths, personal private constraints, tokens, credentials, or caches.

## Local Layer

- Create local files from templates when needed.
- Use them for execution context.
- Keep them ignored by Git.
- Do not summarize or copy private local details into public files.

## Promotion Flow

1. Record raw path, runtime, scan, or private context in the local layer.
2. Extract only the public conclusion.
3. Ask the relevant member to confirm if the detail is sensitive or ambiguous.
4. Write only sanitized repo-relative facts, evidence, state, traces, and reusable workflow logic into the public layer.
