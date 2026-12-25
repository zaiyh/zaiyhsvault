"""PreToolUse hook on SendUserFile: no video reaches zaiyh until it has passed (MASTER-PROMPT: "Never send a known fault").

For a video file (.mp4/.mov/.webm), the video it belongs to (a projects/<v> or renders/<v> folder in its path, else the
live video) needs:
  1. fresh PASSes, written by the checks themselves into projects/<v>/checks.json: look_check, video_check,
     overlap_check, tech_check, shot_mix (fresh = newer than the video's newest shot file). After v1_yes a
     one-scene shot_mix (--part) does not count: the whole video's mix is measured (2026-12-24: zero wides in 59 shots);
  2. the eyes half of the send check written down: gates.json "sent": {"<file name>": "<what I looked at>"}.
Only zaiyh can waive a check or the eyes note: he types "waive <key>: why" in chat (scripts/hooks/waivers.py).
Stills and documents pass freely."""
import glob, json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, "..", "roblox"))
from checklog import missing, video_for
import waivers


def part_only(root, v):
    """True when the recorded shot_mix PASS is a one-scene (--part) run and the video is past its V1"""
    try:
        g = json.load(open(os.path.join(root, "projects", v, "gates.json"), encoding="utf-8-sig"))
        c = json.load(open(os.path.join(root, "projects", v, "checks.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    past_v1 = isinstance(g.get("v1_yes"), str) and g["v1_yes"].strip() != ""
    return past_v1 and str((c.get("shot_mix") or {}).get("summary", "")).endswith(", part")

VIDEO = (".mp4", ".mov", ".webm")
NEED = ["look_check", "video_check", "overlap_check", "tech_check", "shot_mix"]


def eyes_noted(root):
    names = set()
    for gp in glob.glob(os.path.join(root, "projects", "*", "gates.json")):
        try:
            sent = json.load(open(gp, encoding="utf-8-sig")).get("sent") or {}
        except (OSError, ValueError):
            continue
        names |= {k for k, v in sent.items() if isinstance(v, str) and v.strip()}
    return names


def decide(files, root):
    vids = [f for f in files if f.lower().endswith(VIDEO)]
    if not vids:
        return None
    why, noted = [], eyes_noted(root)
    for f in vids:
        v = video_for(f, root)
        bad = missing(v, NEED, root) if v else ["no video folder with a gates.json"]
        if v and not any(b.startswith("shot_mix") for b in bad) and part_only(root, v):
            bad.append("shot_mix (only a one-scene --part run: measure the whole video's mix)")
        bad = [b for b in bad if not (v and waivers.active(root, b.split(" ")[0], v))]
        if bad:
            why.append(f"{os.path.basename(f)} ({v}): checks not passed: " + "; ".join(bad))
        if os.path.basename(f) not in noted and not (v and waivers.active(root, "eyes", v)):
            why.append(f"{os.path.basename(f)}: the eyes half of lab/stages/send-check.md isn't written down "
                       '(gates.json "sent": {"<file name>": "<what I looked at>"})')
    if why:
        return ("Send blocked. " + " | ".join(why) + ". Never send a known fault, and never hand zaiyh the file's path "
                "or a link to it instead: a blocked video stays unsent. Only zaiyh can waive a check, by typing in chat: "
                "waive <check>: <why>.")
    return None


def _selfcheck():
    import tempfile, time
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v"))
    json.dump({}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert decide(["a.png"], d) is None
    r = decide(["renders/v/a.mp4"], d); assert "never run" in r and "eyes" in r, r
    json.dump({k: {"result": "PASS", "unix": time.time()} for k in NEED}, open(os.path.join(d, "projects", "v", "checks.json"), "w"))
    assert "eyes" in decide(["renders/v/a.mp4"], d)
    json.dump({"sent": {"a.mp4": "sheets read"}}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert decide(["C:/x/renders/v/a.mp4"], d) is None
    json.dump({"v1_yes": "x", "sent": {"a.mp4": "sheets read"}}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    ck = {k: {"result": "PASS", "unix": time.time()} for k in NEED}; ck["shot_mix"]["summary"] = "W0 F1 M1 C1 I0, 0 closer, part"
    json.dump(ck, open(os.path.join(d, "projects", "v", "checks.json"), "w"))
    assert "whole video" in decide(["renders/v/a.mp4"], d)
    waivers.add(d, ["shot_mix"], "v", "waive shot_mix: test"); assert decide(["renders/v/a.mp4"], d) is None


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    files = (data.get("tool_input") or {}).get("files") or []
    why = decide(files, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
