# Skill Storage Sync Contract

Status: template
Updated: 2026-07-12

## Purpose

Reusable Codex skills should not exist only in one machine's live installation. Activated consoles should register a global install root and a maintained storage repository, then keep runnable bundles in sync.

## Activation Fields

Record machine-specific roots in `codex/local-index.local.md`:

```text
codex-skills-global: <global install root>
codex-skills-storage: <maintained skills repository>
```

Record the public repository relationship in `codex/project-map.md` or `codex/repository-registry.md` when it is safe to share.

## Default Loop

1. Identify the newest authoritative copy.
2. Install or update the global runnable bundle.
3. Sync the complete bundle to the maintained storage repository.
4. Run the available skill validator on both copies.
5. Compare included files with hashes or an equivalent file-level parity check.
6. Update catalogs or indexes required by the storage repository.
7. Commit and push the storage repository unless the operator requested a temporary local-only test.

## Included And Excluded Content

Include `SKILL.md` and required `agents/`, `references/`, `scripts/`, `assets/`, or templates.

Exclude credentials, `.env`, cookies, browser profiles, caches, `__pycache__/`, `*.pyc`, temporary logs, and private datasets. Only sync `.env.example` when it contains placeholders rather than real values.

## Completion Evidence

Report both locations, validator results, file-level parity, and storage-repository commit/push state. Never claim parity from directory existence alone.
