"""PreToolUse hook: no studio_rec.py recording runs before the MASTER-PROMPT gates for it are done.
(zaiyh 2026-12-14: Star Gap V2 was recorded at full quality before the storyboard was sent or reviewed.)

The gates live in projects/<video>/gates.json (the video = the folder of the Shots.lua being recorded):
  {"storyboard_sent": "<when/what>", "reviewer_run": "<when/verdict>", "v2_yes": "<zaiyh's words>"}
A gate is done when its value is a non-empty string. Rules:
  - test stills (--frames, --sheet, --push-only) always run
  - any other run (a draft or a clip) needs storyboard_sent and reviewer_run
  - a full-quality --tiles run longer than 450 frames (15 s) also needs v2_yes
Exit 0 with a deny JSON blocks the call; anything else lets it through."""
import json, os, re, sys


def decide(cmd, root):
    if "studio_rec.py" not in cmd:
        return None
    if re.search(r"--(frames|sheet|push-only)\b", cmd):
        return None
    m = re.search(r"projects[\\/]+([\w.-]+)[\\/]", cmd)
    if not m:
        return "studio_rec.py: can't tell which video this records (no projects/<video>/ path in the command)."
    video = m.group(1)
    gp = os.path.join(root, "projects", video, "gates.json")
    try:
        g = json.load(open(gp, encoding="utf-8-sig"))
    except (OSError, ValueError):
        g = {}
    ok = lambda k: isinstance(g.get(k), str) and g[k].strip() != ""
    miss = [k for k in ("storyboard_sent", "reviewer_run") if not ok(k)]
    if miss:
        return (f"Recording blocked: MASTER-PROMPT Stage 6 not done for {video} ({', '.join(miss)} missing in "
                f"projects/{video}/gates.json). Send zaiyh the storyboard and run the reviewer first.")
    if "--tiles" in cmd and not ok("v2_yes"):
        a = re.search(r"--from\s+(\d+)", cmd); b = re.search(r"--to\s+(\d+)", cmd)
        if not (b and int(b.group(1)) - (int(a.group(1)) if a else 0) <= 450):
            return (f"Full-quality (--tiles) recording blocked for {video}: no v2_yes in gates.json. "
                    "MASTER-PROMPT: 'the final recording starts only after his yes'. Record the V2 draft without --tiles.")
    return None


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v", "studio"))
    c = "python scripts/roblox/studio_rec.py projects/v/studio/Shots.lua out"
    assert decide("git status", d) is None
    assert decide(c + " --frames 1,2", d) is None
    assert "Stage 6" in decide(c, d)
    json.dump({"storyboard_sent": "x", "reviewer_run": "y"}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert decide(c, d) is None
    assert "v2_yes" in decide(c + " --tiles --from 0", d)
    assert decide(c + " --tiles --from 0 --to 300", d) is None


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))   # PowerShell pipes add a BOM
    cmd = (data.get("tool_input") or {}).get("command", "")
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    why = decide(cmd, root)
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
