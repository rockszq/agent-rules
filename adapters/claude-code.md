# Claude Code 适配

## 注入位置

| 文件 | 说明 |
|---|---|
| `~/.claude/CLAUDE.md` | 用户级，所有项目生效 |
| `<项目>/CLAUDE.md` | 项目级，优先级更高 |

Claude Code 每个会话都会全文注入 `CLAUDE.md`，常驻内容对成本最敏感；建议只放 `rules.md` 的核心段，依据与适配细节留在仓库里按需查阅。

## 本地尾句

`rules.md` 的 `{{LOG_TARGET}}` 替换为：**PR 描述或交付说明**。

## 同步

```bash
python tools/sync.py --tool claude-code --out ~/.claude/CLAUDE.md
```

## 注意事项

- 项目级 `CLAUDE.md` 与用户级同时生效，冲突时项目级优先；两个文件不要重复写同一规则。
- Claude Code 的 `/clear` 会重置会话但不重置 `CLAUDE.md`，常驻规则改完后下一个会话即生效，无需重启。
- 与 WorkBuddy / Codex 的共同核心逐字一致，只有本地尾句不同。
