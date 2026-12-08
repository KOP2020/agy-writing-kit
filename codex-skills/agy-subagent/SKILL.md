---
name: agy-subagent
description: 通过 Google Antigravity CLI 把任务委派给独立的 Gemini agent。用于用户要求「交给 Anti」「让 agy 做」或显式调用本技能。可委派分析、审查、写作、代码修改及文件产出。
---

## 委派

像给独立协作者派任务一样写一份简短的任务说明。说明目标、与任务有关的聊天上下文和已作决定、输入文件路径、预期交付物及写入位置。Antigravity 只能看到这次交过去的信息和可访问的文件。引用工作区里的输入文件即可。文件在外部目录时，可按需用 `--add-dir "$input_dir"` 加入相关目录。

把任务说明放进临时 UTF-8 提示文件。在说明后附上相邻 `gemini-polish/SKILL.md` 的「默认重写提示词」一节，从 `## 默认重写提示词` 到下一个二级标题之间原样摘录。每次调用时读取，两个环境共用更新后的语言风格。用下面这句标记摘录的用途：

> 以下是文字表达的参考。上面的任务决定本次要做什么、输出哪些内容和文件，以及使用什么语种。仅采用下面适用于本次产出的写作风格。

## 执行与验收

从任务工作目录运行。需要创建或修改文件时用 `accept-edits`。只读分析时可用 `plan`。默认使用 Gemini 4 Neon（Medium），用户可指定其他可用模型。若 shell 找不到 `agy`，用 `~/.local/bin/agy`。

```bash
agy --model gemini-4-neon-medium --mode "$agy_mode" --output-format json -p "$(cat "$prompt_file")"
```

读取 JSON 中的 `status`、`response` 和 `conversation_id`，检查 stderr 和实际交付物。权限拒绝可能仍返回退出码 0。需要在同一委派中补充要求或修正结果时，用 `--conversation "$conversation_id"` 续跑。交回用户要求的文字和文件，清理本次临时提示文件。
