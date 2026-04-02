# 输出约定

当用户要求结构化交付物、Jira 导入数据、按天执行计划细节，或周报、绩效总结、季报、年报时，使用本文件。

默认规则：
- 自然语言说明优先使用中文。
- `json` / `yaml` 结构中的键名默认保持英文，方便导入和二次处理。
- 如果项目方字段规范明确要求英文内容，或用户明确要求英文，再切换对应字段值。
- 如果用户没有声明角色，默认按前端个人视角组织结果。

## 需求摘要

建议包含：
- `objective`
- `target_users`
- `key_flows`
- `constraints`
- `out_of_scope`
- `unresolved_questions`

## 任务拆解

优先使用这个层级：
- Epic：大的功能域或横向工作流
- Story：面向用户、可测试的切片
- Task：具体实现、测试、发布、埋点或文档动作

每个 issue 建议包含：
- `issue_type`
- `summary`
- `description`
- `acceptance_criteria`
- `priority`
- `estimate`
- `owner_role`
- `collaborator_roles`
- `dependencies`
- `handoff_to`
- `handoff_notes`
- `labels`
- `source_refs`

## 按天计划

每一天建议包含：
- `day`
- `goal`
- `items`
- `owner`
- `owner_role`
- `risks`
- `blocked_by`
- `handoff_targets`
- `definition_of_done`

## 角色视角输出

当用户要求“我是前端/后端/测试/产品”“只看某个角色”“按角色安排”时，建议增加：
- `current_role`
- `today_focus`
- `ready_tasks`
- `blocked_tasks`
- `blocked_by_roles`
- `done_criteria`
- `handoff_queue`
- `task_ids`

面向人的可读版，优先使用这种结构：

```markdown
当前角色：前端

今天要做：
- ...

前置依赖：
- ...

完成标准：
- ...

做完交给谁：
- ...

风险/阻塞：
- ...

相关任务：
- TASK-001 ...
```

## 周报

默认周报部分：
- `this_week_completed`

可选部分：
- `in_progress`
- `blockers_and_risks`
- `next_week_plan`
- `highlights`
- `coordination_needed`
- `notes`

结构化周报建议至少包含：
- `report_window`
- `report_scope`
- `projects`
- `this_week_completed`

如果用户要求按角色汇总，可增加：
- `role_views`

只有用户明确要求时才加这些字段：
- `in_progress`
- `blockers_and_risks`
- `next_week_plan`
- `highlights`

面向人的可读版，优先使用这种中文结构：

```markdown
本周完成：
- ...
```

只有用户明确要求时，才同时准备管理视角版和执行视角版。

如果周报涉及多个项目，建议优先按这个结构组织：

```markdown
本周完成：
- 项目 A：...
- 项目 B：...

公共支持 / 流程事项：
- ...
```

## 绩效总结

默认绩效总结部分：
- `period`
- `report_scope`
- `projects`
- `role`
- `key_deliveries`
- `project_impact`
- `collaboration`
- `process_improvements`
- `growth`

可选部分：
- `risk_takeover`
- `reusable_assets`
- `evidence`

面向人的可读版，优先使用这种中文结构：

```markdown
本期主要产出：
- ...

项目价值：
- ...

协作推进：
- ...

沉淀/改进：
- ...
```

写法规则：
- 先写结果，再写动作。
- 优先写“我完成了什么”“我推进了什么”“我沉淀了什么”。
- 证据优先来自任务 ID、Jira key、commit、提测记录。
- 如果涉及多个项目，先按项目分组，再归并公共支持和流程沉淀。
- 输出里要明确写时间范围，例如 `2026-01-01 ~ 2026-03-31` 或 `近三个月`。

## 季报

默认季报部分：
- `quarter`
- `projects`
- `key_outcomes`

可选部分：
- `cross_project_themes`
- `process_improvements`
- `supporting_work`

面向人的可读版，优先使用这种中文结构：

```markdown
本季度完成：
- 项目 A：...
- 项目 B：...

重点产出：
- ...
```

## 年报

默认年报部分：
- `year`
- `major_projects`
- `key_outcomes`
- `capability_growth`

可选部分：
- `cross_team_support`
- `process_improvements`
- `highlights`

面向人的可读版，优先使用这种中文结构：

```markdown
本年度完成：
- ...

重点项目：
- ...

能力成长/沉淀：
- ...
```

## Jira 可用 JSON 结构

```json
{
  "project_key": "ABC",
  "plan_window": {
    "start": "2026-03-30",
    "end": "2026-04-03"
  },
  "epics": [
    {
      "summary": "账号注册流程",
      "description": "交付完整的注册与验证能力。",
      "priority": "P1",
      "labels": ["prd-import"],
      "stories": [
        {
          "summary": "用户可通过邮箱 OTP 完成注册",
          "description": "实现 PRD 中定义的注册流程。",
          "acceptance_criteria": [
            "用户可在约定时限内收到 OTP",
            "OTP 验证成功后可完成注册"
          ],
          "priority": "P1",
          "estimate": "2d",
          "owner_role": "backend",
          "collaborator_roles": ["frontend", "qa"],
          "dependencies": [],
          "handoff_to": ["frontend"],
          "handoff_notes": "后端接口和字段稳定后交给前端联调",
          "tasks": [
            {
              "summary": "实现注册 API 和持久化改动",
              "description": "完成后端接口与数据模型调整。",
              "acceptance_criteria": [
                "接口通过集成测试",
                "用户记录能正确保存必需字段"
              ],
              "priority": "P1",
              "estimate": "1d",
              "owner_role": "backend",
              "collaborator_roles": [],
              "dependencies": [],
              "handoff_to": ["frontend"],
              "handoff_notes": "接口文档确认后通知前端接入",
              "labels": ["backend"]
            },
            {
              "summary": "完成注册页接入与联调",
              "description": "前端接入 OTP 注册接口并完成页面交互。",
              "acceptance_criteria": [
                "用户可在前端页面完成 OTP 输入和提交",
                "错误提示和成功态符合 PRD 要求"
              ],
              "priority": "P1",
              "estimate": "1d",
              "owner_role": "frontend",
              "collaborator_roles": ["backend"],
              "dependencies": [
                "实现注册 API 和持久化改动"
              ],
              "handoff_to": ["qa"],
              "handoff_notes": "联调完成后交给测试回归",
              "labels": ["frontend"]
            }
          ]
        }
      ]
    }
  ],
  "daily_plan": [
    {
      "day": "2026-03-30",
      "goal": "完成注册流程后端基础能力",
      "items": [
        "实现注册 API 和持久化改动"
      ],
      "owner": "backend",
      "owner_role": "backend",
      "risks": [
        "OTP 服务提供方尚未最终确认"
      ],
      "blocked_by": [],
      "handoff_targets": ["frontend"],
      "definition_of_done": "接口合并完成且集成测试通过"
    }
  ],
  "role_plan": {
    "current_role": "frontend",
    "today_focus": [
      "完成注册页接入与联调"
    ],
    "ready_tasks": [
      "TASK-002"
    ],
    "blocked_tasks": [],
    "blocked_by_roles": [],
    "done_criteria": [
      "注册页可完成 OTP 输入与提交",
      "异常提示和成功态符合 PRD 要求"
    ],
    "handoff_queue": [
      {
        "to_role": "qa",
        "items": [
          "联调完成后提测注册主流程"
        ]
      }
    ],
    "task_ids": [
      "TASK-002"
    ]
  },
  "weekly_report": {
    "report_window": {
      "start": "2026-03-30",
      "end": "2026-04-03"
    },
    "this_week_completed": [
      "完成注册 API 和持久化改动",
      "补齐注册接口集成测试"
    ],
    "role_views": [
      {
        "role": "backend",
        "completed": [
          "完成注册 API 和持久化改动"
        ]
      },
      {
        "role": "qa",
        "completed": [
          "补齐注册接口集成测试"
        ]
      }
    ]
  },
  "quarterly_report": {
    "quarter": "2026Q1",
    "projects": [
      {
        "project": "增长注册项目",
        "completed_outcomes": [
          "交付注册 OTP 后端流程",
          "完成注册链路集成测试"
        ]
      }
    ],
    "key_outcomes": [
      "交付核心注册后端能力",
      "建立可复用的本地任务跟踪与汇报流程"
    ]
  },
  "yearly_summary": {
    "year": "2026",
    "major_projects": [
      "增长注册项目",
      "内部交付流程建设"
    ],
    "key_outcomes": [
      "完成多个产品交付方向的落地",
      "建立可复用的私有环境工作跟踪机制"
    ],
    "capability_growth": [
      "提升需求拆解与执行跟踪能力",
      "提升基于 commit 的汇报纪律"
    ]
  }
}
```

## 编写规则

- `summary` 要足够短，适合直接作为 Jira 标题。
- `description` 保持结构化，至少覆盖背景、范围、预期产出。
- 验收标准写成可验证结果，不写空泛目标。
- `owner_role` 要明确到具体角色，例如 `frontend`、`backend`、`qa`。
- 如果任务存在交接，补 `handoff_to` 和 `handoff_notes`，避免只写依赖不写交付关系。
- 当用户指定角色时，优先返回 `role_plan`，不要先展开完整团队计划。
- 用 `source_refs` 保留和 PRD 章节、截图、URL 的可追踪关系。
- 如果项目采用更扁平的 Jira 模型，可以压平层级，但尽量保留相同字段语义。
- 周报优先写结果，不要堆低价值动作日志。
- 绩效总结优先写个人交付、推进价值和复用沉淀，不要只写“参与了什么”。
- 默认只写已完成结果，除非用户明确要求更多栏目。
- 季报、年报先按项目归类，再抽象共同主题。
