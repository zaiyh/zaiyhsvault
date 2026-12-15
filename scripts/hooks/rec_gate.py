"""PreToolUse hook: no studio_rec.py recording runs before its stage allows it (zaiyh 2026-12-14: Star Gap V2 was
recorded at full quality before the storyboard was sent; then "take the pen away": results come from the checks).

zaiyh's yeses live in projects/<video>/gates.json; check results in projects/<video>/checks.json (written only by the
check scripts, see scripts/roblox/checklog.py). The video = the projects/<video>/ folder of the Shots.lua recorded.
  - test stills (--sheet, --push-only, a --frames list of <= 450 frames) always run; a longer --frames list is a recording
  - a short run (<= 450 frames: the V1 first scene, a test clip) needs plan_yes, and fresh PASSes of overlap_check
    and tech_check (newer than Shots.lua)
  - a longer run (the V2 draft) also needs v1_yes, storyboard_sent and reviewer_run
  - a full-quality --tiles run longer than 450 frames (the final) also needs v2_yes
Exit 0 with a deny JSON blocks the call; anything else lets it through."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roblox"))
from checklog import missing


def decide(cmd, root):
    if "studio_rec.py" not in cmd:
        return None
    if re.search(r"--(sheet|push-only)\b", cmd):
        return None
    # --frames is test stills, unless the list is really a clip (Back Row 2026-12-14: "--frames $(seq -s, 359 1784)"
    # recorded 47 s before the storyboard): a seq range or a list over 450 frames is gated like a recording
    fr = re.search(r"--frames\s+(\S+)", cmd)
    if fr:
        sq = re.search(r"seq\s+(?:-s\s*\S+\s+)?(\d+)\s+(\d+)", cmd)
        n = (int(sq.group(2)) - int(sq.group(1)) + 1) if sq else len(fr.group(1).split(","))
        if n <= 450:
            return None
        cmd = cmd + f" --from 0 --to {n}"
    m = re.search(r"projects[\\/]+([\w.-]+)[\\/]", cmd)
    if not m:
        return "studio_rec.py: can't tell which video this records (no projects/<video>/ path in the command)."
    video = m.group(1)
    try:
        g = json.load(open(os.path.join(root, "projects", video, "gates.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        g = {}
    ok = lambda k: isinstance(g.get(k), str) and g[k].strip() != ""
    a = re.search(r"--from\s+(\d+)", cmd); b = re.search(r"--to\s+(\d+)", cmd)
    short = bool(b) and int(b.group(1)) - (int(a.group(1)) if a else 0) <= 450
    need = ["plan_yes"] + ([] if short else ["v1_yes", "storyboard_sent", "reviewer_run"])
    if "--tiles" in cmd and not short:
        need.append("v2_yes")
    gone = [k for k in need if not ok(k)]
    if gone:
        return (f"Recording blocked for {video}: zaiyh's {', '.join(gone)} missing in projects/{video}/gates.json. "
                "See lab/MASTER-PROMPT.md section 3 for the stage order.")
    bad = missing(video, ["overlap_check", "tech_check"], root)
    if bad:
        return (f"Recording blocked for {video}: checks not passed: {'; '.join(bad)}. Run them (lab/stages/send-check.md); "
                "they record their own results.")
    return None


def _selfcheck():
    import tempfile, time
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v", "studio"))
    c = "python scripts/roblox/studio_rec.py projects/v/studio/Shots.lua out"
    gp, cp = os.path.join(d, "projects", "v", "gates.json"), os.path.join(d, "projects", "v", "checks.json")
    assert decide("git status", d) is None and decide(c + " --frames 1,2", d) is None
    assert "v1_yes" in (decide(c + " --frames $(seq -s, 359 1784)", d) or "") or "plan_yes" in decide(c + " --frames $(seq -s, 359 1784)", d)
    assert decide(c + " --frames $(seq -s, 0 29)", d) is None
    assert "plan_yes" in decide(c + " --to 300", d)
    json.dump({"plan_yes": "x"}, open(gp, "w"))
    assert "never run" in decide(c + " --to 300", d)
    P = {"result": "PASS", "unix": time.time() + 5}
    json.dump({"overlap_check": P, "tech_check": P}, open(cp, "w"))
    assert decide(c + " --to 300", d) is None
    assert "v1_yes" in decide(c, d)
    json.dump({"plan_yes": "x", "v1_yes": "x", "storyboard_sent": "x", "reviewer_run": "x"}, open(gp, "w"))
    assert decide(c, d) is None and "v2_yes" in decide(c + " --tiles", d)
    assert decide(c + " --tiles --from 0 --to 300", d) is None


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))   # PowerShell pipes add a BOM
    cmd = (data.get("tool_input") or {}).get("command", "")
    why = decide(cmd, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
