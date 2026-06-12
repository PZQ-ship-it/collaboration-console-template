# Local Evidence Index Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `codex/evidence.local.md`.
The copied file is ignored by Git and must not be committed.

## Purpose

登记原始证据、本地素材、未脱敏日志、视频、截图、仿真输出和中间生成物路径。公共证据只写入 `evidence/manifest.md`。

## Local Evidence Items

| Local ID | Kind | Local Path | Related Workstream | Public Candidate | Sanitization Needed | Notes |
|---|---|---|---|---|---|---|
| `<local-id>` | `<video/screenshot/log/pdf/asset>` | `<absolute local path>` | `<workstream>` | `<repo-relative path or none>` | `<yes/no>` | `<local-only notes>` |

## Promotion Checklist

- [ ] 素材不含私人信息、token、路径或未脱敏外部链接。
- [ ] 需要共享的副本已放到仓库相对路径。
- [ ] `evidence/manifest.md` 只登记 repo-relative path。
- [ ] 原始路径仍只保留在本地索引中。
