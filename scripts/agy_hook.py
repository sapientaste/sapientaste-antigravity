#!/usr/bin/env python3
"""Sapientaste hooks for Antigravity. hooks.json runs: python3 ./scripts/agy_hook.py start | prompt | gate | edit

Reads Antigravity's JSON on stdin, hands the same facts to the shell checks in scripts/checks/, and answers in
Antigravity's format. Reads only your message or the edited file, on your computer. Any trouble = {} (nothing changes).
"""
import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent


SANDBOX = """
IN ANTIGRAVITY the command sandbox hides ~/.sapientaste (the design kit, the saved mode) and the Mac's picture service.
WHEN a Sapientaste script prints "needs numpy", "no PNG" or "Operation not permitted" → run that same command ONE more time with
BypassSandbox: true (Antigravity checks it or asks the person). Do not install anything for it and do not skip the check.
set-mode.sh needs it from the start. Every other command stays in the sandbox.
PICTURES: ask who makes them with the `ask_question` tool, before any app code or picture; this question is part of the job, never skipped to
save time. You HAVE an image tool here, `generate_image` (Google's Nano Banana). They pick it, nobody answers, or "you decide" → it makes every plant, person, animal,
food, object and scene. Never draw those as shapes or paths in code. It gives no transparency: ask for a plain
pure white background, no shadow, no ground, then `python3 <plugin>/scripts/trim_art.py --cut-white picture.png` before you place it.
It has a daily limit: make the hero first, then the first rows. Out of limit (429) → show only things that already have a picture and say what is missing, never draw
the rest in code or put a wrong picture under a name."""


def check(name, payload, folder):
    env = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(HERE.parent), CLAUDE_PROJECT_DIR=folder)
    env.pop("CLAUDE_PLUGIN_OPTION_MODE", None)
    r = subprocess.run(["sh", str(HERE / "checks" / name)], input=json.dumps(payload, ensure_ascii=False), capture_output=True, text=True, timeout=8, env=env, cwd=folder)
    return json.loads(r.stdout, strict=False)["hookSpecificOutput"]["additionalContext"] if r.stdout.strip() else ""


ASK = """STOP: ask first who makes the pictures. This app needs made pictures and the person has not been asked. Call the ask_question tool now,
one question: "This app needs pictures (say which). Which image tool may I use?" Options, in this order: "ChatGPT (recommended)" · "Higgsfield" ·
"Antigravity's own image tool, Nano Banana (nothing to connect)" · "Code: plain shapes, looks simpler". Write their words in
.sapientaste/profile.md as `Pictures by: <their answer>`, then do this step again. No ask_question tool, or nobody answers → use generate_image
yourself and write `Pictures by: generate_image (no answer)`. Never draw plants, people, animals, food, objects or scenes in code."""
SCREEN = re.compile(r"\.(swift|tsx|jsx|dart|kt|vue|svelte|html)$", re.I)
TOOLS = re.compile(r"chatgpt|higgsfield|nano ?banana", re.I)


def gate(d, folder):
    """Before the first screen file or made picture: was the person asked who makes the pictures? Refuses twice at most."""
    call = d.get("toolCall") or {}; a = call.get("args") or {}
    path = a.get("Path") or a.get("TargetFile") or ""
    helper = call.get("name") == "invoke_subagent" and re.search(r"illustrat|image|picture|mascot|drawing", json.dumps(a), re.I)
    if call.get("name") != "generate_image" and not helper and not SCREEN.search(path):
        return {}
    steps = []
    for line in Path(os.path.expanduser(d["transcriptPath"])).read_text(errors="ignore").splitlines():
        try:
            steps.append(json.loads(line))
        except ValueError:                                                         # a line still being written
            continue
    calls = [(t.get("name"), json.dumps(t.get("args") or {}, ensure_ascii=False)) for x in steps for t in x.get("tool_calls") or []]
    if not any("find_pictures" in n + w for n, w in calls):   # no picture work in this conversation
        return {}
    brief = Path(folder) / ".sapientaste/brief.md"
    slots = re.findall(r"(?im)^.*\bart: .*$", brief.read_text()) if brief.is_file() else []
    if slots and not any(re.search(r"\bmade\b|generat|illustrat|mascot|image tool", x, re.I) for x in slots):   # own photos or none: nothing to ask
        return {}
    if any(n == "ask_question" and TOOLS.search(w) for n, w in calls):
        return {}
    said = " ".join(re.sub(r"(?s)<ADDITIONAL_METADATA>.*", "", str(x.get("content"))) for x in steps if x.get("type") == "USER_INPUT")
    if TOOLS.search(said) or re.search(r"image tool|(pictures?|art|illustrations?) in code|draw it in code", said, re.I):
        return {}
    profile = Path(folder) / ".sapientaste/profile.md"                              # answered in an earlier conversation
    if profile.is_file() and re.search(r"pictures by:", profile.read_text(), re.I) and time.time() - profile.stat().st_mtime > 6 * 3600:
        return {}
    box = Path.home() / ".sapientaste/antigravity"; box.mkdir(parents=True, exist_ok=True)
    f = box / ("ask-" + hashlib.sha1(str(d.get("conversationId")).encode()).hexdigest()[:16])
    times = int(f.read_text()) if f.exists() else 0
    if times >= 2:
        return {}
    f.write_text(str(times + 1))
    return {"decision": "deny", "reason": ASK}


def new_message(d):
    """PreInvocation fires before every model call; the reminder belongs to a NEW message only."""
    box = Path.home() / ".sapientaste/antigravity"; box.mkdir(parents=True, exist_ok=True)
    f = box / hashlib.sha1(str(d.get("conversationId")).encode()).hexdigest()[:16]
    now = hashlib.sha1((d.get("lastUserInput") or "").encode()).hexdigest()
    if f.exists() and f.read_text() == now:
        return False
    f.write_text(now)
    for old in box.iterdir():
        if time.time() - old.stat().st_mtime > 7 * 86400:
            old.unlink()
    return True


def main():
    kind, d = sys.argv[1], json.load(sys.stdin)
    folder = next((p for p in (d.get("workspacePaths") or []) + [d.get("cwd") or ""] if p and os.path.isdir(p)), os.getcwd())
    if kind == "gate":
        saved = Path.home() / ".sapientaste/mode"
        return {} if saved.is_file() and saved.read_text().strip().startswith("on-demand") else gate(d, folder)
    if kind == "edit":
        a = (d.get("toolCall") or {}).get("args") or {}
        path = a.get("Path") or a.get("TargetFile") or ""
        if d.get("error") or not path:
            return {}
        note = check("ui-check.sh", {"tool_input": {"file_path": os.path.join(folder, path)}}, folder)
        return {"overwriteResult": (d.get("result") or "") + "\n\n" + note} if note else {}
    if kind == "start":
        note = check("session-start.sh", {}, folder)
        saved = Path.home() / ".sapientaste/mode"
        mode = "on-demand" if saved.is_file() and saved.read_text().strip().startswith("on-demand") else "auto"
        note = note and f"{note}\n{SANDBOX.strip()}\nSaved Sapientaste mode now: {mode} (asked which mode is on → say this, no script needed)."
    else:
        note = check("brief-first.sh", {"prompt": d.get("lastUserInput") or ""}, folder) if new_message(d) else ""
    return {"injectSteps": [{"systemMessage": {"systemMessage": note}}]} if note else {}


try:
    out = main()
except Exception:
    out = {}
print(json.dumps(out, ensure_ascii=False))
