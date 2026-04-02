# 默认全局工作台

这个目录是 Codex 存放流程数据的中心工作区。

用途：
- 把任务账本放在项目仓库之外
- 用一套共享流程服务多个项目
- 在一个根目录下统一生成周报、绩效总结、季报、年报

目录说明：
- `workspace.yaml`：全局索引，记录当前项目、项目注册表、周报、绩效总结、季报和年报索引
- `projects/`：每个项目一份账本
- `reports/`：生成的周报、绩效总结、季报和年报
- `collect_git_activity.sh`：从目标仓库导出 git commit 的辅助脚本
- `commit-message-template.md`：任务关联 commit 的 subject 规范
- `COMMANDS.md`：驱动整个流程的常用口令

默认位置：
- `${CODEX_HOME:-$HOME/.codex}/memories/prd-jira-planner`

推荐流程：
1. 先初始化一次默认全局工作台。
2. 在任意项目仓库中使用 Codex。
3. 执行 `切项目：~` 自动注册当前仓库。
4. 让 Codex 把账本和报表都写到这个工作台里。
5. 保持项目仓库本身干净。
6. 当你要写周报或绩效时，可以直接让 Codex 跨项目汇总同一时间窗内的结果。
