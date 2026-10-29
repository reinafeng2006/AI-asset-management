# AI Use, Finance, and Environmental Impact

A Sustainability and Computing team project comparing **different levels of AI use in an actual European company**. We will assess financial and environmental effects separately, without assuming AI is beneficial or that an equilibrium exists.

## Start here

- [Current project brief](project/brief.md)
- [Decisions and open questions](project/decisions.md)
- [Initial stage contract — unapproved draft](project/stages/step-1-contract.yaml)
- [English workflow guide](en/README.md)
- [English operating instructions](en/AGENTS.md)
- [English workflow configuration](en/research-workflow.yaml)
- [Step 1: defining and choosing the question](en/docs/step-1.md)
- [English templates](en/templates/)

**Current status:** Step 1, candidate-question refinement. The company, application, and definition of AI-use levels remain open. No substantive research is authorized before approval of the initial contract.

## Team language and layout

Use English for team discussion and all files in `project/`. Reuse the existing English workflow in `en/`; keep one shared set of project records at the repository root in `project/`.

The Chinese workflow remains the original rule reference. Its English counterpart expresses the same rules; language selection does not change scope, budgets, or approval requirements. The GitHub repository name is retained, but the current project has moved beyond the earlier synthetic-company asset-management study.

For an agent starting here:

```text
Read AGENTS.md, then use en/AGENTS.md, en/research-workflow.yaml,
en/docs/shared-controls.md, and the applicable English stage specification.
Read project/brief.md, project/decisions.md, and existing contracts first.
Keep shared project records in project/ and write in English.
Ask one unanswered multiple-choice question at a time.
Do not start substantive research before the initial contract is approved.
```

## Original workflow documentation

<details>
<summary>Chinese reference — original workflow README</summary>

# 研究工作流

用于研究与学习项目的可复用多智能体工作流：固定阶段目标、独立核验、质量门槛，以及受预算约束的修正和前序阶段复查。

**版本：v0.8；Step 1–6 已校准，具体项目规则仍须批准。** 包含已批准的六阶段规则及跨阶段共享控制，保持中英文同步。仓库提供说明和模板，不是可执行的编排服务或实时资源监控器。

## 语言与版本

主目录为中文权威版本；[英文参考版](en/README.md)保留同一套规则。文件名、配置键、ID 和状态值保持英文。英文版不独立修改规则；同步关系见 [语言政策与术语](docs/language-policy.md) 和 `translation-manifest.json`。工作流说明语言不限制项目产出的语言。

## 最简启动流程

1. 在 GitHub 点击 **Use this template** 创建新项目仓库，再在支持读取项目文件的 agent 环境中打开新项目。成果保存在新仓库，不与通用模板混杂。
2. 放入已有资料，或提供可访问的文件路径／链接。无需手动填写全部模板，也不必重新校准六个阶段。
3. 粘贴下面的启动指令。agents 先读取材料、判断进入阶段并提出第一段工作计划；你批准后才开展实质研究。

### 可复制的启动指令

```text
请按本项目的 AGENTS.md、research-workflow.yaml 和
docs/shared-controls.md 初始化研究项目，并读取适用阶段的规范。

我的研究主题／问题：[填写]
目前已有：[宽泛想法／候选问题／已确定问题／已有协议或结果]
希望项目最终带来：[可列多个目标，无需排序；不确定也可以]
已有材料：[文件路径或链接；没有则写无]
已知交付要求、截止日期及限制：[填写；未知可留空]
预算硬上限：[如有请填写；没有则请 agents 提议]

先读取已有材料，记录采用的工作流提交版本。
根据已有成果确定进入阶段，只补缺失前提，不从头重复。
先说明当前环境能支持哪些独立核验、资源统计、暂停和保存能力。
然后建立项目说明，提出第一段工作的范围、预期产出、质量门槛、
角色分工、预算和停止条件，组成一个决策包供我批准。

只对尚未明确的信息一次问一个选择题，允许自定义或组合答案。
复用有效授权和证据；初始计划批准前不开展实质研究。
```

### 你提供什么，agents 读取和整理什么

| 事项 | 你的输入 | agents 的工作 |
| --- | --- | --- |
| 主题与起点 | 想研究什么，已有到哪一步 | 判断进入阶段，识别缺失前提 |
| 目标 | 希望获得的价值，可多项、不排序；可先不确定 | 澄清成功标准、提出可选成果，由你选择 |
| 材料与访问 | 文件或链接，以及必要访问权限 | 读取已有项目说明、协议、结果、决定与核验记录；整理版本和可复用证据 |
| 交付与限制 | 已知接收方要求、期限、数据／工具限制 | 映射到研究设计及验收要求；未知项保持未决 |
| 预算 | 已知硬上限；没有则请 agents 提议 | 提出时间、token、调查范围及理由，由你批准 |
| 项目记录 | 无需逐份填写模板 | 按需建立项目说明、契约、授权、检查、资源及决策记录 |

agents 应先读取 `AGENTS.md`、`research-workflow.yaml`、`docs/shared-controls.md`，再按当前阶段读取相应规范和模板，并优先复用已有项目记录，只问尚未回答的问题。“自动读取”以已获访问权限和明确启动指令为前提；单独发送仓库链接不会自动加载文件或执行流程。私有仓库无法访问时，需要连接账户或提供本地副本。

已有项目可复制 `research-workflow.yaml`、`docs/` 和 `templates/`，并把 `AGENTS.md` 的相关规则合并到原有指令中，不覆盖原有指令。英文项目可使用 `en/` 下对应的配置、文档和模板；启动时相应调整指令中的路径。记录实际采用的提交版本，不仅记录 README 版本号。

### 运行环境限制

仓库提供规范和记录模板，不会自动创建 agent、强制执行预算或启动后台任务。

| 控制 | 仓库已规定 | 运行环境还需支持 |
| --- | --- | --- |
| 独立核验 | 作者不能独立验收自己的产物 | 独立 agent 或其他独立审阅者；同一 agent 换角色不算独立核验 |
| 资源统计 | 汇总所有角色、重试、修正和审查成本 | token／费用遥测；缺失时只能明确标注估算 |
| 实时暂停 | 速率、预算、无进展等停止规则 | 持续监测、超时及取消能力；文档不能强制中断正在运行的调用 |
| 并行预算与去重 | 启动前预留，避免重复派发与超额承诺 | 协调者串行处理预留和派发，或支持原子操作的共享预算记录 |
| 保存与恢复 | 保存成果、版本和累计用量，仅重跑失效部分 | 持久文件存储；运行中计算能否续跑取决于实现 |
| 定期维护 | 明确授权、期限、累计预算和续期规则 | 调度器；复制仓库不会自动启动监测或维护 |

缺少能力时，agents 应先说明限制，提出小批次、串行执行、人工检查点或独立审阅替代方案，由你批准。估算不是实际测量，规范不是技术强制；无法合理约束资源风险时不启动对应任务。已有授权仅在记录边界和条件内复用，未覆盖变更仍由你决定；定稿或收尾不自动授权实际提交／发布。

## 角色

| 角色 | 责任 | 存在理由 |
| --- | --- | --- |
| 协调者（Coordinator） | 契约、分工、依赖、预算及阶段转换 | 保持工作一致，限制无效循环 |
| 研究者／产出者（Researcher / Producer） | 证据、分析、交付物、自查和修正 | 负责实质产出 |
| 独立核验者（Verifier） | 按固定标准独立核查 | 将产出与验收分离 |
| 质疑者（Challenger） | 检查假设、反例和竞争解释 | 发现清单以外的概念问题 |
| 方法专家（Methods specialist） | 领域、统计、数学或计算方法 | 按需提供技术深度 |

详细责任、原则和反应见 [配置](research-workflow.yaml)。

## 阶段与规则

1. [Step 1：定义并选择研究问题](docs/step-1.md)：不同输入进入同一流程的不同阶段。
2. [Step 2：方法比较与协议定稿](docs/step-2.md)：形成可进入实施的协议。
3. [Step 3：实施准备与小规模端到端验证](docs/step-3.md)：复用有效证据，只验证新增或失效部分。
4. [Step 4：正式执行与预先规定的分析](docs/step-4.md)：分层复核结果及解释边界。
5. [Step 5：研究综合与交付定稿](docs/step-5.md)：按项目综合与交付，分级处理问题，定稿不自动授权发布。
6. [Step 6：必要交付、归档与收尾](docs/step-6.md)：满足接收方要求，按获批标准收尾，可选后续不阻碍完成。

每阶段采用产出 → 自查 → 独立核验 → 诊断 → 修正 → 复核的有界循环。决策就绪、科学证据核验与人类授权分别记录。严谨的负面或不确定结果也可能满足研究目标；批准继续不会将未决问题变为已通过。

达到资源或停滞触发条件时，区分执行问题、前序假设缺陷和工作量低估；只提出必要的前序修正，保留版本并重验受影响部分。不因预算不足降低标准，不因换阶段重复有效测试。

初始的三轮修正、连续两轮无进展、80% 预算检查点仍只是提案。具体限额和规则须按项目批准。

## 文件与模板

- `research-workflow.yaml`：结构化角色和阶段政策索引。
- `AGENTS.md`：智能体操作指令。
- [校准记录](docs/calibration-decisions.md)：已批准设计决定与待定项。
- [项目说明](templates/project-brief.md)、[阶段契约](templates/stage-contract.yaml)、[核验报告](templates/verification-report.md)、[前序复查](templates/upstream-review.md)、[决策记录](templates/decision-log.md)。
- [方法比较](templates/method-comparison.md)、[有限测试](templates/pilot-check.md)、[研究协议](templates/research-protocol.md)。
- [Step 3 计划](templates/step-3-plan.yaml)及[验证记录](templates/step-3-report.md)。
- [Step 4 计划](templates/step-4-plan.yaml)及[结果包](templates/step-4-results.md)。
- `templates/evidence-ledger.csv`：稳定英文列名的证据台账；字段含义见语言政策。

每个项目从模板建立 `project/brief.md`、`project/stages/`、`project/reviews/`、`project/artifacts/` 和 `project/decisions.md`，记录采用的模板提交版本。Step 1–6 规则已校准，项目预算仍须批准；具体交付与收尾标准按项目批准。

使用 [Step 5 计划](templates/step-5-plan.yaml) 和 [交付包](templates/step-5-delivery.md)。Step 4 核验结果，Step 5 审查新增综合与表述；有效证据直接复用。

使用 [Step 6 计划](templates/step-6-plan.yaml) 和 [交接包](templates/step-6-handoff.md)。实际提交必须明确授权准确版本与动作；准备、授权、提交、接收确认、收尾和维护启动分别记录。

各阶段同时遵循[共享控制](docs/shared-controls.md)，使用授权记录、统一检查记录、任务启动和角色分工模板。已有授权仅在记录的边界内复用，人类保留决策权。

</details>
