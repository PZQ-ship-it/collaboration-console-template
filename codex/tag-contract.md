# Tag Contract

Updated: 2026-06-10
Status: draft

## Purpose

本文件定义公共可见的标签语义，用于表达任务、证据、决策和成员工作台的状态。标签判定证据、扫描缓存和本地路径写入 `codex/tag-scan-cache.local.md` 或 `codex/tag-scan-cache.local.json`。

## Tag Sources

- `human`: 成员明确确认或签名。
- `codex-scan`: Codex 根据文件、日志、证据扫描形成的判断。
- `derived`: 由依赖图、排期或状态规则推导。

## Public Tags

| Tag | Meaning | Allowed Source | Public Evidence Required |
|---|---|---|---|
| `status:pending` | 尚未开始或未确认 | human / codex-scan / derived | no |
| `status:in-progress` | 已进入执行 | human / codex-scan | yes |
| `status:blocked` | 存在阻塞 | human / codex-scan | yes |
| `status:done` | 已完成且可复查 | human / codex-scan | yes |
| `needs:human-signature` | 需要人类明确确认 | codex-scan / derived | no |
| `source:human` | 来自人类确认 | human | yes |
| `source:codex-scan` | 来自 Codex 扫描判断 | codex-scan | yes |

## Rules

- 人类签名类标签必须能追溯到公共确认、handoff、decision 或成员工作台记录。
- Codex 扫描类标签必须保留判定依据；本地扫描细节写入本地缓存，公共文件只写脱敏证据。
- 不把本地路径、原始日志、未脱敏截图或私人备注作为公共 evidence。
- 无证据时使用 `needs:human-signature` 或 `status:pending`，不要把推断写成完成。
