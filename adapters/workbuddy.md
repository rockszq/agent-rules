# WorkBuddy 适配

## 注入位置

| 层级 | 文件 | 上限 | 说明 |
|---|---|---|---|
| 用户级（每轮注入） | `~/.workbuddy/user-<id>-personal/MEMORY.md` | 4,000 字符 | 超出被静默截断，建议留 5% 余量 |
| 项目级 | `<项目>/AGENTS.md` | 8,000 字符 | 项目规则，优先级高于用户级 |
| 项目级 | `<项目>/.workbuddy/memory/MEMORY.md` | 10,000 字符 | 与 `AGENTS.md` 并行注入 |

## 本地尾句

`rules.md` 的 `{{LOG_TARGET}}` 替换为：**当日流水**。

WorkBuddy 的当日流水位于 `<项目>/.workbuddy/memory/YYYY-MM-DD.md`，跨项目通用。

## 同步

```bash
python tools/sync.py --tool workbuddy --out ~/.workbuddy/user-<id>-personal/MEMORY.md
```

首次接入需手工在目标文件加标记块：

```markdown
<!-- agent-rules:begin -->
（此块由 sync.py 生成，勿手改）
<!-- agent-rules:end -->
```

标记块之外的段落（个人偏好、平台专属约定、私有知识库指针）保持手写，sync 不会触碰。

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
