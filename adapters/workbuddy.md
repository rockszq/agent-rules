# WorkBuddy 适配

## 注入位置

| 层级 | 文件 | 上限 | 说明 |
|---|---|---|---|
| 用户级（每轮注入） | `~/.workbuddy/user-<id>-personal/MEMORY.md` | 4,000 字符 | 超出被静默截断，建议留 5% 余量 |
| 项目级 | `<项目>/AGENTS.md` | 8,000 字符 | 项目规则，优先级高于用户级 |
| 项目级 | `<项目>/.workbuddy/memory/MEMORY.md` | 10,000 字符 | 与 `AGENTS.md` 并行注入 |

## 本地尾句

`rules.md` 的「记入工作日志」在 WorkBuddy 对应：**当日流水**。

WorkBuddy 的当日流水位于 `<项目>/.workbuddy/memory/YYYY-MM-DD.md`，跨项目通用。

## 接入方式

**推荐**：把仓库链接交给 AI，让它按需读取。

```text
读 https://github.com/rockszq/agent-rules 的 rules.md，按其中 §4 的要求执行本次任务。
```

若需要常驻生效（每轮自动注入），把 `rules.md` 正文粘贴进
`~/.workbuddy/user-<id>-personal/MEMORY.md` 的常驻段；改版时手工替换该段，
不要与仓库副本并行维护两份不同内容。

## 预算核对

```powershell
(Get-Content ~/.workbuddy/user-<id>-personal/MEMORY.md -Raw).Length
```

或自行写一个按 UTF-16 码元计数的脚本（平台用 JS `String.length` 比较上限，与 Python `len()` 对星平面字符的计数不同）。

## 平台能力（不属于通用规则）

- 定时任务：`automation` 绑定专用工作目录
- 外部能力：MCP 连接器
- 可复用流程：Skill（`~/.workbuddy/skills/` 与项目 `.workbuddy/skills/`）
- 跨会话知识：外部知识库，读写各有专用工具

这些能力的操作序写在各平台的 Skill 里，`rules.md` 只保留跨平台成立的部分。
