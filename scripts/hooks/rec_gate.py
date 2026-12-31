"""PreToolUse hook: no recording runs before its stage allows it (zaiyh 2026-12-14: Star Gap V2 was
recorded at full quality before the storyboard was sent; then "take the pen away": results come from the checks).

zaiyh's yeses live in projects/<video>/gates.json; check results in projects/<video>/checks.json (written only by the
check scripts, see scripts/roblox/checklog.py). The video = the projects/<video>/ folder of the shot file recorded.
  - ONE COMMAND records a video: scripts/roblox/record.py (zaiyh 2026-12-31, "waive rules: set up the new workflow"). It runs the
    size, camera, people, rig and flicker checks on the exact range itself and refuses on a fail. studio_rec.py and
    studio_vrec.py asked for a clip of a video directly are blocked: vrec was never looked at until then, and a whole
    opening was recorded too close that way. Tests in lab/ and library/ are free.
  - test STILLS (--sheet, --push-only, a --frames list of <= 450 frames with no run of more than 8 frames in a row)
    always run. A --frames list with a longer run in it is a clip.
  - EVERY clip needs plan_yes, and on newer videos roughcut_yes (STOP 2; an older storyboard_sent counts too).
  - a short clip (<= 450 frames) before v1_yes is the V1 first scene: nothing more.
  - after v1_yes, clips before storyboard_sent share ONE allowance of 450 frames in total, counted in
    projects/<video>/rec_ledger.json (2026-12-24: seven scenes of under 450 frames each were recorded several times
    over, the whole video in pieces, before the storyboard existed).
  - a longer run (the V2 draft) needs v1_yes and storyboard_sent (no reviewer since 2026-12-29, zaiyh: "waive rules: drop the reviewer")
  - a full-quality --tiles run longer than 450 frames (the final) also needs v2_yes, zaiyh's yes to the draft, on every video
    (zaiyh 2026-12-27: "make the recording lock wait for my yes on the draft before the final"); newer videos
    (checklog.strict) also need look_stills
Only zaiyh can waive any of this: he types "waive <key>: why" in chat (scripts/hooks/waivers.py).
Exit 0 with a deny JSON blocks the call; anything else lets it through."""
import json, os, re, sys, time
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, "..", "roblox"))
from checklog import strict
import waivers

ALLOWANCE = 450
HOW = ' Only zaiyh can waive this, by typing in chat: waive {k}: <why>. Do not look for another way to record.'


def longest_run(nums):
    best = cur = 1
    for a, b in zip(nums, nums[1:]):
        cur = cur + 1 if b == a + 1 else 1
        best = max(best, cur)
    return best if nums else 0


def decide(cmd, root, log=True):
    hit = re.search(r"(studio_v?rec|(?<![\w])record)\.py[\"']?[ \t]+[^\s;|&]", cmd)   # the script being run, not a file being read
    if not hit:
        return None
    cmd = cmd[hit.start():]; one = hit.group(1) == "record"
    if re.search(r"--(sheet|push-only|resync|mids|check-only|test)\b", cmd):
        return None
    if re.match(r"\S+\s+[\"']?(?:\S*[\\/])?(lab|library)[\\/]", cmd):
        return None
    n = None                                    # frames in the clip; None = the whole video
    fr = re.search(r"--frames\s+(\S+)", cmd)
    if fr:
        sq = re.search(r"seq\s+(?:-s\s*\S+\s+)?(\d+)\s+(\d+)", cmd)
        if sq:
            n = int(sq.group(2)) - int(sq.group(1)) + 1
            stills = False
        else:
            try:
                nums = sorted(int(x) for x in fr.group(1).split(",") if x != "")
            except ValueError:
                return "--frames: write the frame numbers out (a plain comma list), so the gate can read them."
            n = len(nums); stills = n <= 450 and longest_run(nums) <= 8
        if stills:
            return None
    else:
        a = re.search(r"--from\s+(\d+)", cmd); b = re.search(r"--to\s+(\d+)", cmd)
        if b:
            n = int(b.group(1)) - (int(a.group(1)) if a else 0)
    m = re.search(r"projects[\\/]+([\w.-]+)[\\/]", cmd)
    if not m:
        return "Recording: can't tell which video this records (no projects/<video>/ path in the command)."
    video = m.group(1)
    if not one:
        return (f"Record {video} with scripts/roblox/record.py (same shot file, --from and --to): it checks size, camera, people, rigs and flicker "
                "first and refuses on a fail. studio_rec.py and studio_vrec.py are for stills only.")
    try:
        g = json.load(open(os.path.join(root, "projects", video, "gates.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        g = {}
    given = lambda k: isinstance(g.get(k), str) and g[k].strip() != ""
    ok = lambda k: given(k) or waivers.active(root, k, video) or (k in ("roughcut_yes", "storyboard_sent") and (given("storyboard_sent") or given("roughcut_yes")))
    short = n is not None and n <= 450
    need = ["plan_yes"] + (["roughcut_yes"] if strict(video) else []) + ([] if short else ["v1_yes", "storyboard_sent"])
    final = "--tiles" in cmd and not short
    if final:
        need.append("v2_yes")
    if strict(video) and not short:
        need.append("look_stills")
    gone = [k for k in need if not ok(k)]
    if gone:
        return (f"Recording blocked for {video}: zaiyh's {', '.join(gone)} missing in projects/{video}/gates.json. "
                "See workflow/MASTER.md for the stage order." + HOW.format(k=gone[0]))
    if short and isinstance(g.get("v1_yes"), str) and g["v1_yes"].strip() and not ok("storyboard_sent"):
        lp = os.path.join(root, "projects", video, "rec_ledger.json")
        try:
            led = json.load(open(lp, encoding="utf-8-sig"))
        except (OSError, ValueError):
            led = {"frames": 0, "runs": []}
        if led["frames"] + n > ALLOWANCE and not waivers.active(root, "recording", video):
            return (f"Recording blocked for {video}: {led['frames']} of the {ALLOWANCE} test-clip frames allowed before the "
                    f"storyboard are used, and this run is {n} more. After v1_yes the order is: stage each "
                    "scene on stills, shot_mix, storyboard to zaiyh (storyboard_sent), THEN record. "
                    "Use --frames stills until then." + HOW.format(k="recording"))
        if log:
            led["frames"] += n; led["runs"].append({"at": time.strftime("%Y-%m-%d %H:%M:%S"), "frames": n, "cmd": cmd[-160:]})
            json.dump(led, open(lp, "w", encoding="utf-8"), indent=1)
    return None


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v", "studio"))
    c = "python scripts/roblox/record.py projects/v/studio/Shots.lua out"; gp = os.path.join(d, "projects", "v", "gates.json")
    put = lambda **g: json.dump(g, open(gp, "w"))
    for r in ("studio_rec.py", "studio_vrec.py"):                                       # both recorders, clip or stills
        x = f'"$PY" scripts/roblox/{r} projects/v/studio/Shots.lua out'
        assert "record.py" in decide(x + " --to 300", d) and "record.py" in decide(x, d) and decide(x + " --frames 0,15,30,45,60,75,90", d) is None
        assert "record.py" in decide(x + " --frames " + ",".join(str(i) for i in range(40)), d)   # 40 in a row is a clip
        assert "record.py" in decide(x + " --frames $(seq -s, 359 1784)", d) and "can't tell" in decide(f"python {r} $S out", d)
        assert decide(f"python scripts/roblox/{r} lab/x/Shots.lua out/x-test", d) is None and decide(f"cat scripts/roblox/{r}; git log", d) is None
    assert decide("git status", d) is None and decide(c + " --check-only", d) is None
    assert "plan_yes" in decide(c + " --to 300", d)
    put(plan_yes="x"); assert "roughcut_yes" in decide(c + " --to 300", d)              # STOP 2 comes before the first clip
    put(plan_yes="x", roughcut_yes="x"); assert decide(c + " --to 300", d) is None and "v1_yes" in decide(c, d)
    put(plan_yes="x", roughcut_yes="x", v1_yes="x"); assert "look_stills" in decide(c, d) and decide(c + " --to 300", d) is None
    put(plan_yes="x", roughcut_yes="x", v1_yes="x", look_stills="x"); assert decide(c, d) is None and "v2_yes" in decide(c + " --tiles", d)
    put(plan_yes="x", storyboard_sent="x", v1_yes="x", look_stills="x", v2_yes="x"); assert decide(c + " --tiles", d) is None   # approved before the rough cut existed
    old = os.path.join(d, "projects", "memory-shop"); os.makedirs(old); co = c.replace("projects/v/", "projects/memory-shop/")
    json.dump({"plan_yes": "x", "v1_yes": "x"}, open(os.path.join(old, "gates.json"), "w"))
    assert decide(co + " --to 300", d) is None and "allowed before" in decide(co + " --to 300", d)   # an older video without a storyboard: no whole video in pieces
    waivers.add(d, ["recording"], "memory-shop", "waive recording: test"); assert decide(co + " --to 300", d, log=False) is None


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))   # PowerShell pipes add a BOM
    cmd = (data.get("tool_input") or {}).get("command", "")
    why = decide(cmd, os.path.join(here, "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
