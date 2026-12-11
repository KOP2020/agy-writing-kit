# AGY 写作风格与润色配置包

把本仓库里的文件复制到对应路径即可（也可以直接把仓库链接发给另一台电脑上的 Antigravity，让它按下面映射安装）：

| 仓库内路径 | 目标路径 | 作用 |
| --- | --- | --- |
| `gemini-config/GEMINI.md` | `~/.gemini/config/GEMINI.md` | Antigravity / `agy` 全局语言风格规则（常驻生效） |
| `gemini-config/hooks.json` | `~/.gemini/config/hooks.json` | Antigravity `PreInvocation` 生命周期钩子配置（长对话定时重注入风格提醒） |
| `gemini-config/scripts/style-reminder.py` | `~/.gemini/config/scripts/style-reminder.py` | 配套提醒脚本：会话超过 12 步后，每隔 12 步在上下文尾部注入一次简短风格提醒 |
| `gemini-config/skills/polish/SKILL.md` | `~/.gemini/config/skills/polish/SKILL.md` | Antigravity 原生子代理润色 skill |
| `codex-skills/gemini-polish/SKILL.md` | `~/.codex/skills/gemini-polish/SKILL.md` | 统一的默认重写提示词，同时供 Codex / Claude Code 调 `agy` 润色 |
| `codex-skills/agy-subagent/SKILL.md` | `~/.codex/skills/agy-subagent/SKILL.md` | Codex / Claude Code 委派任务给 `agy` 的 skill（可选） |

## 安装说明

- **Hook 依赖与合并**：`style-reminder.py` 仅使用标准库（需要本机有 `python3`）。如果目标机器的 `~/.gemini/config/hooks.json` 已存在其他 hook，请把本仓库 `hooks.json` 中的 `"style-reminder"` 键合并进去，不要直接覆盖。
- **单点维护提示词**：`polish/SKILL.md` 会读取 `~/.codex/skills/gemini-polish/SKILL.md` 里的「默认重写提示词」，即使另一台电脑不用 Codex，也建议保留该文件。
- **Claude Code**：按 Claude Code 的 skills 目录习惯，把 `codex-skills/` 下的目录软链或复制过去即可。
- **生效方式**：复制完成后，新开一个 Antigravity 对话或通过 `t3code` / `agy` CLI 发起新会话即可自动生效。
