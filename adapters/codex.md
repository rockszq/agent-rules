# Codex 适配

## 注入位置

| 文件 | 说明 |
|---|---|
| `~/.codex/AGENTS.md` | 用户级全局指南，所有会话生效 |
| `<项目>/AGENTS.md` | 项目级，优先级更高 |

Codex 的 `AGENTS.md` 用 Markdown 标题组织即可，无固定编号体系；`rules.md` 的 `§N` 在新文件中自洽，可直接粘贴。

## 本地尾句

`rules.md` 的 `{{LOG_TARGET}}` 替换为：**方案或交付说明**。

Codex 会话通常以任务包（`agent-tasks/`）或交付说明收尾，检索记录写在那两处，而不是日志文件。

## 同步

```bash
python tools/sync.py --tool codex --out ~/.codex/AGENTS.md
```

## 与 WorkBuddy 的差异

| 项 | WorkBuddy | Codex |
|---|---|---|
| 本地尾句 | 当日流水 | 方案或交付说明 |
| 预算提示 | 4,000 字符硬截断 | 无硬上限，但仍建议控篇幅 |
| 审查委派 | 子代理 / 红队 | 任务包 + 独立审查代理 |

共同核心必须逐字一致，只有本地尾句不同；改动 `rules.md` 后两处同轮同步。
