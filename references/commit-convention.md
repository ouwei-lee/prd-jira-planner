# Commit 规范

当 Codex 需要为某个已完成任务 ID 创建或建议本地 git commit 时，使用本文件。

## Subject 格式

统一使用：

```text
TASK-001 <type>: <short outcome>
```

示例：
- `TASK-003 feat: add signup OTP verification flow`
- `TASK-007 fix: handle empty state in task list`
- `TASK-011 refactor: simplify weekly report builder`
- `TASK-014 docs: update local worklog usage`

## 允许的 `type`

- `feat`：新增功能
- `fix`：修复缺陷或修正行为
- `refactor`：不改变行为的结构优化
- `docs`：只改文档
- `test`：只改测试
- `chore`：维护、配置、工具链或杂项清理

## 编写规则

- subject 必须以本地任务 ID 开头。
- 整个 subject 保持单行。
- 写“交付结果”，不要写过细的实现过程。
- `type:` 后优先使用小写，除非必须保留专有名词大小写。
- 一个 commit 尽量只归属一个主任务 ID。
- 如果改动跨多个任务，能拆就拆；不能拆时使用主导任务 ID。

## 选择规则

- 新增用户可见能力或新增系统行为时，用 `feat`。
- 修复错误流程、缺陷或错误行为时，用 `fix`。
- 提升结构、可读性、可维护性且不改预期行为时，用 `refactor`。
- 只有文档或使用说明变更时，用 `docs`。
- 只有测试变更时，用 `test`。
- 工具、构建、格式化、配置、清理类改动时，用 `chore`。

## 兜底规则

如果任务标题太空泛，就根据实际改动文件和目标结果生成 subject，并把最终 subject 回写到账本。
