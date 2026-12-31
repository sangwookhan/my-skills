#!/usr/bin/env python3
"""개발 스킬을 최상위 모델로 시작하는 실수를 막는 hook. Claude Code와 Codex가 함께 쓴다.

  model-guard.py --skill sw-storyline --deny fable --deny astra --use "Claude는 Opus, Codex는 Sol"

UserPromptSubmit에서 "/<skill>"이나 "$<skill>"로 시작하는 요청만 본다. 막힌 요청은 모델에 가지 않는다.
Claude Code는 이때 모델 이름을 주지 않는다. 그래서 SessionStart와 PostModelSwitch에도 걸어 바뀐 이름을 적어 두고,
적어 둔 것이 없으면 이 hook을 부른 프로세스의 --model에서 읽는다.
모델을 모르거나 오류가 나면 막지 않는다. 요청에 "그대로"가 있으면 통과시킨다.
"""
import argparse, json, os, re, subprocess, sys, tempfile
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--skill", action="append", required=True)
ap.add_argument("--deny", action="append", required=True)
ap.add_argument("--use", required=True)
a = ap.parse_args()


def launched_model():
    pid = os.getppid()
    for _ in range(6):
        p = subprocess.run(["ps", "-o", "ppid=,args=", "-p", str(pid)], capture_output=True, text=True, timeout=3)
        parent, _, args = p.stdout.strip().partition(" ")
        found = re.search(r"(?:^|\s)--model[= ](\S+)", args)
        if found:
            return found[1]
        if not parent.isdigit() or int(parent) <= 1:
            break
        pid = int(parent)
    return ""


try:
    data = json.load(sys.stdin)
    event = data.get("hook_event_name")
    session = re.sub(r"[^A-Za-z0-9_-]", "", str(data.get("session_id", "")))
    note = Path(tempfile.gettempdir()) / f"model-guard-{session}"
    model = data.get("to_model") or data.get("model") or ""
    if event in ("SessionStart", "PostModelSwitch"):
        if model:
            note.write_text(model)
        else:
            note.unlink(missing_ok=True)
        sys.exit(0)
    if event != "UserPromptSubmit":
        sys.exit(0)
    prompt = str(data.get("prompt", "")).strip()
    names = "|".join(map(re.escape, a.skill))
    if not re.match(rf"[/$]({names})(?![\w-])", prompt) or "그대로" in prompt:
        sys.exit(0)
    model = model or (note.read_text() if note.exists() else launched_model())
    if any(word.lower() in model.lower() for word in a.deny):
        print(json.dumps({"decision": "block", "reason":
              f"지금 모델은 {model}입니다. 이 스킬에는 최상위 모델이 필요 없습니다. "
              f"모델을 바꾸고({a.use}) 같은 명령을 다시 보내세요. "
              "이 모델로 하려면 명령 끝에 '그대로'를 붙이세요."}, ensure_ascii=False))
except Exception:
    pass
