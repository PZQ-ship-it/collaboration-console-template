# Sanitization Policy

Updated: 2026-06-12
Status: template

## Public Console May Contain

- Tasks and milestones.
- Public role labels and responsibility boundaries.
- Sanitized route, risk, decision, schedule, and handoff summaries.
- Public technical judgments.
- Shareable templates and evidence manifests.
- Repository-relative paths.

## Public Console Must Not Contain

- Local absolute paths.
- Raw private source documents or raw exports.
- Personal affairs unrelated to the project.
- Private contact details.
- Tokens, API keys, passwords, secrets, cookies, private endpoints, or credentials.
- Unconfirmed member personal information.
- Private registration files or private member notes.

## Local-Only Homes

- Local paths: `codex/local-index.local.md`.
- Raw evidence: `codex/evidence.local.md`.
- Local runtime: `codex/runtime.local.md`.
- Private sync sources: `codex/source-sync.local.md`.
- Scan cache: `codex/tag-scan-cache.local.md` or `.json`.

## Scan Checklist

- Check for Windows or Unix absolute paths.
- Check for secret-like fields.
- Check that raw source content has been summarized rather than copied.
- Check that unconfirmed claims are marked pending.
- Check that private local layer files are ignored by Git.
