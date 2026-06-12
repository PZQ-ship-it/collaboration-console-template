# Codex Identity Registration Procedure

Updated: 2026-06-10
Status: active

## Purpose

本规程说明 Codex 如何在本工作区为新成员完成身份注册。成员只回答问题；Codex 负责创建和更新文件。

## Gate

Codex 在处理本工作区任何问题前先执行：

1. 读取 `codex/current-operator.local.md`。
2. 若没有有效 `Member ID`，询问当前使用者希望使用的 `member-id`。
3. 检查 `team/roster.md` 是否已有该 `member-id`；`team/open-roles.md` 中的 role 不算成员注册。
4. 检查 `members/<member-id>/registration.local.md` 是否存在。
5. 若缺少本地注册文件，提醒成员先完成注册。

## Registration Interview

Codex 只问完成注册所需的问题：

- 希望使用的 `member-id`。
- 可公开的团队显示名或角色标签。
- 可公开的主要职责。
- 可公开的编辑边界。
- 当前工作重点。
- 可本地记录但不公开的称呼、时间窗口、协作偏好或约束。

不要要求成员提供手机号、学号、邮箱、密码、token、私人关系称呼或其它敏感身份标识。

## File Creation

注册时 Codex 执行：

1. 从 `members/_template/` 创建 `members/<member-id>/` 的公开工作台文件。
2. 从 `members/_template/registration.local.template.md` 创建 `members/<member-id>/registration.local.md`。
3. 确认 `members/<member-id>/registration.local.md` 被 `.gitignore` 隔离。
4. 只把成员确认可公开的字段写入：
   - `members/<member-id>/profile.public.md`
   - `members/<member-id>/current.md`
   - `members/<member-id>/next-actions.md`
   - `team/roster.md`
   - `team/roles-and-capabilities.md`
5. 如需记录当前操作者，创建或更新 `codex/current-operator.local.md`。

## Commit Boundary

可提交：

- `members/_template/registration.local.template.md`
- `team/open-roles.md`
- `roles/<role-id>/profile.public.md`
- `roles/<role-id>/current.md`
- `roles/<role-id>/next-actions.md`
- `members/<member-id>/profile.public.md`
- `members/<member-id>/current.md`
- `members/<member-id>/next-actions.md`
- `team/roster.md`
- `team/roles-and-capabilities.md`

不可提交：

- `codex/current-operator.local.md`
- `members/<member-id>/registration.local.md`
- `members/<member-id>/registration.private.md`
- `members/<member-id>/profile.private.md`
- `members/<member-id>/private/`

提交前运行：

```powershell
git check-ignore -v codex/current-operator.local.md members/<member-id>/registration.local.md
git status --short --ignored
```
