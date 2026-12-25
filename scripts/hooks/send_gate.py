"""PreToolUse hook on SendUserFile: no video reaches zaiyh until it has passed (MASTER-PROMPT: "Never send a known fault").

For a video file (.mp4/.mov/.webm), the video it belongs to (a projects/<v> or renders/<v> folder in its path, else the
live video) needs:
  1. fresh PASSes, written by the checks themselves into projects/<v>/checks.json: look_check, video_check,
     overlap_check, tech_check, shot_mix (fresh = newer than Shots.lua);
  2. the eyes half of the send check written down: gates.json "sent": {"<file name>": "<what I looked at>"}.
Stills and documents pass freely. So do zaiyh's own gameplay recordings in his Videos folder (his yes, 2026-12-24): they are his
footage, not our renders. Never put a render there to get past this."""
import glob, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roblox"))
from checklog import missing, video_for

VIDEO = (".mp4", ".mov", ".webm")
RAW = os.path.join(os.path.expanduser("~"), "Videos")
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


def is_raw(f):
    return os.path.normcase(os.path.realpath(f)).startswith(os.path.normcase(os.path.realpath(RAW)) + os.sep)


def decide(files, root):
    vids = [f for f in files if f.lower().endswith(VIDEO) and not is_raw(f)]
    if not vids:
        return None
    why, noted = [], eyes_noted(root)
    for f in vids:
        v = video_for(f, root)
        bad = missing(v, NEED, root) if v else ["no video folder with a gates.json"]
        if bad:
            why.append(f"{os.path.basename(f)} ({v}): checks not passed: " + "; ".join(bad))
        if os.path.basename(f) not in noted:
            why.append(f"{os.path.basename(f)}: the eyes half of lab/stages/send-check.md isn't written down "
                       '(gates.json "sent": {"<file name>": "<what I looked at>"})')
    if why:
        return "Send blocked. " + " | ".join(why) + ". Never send a known fault."
    return None


def _selfcheck():
    import tempfile, time
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v"))
    json.dump({}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert decide(["a.png"], d) is None
    own = os.path.join(RAW, "2026-12-23 16-18-56.mp4")
    assert decide([own], d) is None
    assert decide([own, "renders/v/a.mp4"], d) and decide([os.path.join(RAW, "..", "a.mp4")], d) and decide([RAW + "2/a.mp4"], d)
    r = decide(["renders/v/a.mp4"], d); assert "never run" in r and "eyes" in r, r
    json.dump({k: {"result": "PASS", "unix": time.time()} for k in NEED}, open(os.path.join(d, "projects", "v", "checks.json"), "w"))
    assert "eyes" in decide(["renders/v/a.mp4"], d)
    json.dump({"sent": {"a.mp4": "sheets read"}}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert decide(["C:/x/renders/v/a.mp4"], d) is None


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    files = (data.get("tool_input") or {}).get("files") or []
    why = decide(files, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
