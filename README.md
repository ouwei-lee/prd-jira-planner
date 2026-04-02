# prd-jira-planner

一个面向私有 Jira / 私有 Git 环境的 Codex skill。

一句话说明：
这是一个给前端自己用的工作流助手。你把 PRD 丢给它，它帮你拆需求、估工时、整理 Jira 内容、安排今天做什么、记录完成情况，最后生成周报和绩效总结。

它的目标不是直接接管外部系统，而是提供一套稳定的工作流：
- 读取 PRD
- 拆解任务
- 统计工时
- 准备录入 Jira 的内容
- 生成按天执行计划
- 支持按角色分工推进
- 用本地任务 ID 跟踪完成情况
- 基于 git commit 形成周报、绩效总结、季报、年报

当前版本采用“零配置全局工作台”模式：
- skill 全局安装
- 项目仓库保持干净
- 所有流程数据默认写入 `${CODEX_HOME:-$HOME/.codex}/memories/prd-jira-planner`
- 如果你没特别声明角色，默认按前端个人模式工作

## 快速开始

最短上手只要 5 步：

1. 安装 skill 到：

```text
~/.codex/skills/prd-jira-planner
```

2. 初始化默认全局工作台：

```bash
~/.codex/skills/prd-jira-planner/scripts/init_workbench.sh
```

3. 重启 Codex。

4. 进入任意项目仓库后直接使用：

```text
切项目：~
开工：<PRD内容>
今日日程
```

如果你已经完成某个任务：

```text
完工：TASK-003
```

如果你要看本周完成：

```text
周报
```

如果你这一周做了多个项目：

```text
周报：本周全部项目
```

如果你要准备月度或季度绩效：

```text
绩效总结
绩效总结：近三个月
```

## 你平时到底怎么用

如果你是前端，最常见就是这 5 句话：

1. `切项目：~`
作用：把当前仓库登记成一个项目，并切过去。

2. `开工：<PRD内容>`
作用：把需求拆成任务、估工时、整理成适合录入 Jira 的结构。

3. `今日日程`
作用：告诉你今天先做什么、依赖谁、做完交给谁。

4. `完工：TASK-003`
作用：把这个任务标完成；如果当前仓库有代码改动，还会按约定帮你生成本地 commit。

5. `周报` / `周报：本周全部项目` / `绩效总结：近三个月`
作用：把你这段时间做过的内容整理成可以直接改一改就发出去的总结。

## 一个完整例子

假设你这周在做两个项目：
- 项目 A：活动页报名流程
- 项目 B：用户中心优惠券页

你可以这样用：

1. 先进入项目 A 的仓库：

```text
切项目：~
开工：活动页报名流程 PRD：需要支持手机号报名、短信验证码、报名成功页、异常提示。
```

你会拿到的结果通常包括：
- 前端可执行任务拆解
- 每个任务的预估工时
- 可录入 Jira 的 Story / Task 内容
- 今天先做什么

2. 开始做当天任务：

```text
今日日程
```

它可能会告诉你：
- 先做报名页 UI 和表单校验
- 再接短信验证码接口
- 最后补异常态和成功态

3. 做完一个任务后记账：

```text
完工：TASK-001
```

如果你今天不想提交代码，只想记状态：

```text
记账：TASK-001
```

4. 再切到项目 B，继续同样流程：

```text
切项目：~
开工：用户中心优惠券页 PRD：支持列表、筛选、空态、失效态展示。
今日日程
```

5. 到周五时，直接汇总：

```text
周报：本周全部项目
```

你会拿到类似这种结果：

```markdown
本周完成：
- 项目 A：完成活动页报名主流程、验证码交互和成功页展示。
- 项目 B：完成优惠券列表页、筛选逻辑和空态处理。

公共支持 / 流程事项：
- 补齐了通用表单校验逻辑，后续页面可以复用。
```

6. 到月底或季度述职时：

```text
绩效总结：近三个月
```

你会拿到类似这种结果：

```markdown
本期主要产出：
- 项目 A：独立完成活动页报名前端交付，支持按期提测。
- 项目 B：完成优惠券页重构，补齐空态和失效态。

项目价值：
- 缩短了活动页上线准备时间。
- 提升了优惠券页的稳定性和可维护性。

协作推进：
- 推动后端补齐接口字段定义。
- 协助测试整理核心回归场景。

沉淀/改进：
- 抽了通用表单校验逻辑，后续页面可复用。
```

## 常见问题

### 1. `切项目：~` 是什么意思？

就是“把我当前所在的仓库当成一个项目”。
第一次用时，它会优先读取当前仓库的 `package.json.name` 作为项目名；没有的话就用当前目录名。

### 2. `开工：<PRD内容>` 一定要贴完整 PRD 吗？

不一定。你可以贴：
- 一段 PRD 文字
- 一段需求摘要
- 一组截图
- 一个页面链接里的关键内容

只要信息够它拆任务就行。

### 3. `周报` 和 `周报：本周全部项目` 区别是什么？

- `周报`：默认看本周完成；如果这一周涉及多个项目，可以按项目汇总。
- `周报：本周全部项目`：明确要求扫描这一周所有相关项目，再统一输出。

### 4. `绩效总结` 默认总结多久？

默认优先按最近完整自然月理解。
如果你要季度述职，直接说：

```text
绩效总结：近三个月
```

或者更明确：

```text
绩效总结：2026-01-01 到 2026-03-31
```

### 5. 它会不会把流程文件写进项目仓库？

默认不会。
这些账本和汇报文件默认写在：

```text
${CODEX_HOME:-$HOME/.codex}/memories/prd-jira-planner
```

## 适用场景

适合这些环境：
- Jira 是私有部署，无法直接通过公网 MCP 访问
- Git 是私有部署，或不希望把流程文件放进项目仓库
- 希望在多个项目之间复用同一套任务拆解和汇报流程
- 希望长期沉淀周报、绩效总结、季报、年报
- 自己主要负责前端，需要一套围绕个人交付的执行和汇报流程
- 同一周可能同时推进多个项目，希望统一出一份周报
- 绩效总结往往跨 2 到 3 个月，希望按时间窗自动汇总

## 核心能力

- PRD 拆解：把网页、截图、图片形式的 PRD 拆成可执行任务
- 工时估算：给出前端可执行任务的人天/半天估算
- Jira 准备：整理可直接录入 Jira 的结构化字段
- 日计划：按任务依赖和优先级给出今天应做内容
- 角色视角：支持按前端、后端、测试等角色筛选任务、查看阻塞和交接
- 固定角色模板：支持“我是前端 / 我是后端 / 我是测试 / 我是产品”这类稳定输出
- 本地任务主键：使用 `TASK-001` 这类任务 ID 做统一跟踪
- Git 关联：任务完成后生成规范 commit，并回填到账本
- 周报：默认只输出 `本周完成`
- 绩效总结：从任务、Jira、commit、提测记录里提炼个人产出
- 季报 / 年报：跨项目聚合历史产出

## 目录结构

```text
prd-jira-planner/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── commit-convention.md
│   ├── local-ledger.md
│   ├── output-contract.md
│   └── workspace-mode.md
├── scripts/
│   ├── init_workbench.sh
│   └── detect_project_name.py
└── assets/
    └── workbench-template/
```

说明：
- `SKILL.md`：skill 主说明和触发描述
- `references/`：补充规则、输出格式、工作台模式
- `references/role-workflow.md`：角色视角和固定模板规则
- `scripts/init_workbench.sh`：初始化默认全局工作台
- `scripts/detect_project_name.py`：读取当前仓库项目名
- `assets/workbench-template/`：默认全局工作台模板

## 安装方式

推荐安装到：

```text
~/.codex/skills/prd-jira-planner
```

最简单的方式：
1. 把这个目录推到你自己的 Git 仓库
2. 在目标电脑上 clone 或复制到 `~/.codex/skills/prd-jira-planner`
3. 重启 Codex

安装完成后，Codex 就能识别 `$prd-jira-planner`。

## 默认全局工作台模式

这个 skill 默认不把流程文件写进项目仓库。

推荐先初始化默认全局工作台：

```bash
~/.codex/skills/prd-jira-planner/scripts/init_workbench.sh
```

默认会写入：

```text
${CODEX_HOME:-$HOME/.codex}/memories/prd-jira-planner
```

初始化后默认目录大致如下：

```text
~/.codex/memories/prd-jira-planner/
├── workspace.yaml
├── projects/
├── reports/
│   ├── quarterly/
│   └── yearly/
├── COMMANDS.md
├── README.md
├── collect_git_activity.sh
└── commit-message-template.md
```

这个全局目录保存：
- 项目注册信息
- 每个项目的任务账本
- 周报、绩效总结、季报、年报
- commit 关联记录

## 推荐使用方式

在任意项目仓库目录中：
1. 切换到当前项目
2. 默认按前端视角开始 PRD 拆解和日常执行

例如：

```text
切项目：~
开工：<PRD内容>
今日日程
```

`切项目：~` 的规则：
- 首次使用时优先读取当前仓库的 `package.json.name`
- 如果没有 `package.json` 或没有 `name` 字段，则使用当前目录名
- 当前仓库路径会记录为该项目的 `repo_path`

## 常用暗号

默认全局工作台里已经自带一份 `COMMANDS.md`，常用命令如下：

- `切项目：项目名`
- `切项目：~`
- `项目列表`
- `开工：<PRD内容>`
- `今日日程`
- `今日日程：前端`
- `切角色：测试`
- `我是前端`
- `按角色排 5 天计划`
- `完工：TASK-003`
- `记账：TASK-003`
- `补录：TASK-003`
- `周报`
- `周报：本周全部项目`
- `绩效总结`
- `绩效总结：近三个月`
- `季报：2026Q1`
- `年报：2026`

默认规则：
- 任务主键只认本地任务 ID
- `完工：TASK-xxx` 默认会创建本地 commit
- `周报` 默认只输出 `本周完成`
- 如果一周涉及多个项目，`周报` 可以默认按项目分组汇总
- `绩效总结` 支持最近完整自然月、近两个月、近三个月或自定义时间窗
- 如果没指定角色，默认按前端视角输出
- 如果设置了当前角色，日程和账本会优先按该角色视角输出
- 如果你说“我是前端/后端/测试/产品”，默认使用固定角色模板输出

## Commit 规范

默认 commit message 格式：

```text
TASK-001 <type>: <short outcome>
```

例如：

```text
TASK-003 feat: add signup OTP verification flow
TASK-007 fix: handle empty state in task list
```

支持的 `type`：
- `feat`
- `fix`
- `refactor`
- `docs`
- `test`
- `chore`

详细规则见：
- [references/commit-convention.md](./references/commit-convention.md)

## 汇报输出

默认支持四类汇报：

- 周报
  - 默认只写 `本周完成`
- 绩效总结
  - 默认按个人前端产出、推进价值、沉淀来写
- 季报
  - 按项目聚合季度完成内容
- 年报
  - 聚合全年项目产出和能力沉淀

详细格式见：
- [references/output-contract.md](./references/output-contract.md)

## 适合的仓库拆分方式

建议分成两个仓库：

1. `skill repo`
   - 就是当前这个 `prd-jira-planner/`
   - 用来分发和安装 skill

2. `workbench repo`
   - 例如 `~/.codex/memories/prd-jira-planner`
   - 用来保存你的项目账本和历史汇报

这样做的好处：
- skill 可以跨电脑复用
- workbench 是你的长期资产
- 项目仓库保持干净

## 升级

- 升级 skill 时，默认不会自动迁移或覆盖你的 workbench 数据。
- 你的历史数据默认保存在：

```text
${CODEX_HOME:-$HOME/.codex}/memories/prd-jira-planner
```

- 更新 skill 后，建议保留这个目录不动。

## 迁移到新电脑

1. 安装 Codex
2. 把这个 skill 仓库放到 `~/.codex/skills/prd-jira-planner`
3. 把你的 `~/.codex/memories/prd-jira-planner` 同步到新电脑
4. 重启 Codex
5. 在项目目录里执行：

```text
切项目：~
```

## 当前状态

当前 skill 已支持：
- 全局安装
- 零配置全局工作台模式
- 多项目管理
- 周报 / 季报 / 年报
- commit 规范

如果后续需要接内网 Jira API 或私有 Git 服务，可以在这套 skill 之上继续扩展。
