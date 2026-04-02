# prd-jira-planner

一个面向私有 Jira / 私有 Git 环境的 Codex skill。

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
