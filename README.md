# Agent Rules

跨工具的 AI 编程代理工程纪律。一套规则，多端同步，有据可查。

## 解决什么问题

常驻规则文件有三个失效模式：

| 失效 | 表现 | 本仓库的解法 |
|---|---|---|
| **贵** | 每轮注入按 token 付费 | `rules.md` 控制在 4,000 字符内，理由与平台细节分层 |
| **哑** | 散文规则被违反时没有信号 | 每条规则附「什么算违反」的依据，能机检的优先下沉为门禁 |
| **漂移** | 同一规则抄进 WorkBuddy、Codex、Claude Code 后各自演化 | 单一真相源 + `tools/sync.py` 生成，共同核心逐字一致 |

## 快速开始

```bash
git clone https://github.com/rockszq/agent-rules.git
cd agent-rules

# 看某工具会生成什么
python tools/sync.py --tool workbuddy --print

# 写入目标文件（首次需手工加标记块，或 --force 整体覆盖）
python tools/sync.py --tool workbuddy --out ~/.workbuddy/user-<id>-personal/MEMORY.md

# 只比对，不写入（CI / 本地预检）
python tools/sync.py --tool workbuddy --out <path> --check
```

目标文件里的标记块：

```markdown
<!-- agent-rules:begin -->
（此块由 sync.py 生成，勿手改）
<!-- agent-rules:end -->
```

块外内容保持手写——个人偏好、平台专属约定、私有知识库指针都不会被同步覆盖。

## 结构

```
rules.md           规则正文（唯一真相源，常驻）
rationale.md       每条规则为什么这么定（按需）
adapters/          各工具的注入位置、预算、本地尾句
  workbuddy.md
  codex.md
  claude-code.md
tools/sync.py      生成与比对
```

## 设计原则

1. **收录判据**：换个项目还要不要遵守？只有「是」才进 `rules.md`；项目路径、命名、工作流、命令原文归该项目。
2. **三层分离**：规则（做什么）／依据（为什么）／适配（在哪生效）。同一语义只在 `rules.md` 声明一次。
3. **本地尾句**：跨工具仅一处不同——检索记录写在哪。用 `{{LOG_TARGET}}` 占位，同步时替换。
4. **可机检优先**：能被脚本判红的规则，不必靠模型自觉。

## 不适用的场景

- 具体项目的业务规则（阈值、字段、产物契约）——留在项目内。
- 平台专有能力的操作序（定时任务、连接器、Skill）——留在 `adapters/` 或平台自己的 Skill 里。
- 个人身份与偏好——留在各自的本地文件。

## 版本

变更记录见 [CHANGELOG.md](CHANGELOG.md)。规则是活的，随实践修订；破坏性调整会在 CHANGELOG 标注。

## License

MIT
