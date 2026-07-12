# Sanitization Policy

Updated: 2026-07-12
Status: template

## Public Console May Contain

- Tasks and milestones.
- Project and area summaries.
- Public role labels and responsibility boundaries.
- Sanitized route, risk, decision, schedule, and handoff summaries.
- Public technical judgments.
- Shareable templates and evidence manifests.
- Machine-readable task cards and report-ready work traces after source-instance details are removed.
- Generic workflow contracts, tool routes, and scripts without project-specific inference branches.
- Repository-relative paths and public remote URLs.
- Intentionally shared execution entries in `codex/project-map.md`.

## Public Console Must Not Contain

- Private local paths.
- Raw private source documents or raw exports.
- Personal affairs unrelated to the activated console.
- Private contact details.
- Tokens, API keys, passwords, secrets, cookies, private endpoints, or credentials.
- Unconfirmed member personal information.
- Private registration files or private member notes.
- Source-instance task cards, work traces, generated runtime data, and raw logs copied into a reusable template.

## Local-Only Homes

- Private local paths: `codex/local-index.local.md`.
- Raw evidence: `codex/evidence.local.md`.
- Local runtime: `codex/runtime.local.md`.
- Private sync sources: `codex/source-sync.local.md`.
- Scan cache: `codex/tag-scan-cache.local.md` or `.json`.
- Optional current operator context: `codex/current-operator.local.md`.

## Scan Checklist

- Check for private Windows or Unix absolute paths.
- Check for secret-like fields.
- Check that raw source content has been summarized rather than copied.
- Check that unconfirmed claims are marked pending.
- Check that private local layer files are ignored by Git.
- Check that single-person mode still works without local operator context.
- Check workflow scripts for source-project names, IDs, paths, and hard-coded special cases.
- Check that work traces link to approved artifacts instead of copying bulky or private material.
