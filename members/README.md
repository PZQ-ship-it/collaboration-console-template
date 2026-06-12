# Members

Updated: 2026-06-10

## Purpose

本目录保存分控台使用者 / 参与者的公开档案、当前状态、下一步动作和过程记录。

未由真实成员承接的责任线不放在本目录，改放 `roles/<role-id>/`，并在 `team/open-roles.md` 登记。

每个使用者应有一个独立目录：

```text
members/<member-id>/
  README.md
  registration.local.md  # local only, ignored by Git
  profile.public.md
  current.md
  next-actions.md
  log/
```

## Registration Flow

1. Codex 先读取 `codex/current-operator.local.md` 判断当前操作者；如果没有有效 `member-id`，先询问成员。
2. Codex 检查 `team/roster.md` 和 `members/<member-id>/registration.local.md` 判断是否已注册。
3. 若尚未注册，成员只回答 Codex 的注册问题；Codex 负责依据 `members/_template/` 创建新的 `members/<member-id>/`。
4. Codex 从 `members/_template/registration.local.template.md` 创建 `members/<member-id>/registration.local.md`；该实例文件由 `.gitignore` 隔离，不提交。
5. 经成员确认后，Codex 只把可公开字段写入 `profile.public.md`、`current.md`、`next-actions.md`、`team/roster.md` 和 `team/roles-and-capabilities.md`。
6. 如需 Codex 代为操作，在本地创建 `codex/current-operator.local.md`，或直接告诉 Codex 当前使用者的 `member-id`。

## Member ID Rules

- 使用稳定、短小、无空格的英文或拼音 ID。
- 未确认是否公开真实姓名时，优先用中性代号。
- 不要在 ID 中写手机号、学号、邮箱或其它敏感信息。

## Edit Boundaries

- 默认只修改自己的 `members/<member-id>/`。
- 需要影响他人时，写入 `handoffs/<target-id>/`。
- 需要改变团队事实时，更新 `team/` 或提交决策记录。

## Local Private Files

Codex 可以读取本地 private 文件辅助判断，但这些文件必须被 `.gitignore` 隔离，不能提交：

- `codex/current-operator.local.md`: 当前操作者上下文。
- `members/<member-id>/registration.local.md`: Codex 问答式注册后生成的本地成员身份文件。
- `members/<member-id>/profile.private.md`: 成员本地私有档案。
- `members/<member-id>/private/`: 成员本地私有资料。
