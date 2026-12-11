#!/usr/bin/env python3
"""PreInvocation hook: periodically re-inject a brief style reminder in long chats."""

import json
import os
import sys
import tempfile
import time

MIN_STEPS = 12
STEP_INTERVAL = 12
MAX_TRACKED = 200
STATE_PATH = os.path.join(tempfile.gettempdir(), "agy-style-reminder-state.json")

REMINDER = (
    "[风格提醒] 遵循 GEMINI.md：直接说内容，不用汇报黑话、自造复合词、"
    "刻意比喻、预告式开场和结尾引导式反问；写文档、代码、注释或总结时"
    "按陌生读者视角只写最终内容，不残留对话修改过程和「（不含 X / 非 X）」声明。"
)


def load_state() -> dict:
    try:
        with open(STATE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_state(state: dict) -> None:
    try:
        if len(state) > MAX_TRACKED:
            items = sorted(state.items(), key=lambda kv: kv[1].get("ts", 0), reverse=True)
            state = dict(items[:MAX_TRACKED])
        tmp_path = f"{STATE_PATH}.{os.getpid()}.tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(state, f)
        os.replace(tmp_path, STATE_PATH)
    except Exception:
        pass


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    invocation_num = payload.get("invocationNum", 0)
    initial_steps = payload.get("initialNumSteps", 0)
    conv_id = payload.get("conversationId") or ""

    if invocation_num != 0 or initial_steps < MIN_STEPS or not conv_id:
        print("{}")
        return

    state = load_state()
    last_step = state.get(conv_id, {}).get("step")

    if last_step is not None and (initial_steps - last_step) < STEP_INTERVAL:
        print("{}")
        return

    state[conv_id] = {"step": initial_steps, "ts": int(time.time())}
    save_state(state)

    output = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": REMINDER,
                }
            }
        ]
    }
    print(json.dumps(output, ensure_ascii=False))


if __name__ == "__main__":
    main()
