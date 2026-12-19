@AGENTS.md

## Claude Code 专属说明

- 运行 `scripts/install-claude-commands.sh` 或 Windows 下的 `scripts/install-claude-commands.bat`，将 `skills/*.md` 复制到 `~/.claude/commands/`，安装斜杠命令。
- 使用 `Task` / `Agent` 分派子任务，`WebSearch`、`WebFetch` 检索和获取资料，`Bash` 执行命令，`Read`、`Write` 读写文件。
- `/investment-team` 和 `/news-pulse` 使用原生团队编排工具 `TeamCreate`、`TaskCreate`、`TaskUpdate`、`SendMessage`、`TeamDelete` 建队、管理任务、传递消息并清理团队。`/private-company-research` 使用其中的 `TeamCreate`、`TaskCreate` 和 `TeamDelete`。
- 本仓库的 `.claude/skills/` 由 `python3 scripts/sync-claude-skills.py` 从 `skills/*.md` 生成，打开仓库即自动加载（`/<skill名>` 调用），勿手改。
- 多 Agent 类 skill（/investment-team、/earnings-team、/incentive-audit 等）的后台子 Agent 无法弹出权限确认：须先在 `.claude/settings.local.json` 的 `permissions.allow` 加入 `"WebSearch"`（及 `"WebFetch"`），否则子 Agent 会静默失去联网能力。
- 若 `~/.claude/commands/` 里还有同名旧版命令，可能与本仓库 `.claude/skills/` 冲突，以本仓库版本为准。
