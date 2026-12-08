# AGY 写作风格与润色配置包

把本包里的文件复制到对应路径即可（直接把本压缩包或目录发给另一台电脑的 Antigravity，让它按下面映射安装也行）：

| 包内路径 | 目标路径 | 作用 |
| --- | --- | --- |
| `gemini-config/GEMINI.md` | `~/.gemini/config/GEMINI.md` | Antigravity / `agy` 全局语言风格规则（常驻生效） |
| `gemini-config/skills/polish/SKILL.md` | `~/.gemini/config/skills/polish/SKILL.md` | Antigravity 原生子代理润色 skill |
| `codex-skills/gemini-polish/SKILL.md` | `~/.codex/skills/gemini-polish/SKILL.md` | 统一的默认重写提示词，同时供 Codex / Claude Code 调 `agy` 润色 |
| `codex-skills/agy-subagent/SKILL.md` | `~/.codex/skills/agy-subagent/SKILL.md` | Codex / Claude Code 委派任务给 `agy` 的 skill（可选） |

说明：
- `polish/SKILL.md` 会读取 `~/.codex/skills/gemini-polish/SKILL.md` 里的「默认重写提示词」，即使另一台电脑不用 Codex，也建议保留该文件。
- 如果另一台电脑用 Claude Code，可按 Claude Code 的 skills 目录习惯把 `codex-skills/` 下的目录软链或复制过去。
- 复制完成后，新开一个 Antigravity 对话即可自动加载。
