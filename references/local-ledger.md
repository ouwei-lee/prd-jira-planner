# 本地账本模式

当 Jira 和 Git 是私有部署、Codex 不能直接访问时，使用这个模式。

目标是维护一份 Codex 可持续更新的本地事实源：规划、执行、复盘都围绕这份账本推进；Jira 建单和远端 Git 同步由用户在自己的系统里手动完成。

默认位置：
- `${CODEX_HOME:-$HOME/.codex}/memories/prd-jira-planner`

## 账本职责

需要跟踪：
- PRD 级功能拆解
- 任务拆解与按天分配
- 本地任务 ID 作为主键
- 用户手工创建的可选 Jira key
- commit hash 或粘贴的 `git log`
- 每日完成说明
- 基于结果的周报摘要
- 可复用的绩效素材

不要依赖直接访问 Jira 或 Git。

## 建议字段

顶层字段：
- `project`
- `release_window`
- `active_role`
- `team_roles`
- `role_preferences`
- `tasks`
- `daily_log`
- `weekly_reports`
- `performance_summaries`

每个任务建议字段：
- `id`
- `title`
- `status`
- `owner`
- `owner_role`
- `collaborator_roles`
- `planned_day`
- `commit_type`
- `estimate`
- `acceptance_criteria`
- `dependencies`
- `blocked_by`
- `handoff_to`
- `handoff_notes`
- `commits`
- `commit_message`
- `impact_notes`
- `performance_tags`
- `notes`
- `jira_key`

每条日记账建议字段：
- `date`
- `focus`
- `role`
- `completed_task_ids`
- `planned_task_ids`
- `git_commits`
- `jira_updates`
- `summary`

每条周报建议字段：
- `week_of`
- `report_scope`
- `projects`
- `this_week_completed`
- `role_views`
- `source_task_ids`

每条绩效总结建议字段：
- `period`
- `report_scope`
- `projects`
- `role`
- `key_deliveries`
- `project_impact`
- `collaboration`
- `process_improvements`
- `source_task_ids`

可选的角色偏好字段：
- `role_preferences.default_view`
- `role_preferences.show_blockers_first`
- `role_preferences.show_handoff_first`

## 更新规则

- 即使 Jira key 还不存在，也要先生成本地任务 ID。
- 后续所有动作都以本地任务 ID 作为稳定主键。
- Jira key 只作为可选补充元数据，用户手工建单后再补。
- commit 尽量挂到最具体的任务上。
- 当 Codex 为已完成任务创建 commit 时，subject 必须包含任务 ID。
- 选定的 commit type 和最终 commit message 要回写到账本任务项。
- 账本里的备注优先写短句、事实，不写长篇叙述。
- 周报应该从已完成任务和 commit 证据中推导，而不是靠记忆。
- 跨项目周报要按时间窗从所有项目账本里收集证据，不要只从当前活跃项目推断。
- 绩效总结优先从任务结果、commit、Jira key、提测记录和沉淀物中抽证据，不要只靠回忆。
- 跨月绩效总结要保留时间窗和项目列表，避免后续无法追溯来源。
- 如果用户声明当前角色，写入 `active_role`，后续“今日日程”优先按该角色过滤。
- 如果任务依赖另一个角色交付，显式写 `blocked_by` 或 `handoff_to`，不要只靠自由文本描述。
- 如果用户长期固定某个角色视角，可以把输出偏好写入 `role_preferences`。

## 交互模式

典型流程：
1. 用户提供 PRD。
2. Codex 拆解任务，并把任务写入本地账本。
3. 当天执行时，Codex 基于账本按任务 ID 和角色推荐接下来要做的事。
4. 当用户说某个任务 ID 完成时，Codex 更新账本；如果存在代码变更，也可以为该任务创建本地 commit。
5. 用户按需要自行同步 Jira 和远端 Git。
6. 如果用户补充 commit hash 或 `git log`，Codex 继续把这些记录追加到对应任务，并更新当天日志。
7. 到周五时，Codex 从账本里生成 `本周完成`；如果该周涉及多个项目，默认可以跨项目汇总，也可以按角色拆开汇总。
8. 到月底、季度末或绩效节点时，Codex 从同一份账本里提炼绩效总结草稿。
