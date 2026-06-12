# Local Runtime Template

Updated: YYYY-MM-DD
Status: local-only template

Copy this file to `codex/runtime.local.md`.
The copied file is ignored by Git and must not be committed.

## Purpose

记录本机运行环境、设备连接、虚拟环境、SDK 路径、端口和临时 endpoint。公共依赖结论写入 `codex/runtime-requirements.md`。

## Local Environments

| Alias | Area | Local Path / Command | Public Replacement | Notes |
|---|---|---|---|---|
| `<env-alias>` | `<area/workstream/integration>` | `<absolute path or local command>` | `<public requirement or none>` | `<local-only notes>` |

## Device / Endpoint Notes

| Alias | Kind | Local Detail | Public Replacement | Notes |
|---|---|---|---|---|
| `<device-alias>` | `<device/port/endpoint/sdk>` | `<local-only detail>` | `<sanitized label>` | `<local-only notes>` |

## Promotion Checklist

- [ ] 公共文件不包含设备序列号、私有端口、token、账号或绝对路径。
- [ ] 可共享依赖已抽取到 `codex/runtime-requirements.md`。
- [ ] 本地细节仍只保留在本文件。
