# AGENTS.md

## Language

- 默认用中文沟通；代码、命令、API 名称保留英文。
- 回答先给可执行结论，再给必要背景。

## Repository Role

- 本仓库是通用协作分控台模板，不属于任何具体项目。
- 保留分控台的配置、功能和信息架构：成员注册、角色占位、公共/本地双层文件、仓库登记、证据登记、运行环境、同步规则、标签契约、工作流、handoff、风险和决策。
- 不写入源项目名称、源团队信息、源事件、源仓库关系、原始资料、本地绝对路径、token、密码或私密配置。
- 激活到具体项目时，先替换模板占位符，再写入该项目自己的事实。

## Identity Gate

- 处理本工作区任何问题前，先确认当前操作者身份；优先读取本地 `codex/current-operator.local.md`。
- 若 `codex/current-operator.local.md` 不存在或缺少有效 `Member ID`，先询问当前使用者的 `member-id`，不要猜测身份。
- 确认 `member-id` 后，检查 `team/roster.md` 与 `members/<member-id>/registration.local.md`。
- `members/_template/registration.local.template.md` 是可提交的注册模板；实际生成的 `members/<member-id>/registration.local.md` 是本地私有注册文件，必须被 `.gitignore` 隔离。
- 如果当前使用者尚未注册，Codex 应按 `codex/identity-registration.md` 发起问答式注册：成员只需回答问题，Codex 负责从模板创建成员目录和本地注册文件。
- Codex 可读取本地注册文件和当前操作者文件来判断上下文，但不得提交、摘要、复制或同步其中的私有信息。
- 只有经成员确认可公开的信息，才可写入 `profile.public.md`、`team/roster.md`、`team/roles-and-capabilities.md` 或其它公共文件。
- 未由真实成员承接的责任线写入 `team/open-roles.md` 和 `roles/<role-id>/`，不要写入 `team/roster.md`。

## Path Index Gate

- 公共 `INDEX.md` 只登记仓库相对路径和公共入口，不写本机绝对路径。
- 如果任务需要登记或复用本地文件路径，Codex 应使用 `codex/local-index.local.md`。
- 若 `codex/local-index.local.md` 不存在，Codex 应从 `codex/local-index.local.template.md` 创建它；模板可提交，实例文件必须被 `.gitignore` 隔离。
- 本地索引可以保存本机绝对路径、上游私人仓库路径和本地素材路径；Codex 可以读取它辅助执行，但不得把其中路径复制到公共文件。
- 公共文件中如需引用本地资源，只能写本地索引中的稳定别名、资源类型、脱敏说明或仓库相对路径。

## Repository Creation Gate

- 新建仓库前先检查 `codex/repository-registry.md` 是否已有同类仓库。
- 仓库 owner、可见性和默认分支由具体项目决定；本模板不预设组织或个人账号。
- 创建后必须更新 `codex/repository-registry.md`，并把本地 checkout 路径写入 `codex/local-index.local.md`，不得写入公共索引。

## Dual-Layer Gate

- 本仓库采用公共层 + 本地层结构，详见 `codex/dual-layer-architecture.md`。
- 证据素材：公共层写 `evidence/manifest.md`；原始视频、截图、日志和本地素材路径写 `codex/evidence.local.md`。
- 运行环境：公共层写 `codex/runtime-requirements.md`；本机环境、设备连接、端口、SDK 路径和私有 endpoint 写 `codex/runtime.local.md`。
- 上游同步：公共层写 `codex/source-sync.md`；上游私人仓库、导出目录、原始材料路径和同步记录写 `codex/source-sync.local.md`。
- 标签扫描：公共层写 `codex/tag-contract.md`；Codex 扫描缓存、本地证据和置信度记录写 `codex/tag-scan-cache.local.md` 或 `.json`。
- 若对应本地实例文件不存在，Codex 应从同名 `.local.template.md` 创建；模板可提交，实例文件必须被 `.gitignore` 隔离。
- 公共层只能接收经成员确认或脱敏后的事实、状态、证据和规则。

## Editing Contract

- 默认优先修改当前任务相关的最小文件集合。
- 不直接重写他人成员工作台；需要影响他人或角色责任线时，写入 `handoffs/<target>/`。
- `team/`、`decisions/`、`risks/` 是公共事实层，修改时要写清依据和影响。
- `views/` 是汇总层，事实来源必须能追溯，不要在视图里创造新事实。
- `codex/` 保存自动化、同步说明和由上游模型生成的公共摘要。
- 冲突或不确定时标为 `待确认`，不要猜测覆盖。

## Safety

- 不写入 secrets、API key、token、密码、私人联系方式或未脱敏外部链接。
- 不提交任何 `*.local.md`、`*.local.json`、`*.private.md`、`*.private.json`、`members/*/private/`，除非该文件是明确命名的可提交模板或 example。
- 不复制具体项目的原始正文或私有材料，只同步公共协作需要的摘要、任务和决策。
- 不使用破坏性 git 命令。

## Validation

- 新增或修改后至少运行一次文本扫描，检查是否误带具体项目名、本地绝对路径或私密字段。
- 发布前按 `codex/pre-push-checklist.md` 执行最小检查。
