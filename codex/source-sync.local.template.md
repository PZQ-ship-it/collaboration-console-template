# Local Source Sync Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `codex/source-sync.local.md`.
The copied file is ignored by Git and must not be committed.

## Purpose

记录上游私人仓库、导出目录、原始材料路径、同步命令和最近同步状态。公共同步规则写入 `codex/source-sync.md`。

## Local Sources

| Alias | Kind | Local Path / Source | Public Projection | Last Checked | Notes |
|---|---|---|---|---|---|
| `<source-alias>` | `<repo/export/folder/file>` | `<absolute local path or private source>` | `<public summary target>` | `YYYY-MM-DD` | `<local-only notes>` |

## Sync Log

| Date | Source Alias | Public Target | Action | Result |
|---|---|---|---|---|
| `YYYY-MM-DD` | `<source-alias>` | `<repo-relative target>` | `<sync/extract/check>` | `<local result>` |

## Promotion Checklist

- [ ] 原始正文没有复制到公共文件。
- [ ] 公共文件只保留脱敏摘要、任务、决策或证据清单。
- [ ] 本地来源路径仍只保留在本文件或 `codex/local-index.local.md`。
