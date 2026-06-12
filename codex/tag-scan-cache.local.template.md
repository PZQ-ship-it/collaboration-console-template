# Local Tag Scan Cache Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `codex/tag-scan-cache.local.md`.
The copied file is ignored by Git and must not be committed.

## Purpose

记录 Codex 扫描标签时使用的本地证据、路径、命令输出摘要和判定缓存。公共标签语义写入 `codex/tag-contract.md`。

## Scan Entries

| Date | Target | Candidate Tag | Local Evidence | Public Evidence | Confidence | Next Action |
|---|---|---|---|---|---|---|
| `YYYY-MM-DD` | `<repo-relative target>` | `<tag>` | `<local-only evidence/path>` | `<repo-relative evidence or none>` | `<low/medium/high>` | `<publish/ask/ignore>` |

## Rules

- 本文件可以保存本地路径和扫描细节，但不能提交。
- 公共文件只写标签和脱敏证据，不写本地缓存。
- `status:done` 需要公共可复查证据或人类确认。
- 低置信度判断应转为 `needs:human-signature`。
