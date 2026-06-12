# Member: <display-name>

Updated: YYYY-MM-DD

## Role

<one-line role>

## Files

- `registration.local.template.md`: 可提交的本地注册模板；Codex 会复制为被忽略的 `registration.local.md`。
- `profile.public.md`: 可提交的公开成员档案和编辑边界。
- `registration.local.md`: Codex 问答式注册后生成的本地身份文件，必须被 `.gitignore` 隔离。
- `profile.private.md`: 可选，本地私有成员档案，必须被 `.gitignore` 隔离。
- `current.md`: 当前状态。
- `next-actions.md`: 当前下一步。
- `log/`: 过程记录。

## First-Time Setup

1. Tell Codex your intended `member-id`, or ask Codex to help choose one.
2. Answer Codex's registration questions.
3. Codex creates public member files in `members/<member-id>/` from this folder.
4. Codex copies `registration.local.template.md` to `registration.local.md`; the copied file is ignored by Git.
5. Codex fills public files only with information you confirm can be shared.
6. Ask Codex or a human maintainer to update `team/roster.md` and `team/roles-and-capabilities.md`.
