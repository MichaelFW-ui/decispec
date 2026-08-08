# Decispec

> Evidence-backed decisions for spec-driven development.

**Decispec** 是一个构建在 GitHub Spec Kit 扩展边界上的 **Evidence-backed Decision
SDD** 第一版。Proposal 保持简洁；凡是依赖现有系统行为、架构、约束或实现
模式的技术选择，都以内联链接跳转到“一决策一文件”的 Decision Record。

Decision 保存源码证据、候选方案、论证、最强反论证、风险、假设、不确定性与
重审条件。后续 Agent 若要翻案，必须创建独立 Challenge、逐条回应原论证，并在
成功推翻时维护双向 supersede 关系。

## 已实现

- 薄 `decispec` Preset：wrap `specify/plan/tasks/analyze`，并给
  `spec/plan/tasks` 模板追加 Decision 约束。
- `decispec` Extension：提供 `decide`、`challenge`、
  `audit-decisions`、`reconcile-decisions` 四个命令。
- Decision 与 Challenge 模板：采用 ADR 的一决策一文件形式，以及 QOC 风格的
  Question / Options / Criteria / Arguments 结构。
- 零第三方依赖的 Python validator：确定性检查链接、证据定位、Git revision、
  accepted body hash、Challenge 与 supersede 双向关系、Proposal/Plan 覆盖。
- 可运行示例和单元测试。

当前 Spec Kit 核心固定使用 `specs/<feature>/spec.md` 作为 specification 输入，
因此本项目把它定义为语义上的 **Proposal**，而没有制造一个核心命令无法消费的
平行文件。Validator 同时兼容 `proposal.md`。这保持了
[Spec Kit 的核心 artifact contract](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)，
也符合 Preset/Extension 不修改 core 的扩展方式。

## 安装

需要 Python 3.11+、已经 `specify init` 的项目，以及 Spec Kit 0.13.3+。
如果你还没有使用过 Spec Kit，先阅读下一节的完整初始化流程。开发阶段从本仓库
本地安装两个组件：

```bash
specify extension add --dev /absolute/path/to/decispec
specify preset add --dev /absolute/path/to/decispec/preset --priority 5
```

确认安装：

```bash
specify extension list
specify preset info decispec
specify preset resolve spec-template
```

Extension 安装命令、配置目录和 hook 模型以
[Spec Kit Extensions reference](https://github.github.com/spec-kit/reference/extensions.html)
为准；Preset 使用官方的 `append`/`wrap` composition strategy，格式见
[Spec Kit Presets documentation](https://github.com/github/spec-kit/blob/main/presets/README.md)。

## 第一次使用 Spec Kit：从空白到第一个 feature

这一节面向从未使用过 Spec Kit 的开发者。已经熟悉 Spec Kit 的读者可以直接跳到
[使用流程](#使用流程)。

### 1. 先理解 CLI 与 Agent 命令的区别

Spec Kit 有两层入口：

- `specify ...` 是在终端执行的 CLI，用来安装、初始化和管理 Spec Kit 本身；
- `speckit.*` 是初始化后交给 AI coding agent 执行的工作流，用来生成和消费
  `spec.md`、`plan.md`、`tasks.md` 等 artifact。

也就是说，通常只在项目初始化和安装插件时直接使用 `specify`。开始设计 feature
以后，应当在 Codex、Claude Code、Copilot 等 Agent 会话中调用工作流，而不是在
shell 里寻找一个名为 `speckit.specify` 的可执行文件。

不同 Agent 会把同一个逻辑命令渲染成不同语法：

| 本文中的逻辑命令 | Codex skills | 常见 slash-command 集成 |
|------------------|--------------|--------------------------|
| `speckit.specify` | `$speckit-specify` | `/speckit.specify` |
| `speckit.plan` | `$speckit-plan` | `/speckit.plan` |
| `speckit.decispec.decide` | `$speckit-decispec-decide` | `/speckit.decispec.decide` |

后文优先使用 `/speckit.*` 表示逻辑命令。使用 Codex 时，把它理解为对应的
`$speckit-*` skill；安装过程会自动生成正确形式，不需要手工转换文件名。

### 2. 安装 Spec Kit

推荐用 `uv` 持久安装官方 PyPI 包：

```bash
uv tool install specify-cli
specify version
```

也可以使用 `pipx install specify-cli`。如果只是临时试用，可以通过 `uvx` 运行，
但经常使用时持久安装更清晰。完整方式和固定 release tag 的安装方法见
[Spec Kit Installation Guide](https://github.github.com/spec-kit/installation.html)。

### 3. 初始化项目并选择 Agent integration

新建项目时：

```bash
specify init my-project --integration codex
cd my-project
```

在已经有代码的仓库中初始化：

```bash
cd existing-project
specify init --here --force --integration codex
```

`--integration codex` 告诉 Spec Kit 把工作流安装为 Codex skills。使用其他 Agent
时替换成它的 integration key，例如 `claude`、`gemini` 或 `copilot`。`--force`
在这里表示允许 Spec Kit 向非空目录合入自己的基础文件；执行前仍应确认工作区中
的重要改动已经保存。

初始化后通常会看到：

```text
.specify/
├── scripts/       # Spec Kit 的确定性辅助脚本
├── templates/     # 核心 artifact 模板
└── ...

.agents/skills/    # Codex integration 生成的 skills
```

这些是工作流基础设施，不是你的 feature 文档。Feature artifact 会在第一次执行
`speckit.specify` 后出现在 `specs/<feature>/`。

### 4. 安装本插件的 Extension 与 Preset

克隆或下载本仓库后，在刚初始化的目标项目里执行：

```bash
specify extension add --dev /absolute/path/to/decispec
specify preset add --dev /absolute/path/to/decispec/preset --priority 5
```

两个组件的职责不同：

| 组件 | 作用 | 为什么不合成一个大组件 |
|------|------|------------------------|
| `decispec` Preset | 增强核心 specify/plan/tasks/analyze 的提示和模板 | Preset 适合改变已有流程 |
| `decispec` Extension | 新增 decide/challenge/audit/reconcile 命令和 validator | Extension 适合增加新能力与 gate |

确认命令和模板已注册：

```bash
specify extension list
specify preset info decispec
specify preset resolve spec-template
```

如果后来切换默认 Agent integration，需要让 Spec Kit 重新为该 integration 注册已
安装的 Extension 和 Preset：

```bash
specify integration use <integration-key>
```

### 5. 建立可引用的 Git baseline

Decision Evidence 使用 Git revision 保存“当时看到的源码”。因此在接受第一条
Decision 前，仓库应当至少有一个 commit：

```bash
git add .
git commit -m "chore: initialize Spec Kit decision workflow"
git rev-parse HEAD
```

草稿期可以暂时写 `WORKTREE`，但 strict audit 会把它视为 warning。不要为了拿到
revision 而把尚未检查的业务改动混入 baseline commit；正常 review 后再提交。

### 6. 一次完整的 feature 工作流

下面以“给已有命令系统增加批量操作”为例。

#### 6.1 一次性建立项目原则（推荐）

在 Agent 中执行：

```text
/speckit.constitution
```

说明项目长期适用的质量要求、测试原则和架构边界。Constitution 是项目级约束，
不是某个 feature 的 Proposal，也不代替 Decision。

#### 6.2 从需求生成 Proposal

```text
/speckit.specify Add typed batch operations to the existing command system
```

Spec Kit 会创建类似：

```text
specs/001-batch-operations/
└── spec.md
```

本插件把这个 `spec.md` 视为 **Proposal**。它应回答“要改变什么、边界是什么、如何
验收”，并在依赖现有系统的技术选择旁放置 Decision link。它不应塞入几页架构
争论。

#### 6.3 调查并建立 Decision

Preset 会要求 Agent 在 specification 阶段发现候选决策。也可以显式执行：

```text
/speckit.decispec.decide \
  Should batch operations reuse the existing executor or introduce a new manager?
```

Agent 应先阅读当前源码和已有 Decision，再创建：

```text
specs/001-batch-operations/decisions/
└── D-001-use-existing-executor.md
```

随后把 Proposal 中的技术选择改成内联链接：

```markdown
Batch operations reuse the existing executor
[D-001](./decisions/D-001-use-existing-executor.md).
```

如果一句话只描述用户需求，通常不需要 Decision。如果它使用“现有系统就是这样”
来排除另一个合理实现，就需要 Decision 和源码证据。

#### 6.4 在 planning 前审计

```text
/speckit.decispec.audit-decisions \
  --spec specs/001-batch-operations
```

或者直接运行确定性程序：

```bash
python3 .specify/extensions/decispec/scripts/decispec.py \
  audit --root . --spec specs/001-batch-operations
```

先修复 error。草稿期可以带着明确的 warning 继续调查，但进入实现 gate 前应使用
`--strict` 清零 warning。

#### 6.5 生成 Plan

```text
/speckit.plan
```

Plan 负责把 Proposal 与 accepted Decision 变成实现结构、接口、验证方式和风险
处理。它必须引用所有相关 Decision。若 planning 阶段发现原决策可能错误，应先
创建 Challenge，不能在 `plan.md` 里静默换方案。

#### 6.6 生成 Tasks 并做跨 artifact 检查

```text
/speckit.tasks
/speckit.analyze
```

Tasks 把 Plan 拆成可执行工作；实现或验证某项既定选择的 task 应携带对应
`[D-NNN]`。Analyze 同时检查 Proposal、Decision、Plan 和 Tasks 是否互相矛盾，
并进行 validator 无法完成的语义检查，例如“这句话是不是漏掉了一个 Decision”。

#### 6.7 实现与对账

```text
/speckit.implement
/speckit.decispec.reconcile-decisions
```

Reconcile 会重新查看 Decision 记录的 revision 与当前 working tree，把证据标记为
`verified`、`stale`、`contradicted` 或 `missing`。如果实现证明原决策不成立，应
创建 Challenge 或 replacement Decision，而不是回头改写历史论证。

最终目录通常是：

```text
specs/001-batch-operations/
├── spec.md                 # Proposal：需求、边界、验收、Decision links
├── decisions/
│   └── D-001-use-existing-executor.md
├── challenges/            # 只有发生正式挑战时才有内容
├── plan.md                # 如何实现并遵守 Decision
└── tasks.md               # 可执行工作与 Decision verification
```

### 7. 什么时候算完成

一个 feature 至少满足下面条件后才应完成：

- Proposal 中依赖现有系统的技术选择都有可解析的 Decision link；
- accepted Decision 的 Evidence 已冻结到 Git revision，body hash 有效；
- Plan 与 Tasks 没有绕过或违反 accepted Decision；
- 没有 open Challenge；
- implementation reconciliation 没有 unresolved stale/contradicted/missing；
- `audit --strict` 返回 0，项目测试通过。

Spec Kit 不会替你决定何时 commit、merge 或发布；这些仍由项目自己的 Git/CI
流程负责。

## 从 OpenSpec 迁移

你把这里的 `spec.md` 称为 Proposal 是完全自然的：[OpenSpec 的 change 目录](https://github.com/Fission-AI/OpenSpec)
本来就有显式的 `proposal.md`。本项目继续在概念层使用 **Proposal** 这个词，但
在磁盘上遵守 Spec Kit 的 `spec.md` contract。

### 概念映射

| OpenSpec 概念/artifact | 本项目中的对应物 | 关键差异 |
|------------------------|------------------|----------|
| `openspec/changes/<change>/proposal.md` | `specs/<feature>/spec.md` | 文件名不同，职责仍是提出本次 change |
| `design.md` | 多个 `decisions/D-NNN-*.md` + `plan.md` | 不再把所有设计理由堆在一个文件；一决策一案卷 |
| change-local delta specs | `spec.md` 中的需求与验收场景 | Spec Kit 第一版流程没有相同的 delta merge 语义 |
| `tasks.md` | `tasks.md` | 本项目额外要求技术 task 回链 Decision |
| `/opsx:apply` 或旧 apply 流程 | `/speckit.implement` | 实现前增加 Plan、Decision audit 和 Challenge gate |
| verify | `analyze` + 测试 + `reconcile-decisions` | 分开检查 artifact 一致性、代码行为与证据漂移 |
| archive | Git 历史 + feature artifact；必要时 promotion 到 `docs/decisions/` | 不自动执行 OpenSpec 式 delta merge/archive |

[OpenSpec 1.0](https://github.com/Fission-AI/OpenSpec/releases/tag/v1.0.0) 使用
action-based workflow（例如 `/opsx:new`、`/opsx:continue`、`/opsx:ff`、
`/opsx:apply`）；更早版本常见的是 proposal/apply/archive 心智模型。无论来自哪一
版，上表都按 artifact 的职责映射，而不是机械替换命令名称。

### 最重要的思维变化

#### Proposal 仍然是入口，但不再承担所有 Why

OpenSpec 项目常把“为什么改”和部分设计解释放在 `proposal.md`/`design.md`。这里的
`spec.md` 仍然提出 change，但每个依赖现有系统的技术判断会跳转到独立 Decision。
Proposal 应当像目录和结论摘要，而不是完整辩论记录。

#### `design.md` 被拆成 Decision 与 Plan

- Decision 回答：面对一个问题，为什么选择 O-2 而不是 O-1/O-3？源码证据是什么？
- Plan 回答：接受这些 Decision 后，具体改哪些组件、接口和测试？

这避免一个大 `design.md` 同时混合架构判断、实现步骤、偶然探索和已经被否决的
方案。

#### 不再通过“重新生成 design”翻案

旧方案如果已经 accepted，新 session 必须读取原 Decision。要改变选择，创建
Challenge，逐条回应原 `R-*`，并在成功时建立 replacement/supersede 关系。历史
不会因为 Agent 又生成了一份更自信的文档而消失。

#### Archive 不是一一对应的阶段

[OpenSpec archive](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md#archive)
会合并 delta specs 并移动 change 目录。本项目第一版不复制这个机制。Feature
artifact 由 Git 保存；只有跨 feature 长期有效的架构约束，才从
`specs/<feature>/decisions/` promotion 到 `docs/decisions/`。Promotion 应保留来源
和 supersede 链，而不是复制后失去身份。

### 推荐迁移步骤

1. 不要批量转换全部 OpenSpec archive。把它保留为只读历史，按需检索。
2. 在同一代码仓库执行 `specify init --here --force --integration <agent>`，再安装本
   Extension 与 Preset。
3. 对正在进行的 change 执行 `/speckit.specify`，以原 `proposal.md`、delta specs
   和已确认需求为输入，生成新的 `spec.md`。
4. 阅读原 `design.md`，按“一个可独立推翻的问题一个文件”拆出 D-*。不要直接把旧
   结论标成 `observed`；必须在当前 Git revision 重新读取源码证据。
5. 把仍然有效的 rejected alternatives、风险和重审条件放入对应 Decision；把实现
   顺序和组件改动放入 `plan.md`。
6. 重新生成 `tasks.md`，不要机械复制旧 task 状态。新 tasks 应反映 Decision
   verification 与 reconciliation。
7. 对 OpenSpec 历史中反复约束多个 change 的决策，可人工整理为
   `docs/decisions/D-NNN-*.md`，并记录原始 artifact 来源。
8. 完成实现后运行 `reconcile-decisions` 和 strict audit；是否删除旧 OpenSpec 配置，
   等迁移后的 feature 完整跑通后再决定。

迁移的目标不是把 `openspec/` 换成 `specs/`，而是把原来隐含在 Proposal、Design、
Agent session 和 archive 中的技术判断，提升为带源码证据、反论证和历史身份的
Decision。

## 使用流程

```text
Intent
  -> Proposal (spec.md + inline D-* links)
  -> Decision discovery / investigation
  -> adversarial audit
  -> Plan -> Tasks -> Implementation
  -> Decision/code reconciliation
```

正常从 `/speckit.specify` 开始。遇到依赖现有系统的技术选择时执行：

```text
/speckit.decispec.decide
```

它会在当前 feature 下创建：

```text
specs/004-feature/
├── spec.md
├── decisions/
│   └── D-001-use-existing-subsystem.md
├── challenges/
├── plan.md
└── tasks.md
```

Proposal 中的选择直接链接到案卷：

```markdown
Batch operations reuse the editor execution subsystem
[D-004](./decisions/D-004-use-editor-execution-subsystem.md).
```

如果要推翻 accepted Decision：

```text
/speckit.decispec.challenge D-004
```

如果 Challenge 成功，旧、新 Decision 必须形成：

```text
D-004 --superseded_by--> D-009
D-009 --supersedes-----> D-004
```

完整协议见 [docs/protocol.md](docs/protocol.md)，可运行示例见
[examples/basic](examples/basic)。

## Evidence 规则

每条 `E-*` / `EC-*` 至少包含：

```text
Type: observed | inferred | assumed
Path: repository-relative path
Symbol: durable symbol name
Lines: navigation hint
Revision: Git commit seen by the author
Claim: narrow claim supported by this evidence
```

`observed` 只能表达源码直接证明的窄事实；由多个事实推出的设计含义必须写成
`inferred`；证据不足则写成 `assumed` 并说明如何验证。行号只是导航，真正的历史
身份由 path + symbol + revision 提供。

草稿可以暂用 `WORKTREE`，但会产生 warning；进入严格 gate 前应冻结为 Git
revision。Accepted Decision 还必须有 body hash：

```bash
python3 .specify/extensions/decispec/scripts/decispec.py \
  hash specs/004-feature/decisions/D-004-title.md
```

将输出放入 `content_hash` 后再设 `status: accepted`。Hash 不包含 front matter，
因此 `challenged_by` 等关系元数据可以追加；论证正文发生变化会被识别为静默改写，
应当改走 Challenge / replacement 流程。

## Deterministic audit

```bash
python3 .specify/extensions/decispec/scripts/decispec.py \
  audit --root . --spec specs/004-feature --strict
```

CI 使用 JSON：

```bash
python3 .specify/extensions/decispec/scripts/decispec.py \
  audit --root . --format json --strict
```

退出码为 `0` 表示通过，`1` 表示存在 error（或 strict 模式下存在 warning），
`2` 表示 CLI 参数/路径错误。校验范围包括：

- `[D-NNN](path)` 是否存在且指向声明相同 ID 的文件；
- accepted/`needs-review` Decision 是否被 Proposal 和 Plan 覆盖；
- Decision/Challenge 所需章节、至少两个 Option、Rationale 的 evidence 引用；
- evidence 的 type/path/symbol/lines/revision/claim 与历史 Git object；
- accepted Decision body hash；
- `challenged_by`、`target`、`supersedes`、`superseded_by` 的双向一致性；
- open Challenge、contradicted/missing evidence 和非法 lifecycle。

Validator **不会**谎称它能理解自然语言。Proposal 是否漏掉了一个“隐藏在普通描述
里的技术决策”，仍由 `/speckit.specify` 与 `/speckit.analyze` 做语义审计；程序只
负责它能够可靠判定的结构事实。

## 开发与验证

```bash
python3 -m unittest discover -s tests -v
python3 scripts/decispec.py audit \
  --root examples/basic --spec specs/001-batch-operations
```

示例故意使用 `WORKTREE` 展示草稿期行为，所以非 strict audit 有两个 warning。
真实项目的 accepted Decision 应使用 commit revision，并在 CI 使用 `--strict`。

## 第一版边界

- 没有加入 Mneme；结构化 Decision 已为后续 constraint compiler 保留输入面。
- 没有做向量检索或 Log4brains UI；普通 Markdown 与 Git 历史是唯一真相源。
- 没有自动改写源码定位。Reconcile 命令要求重新阅读历史 revision 和 working tree，
  对实质变化创建 Challenge，而不是偷偷“修好”旧 Decision。
- 没有 fork Spec Kit core。当前 Extension/Preset manifest 按官方 1.0 schema 和
  0.13.3+ command-token 约定编写。
