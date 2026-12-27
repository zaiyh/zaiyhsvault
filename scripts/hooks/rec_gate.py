"""PreToolUse hook: no studio_rec.py recording runs before its stage allows it (zaiyh 2026-12-14: Star Gap V2 was
recorded at full quality before the storyboard was sent; then "take the pen away": results come from the checks).

zaiyh's yeses live in projects/<video>/gates.json; check results in projects/<video>/checks.json (written only by the
check scripts, see scripts/roblox/checklog.py). The video = the projects/<video>/ folder of the shot file recorded.
  - test STILLS (--sheet, --push-only, a --frames list of <= 450 frames with no run of more than 8 frames in a row)
    always run. A --frames list with a longer run in it is a clip.
  - EVERY clip needs plan_yes and fresh PASSes of overlap_check, tech_check AND shot_mix, fresh = newer than the shot
    file being recorded (zaiyh 2026-12-24, One More Second: 25 shots recorded closer than the plan, zero wides).
  - a short clip (<= 450 frames) before v1_yes is the V1 first scene: nothing more.
  - after v1_yes, clips before storyboard_sent AND reviewer_run share ONE allowance of 450 frames in total, counted in
    projects/<video>/rec_ledger.json (2026-12-24: seven scenes of under 450 frames each were recorded several times
    over, the whole video in pieces, before the storyboard existed).
  - a longer run (the V2 draft) needs v1_yes, storyboard_sent and reviewer_run
  - a full-quality --tiles run longer than 450 frames (the final) also needs v2_yes, zaiyh's yes to the draft, on every video
    (zaiyh 2026-12-27: "make the recording lock wait for my yes on the draft before the final"); newer videos
    (checklog.strict) also need look_stills and the reviewer's PASS on the whole draft
Only zaiyh can waive any of this: he types "waive <key>: why" in chat (scripts/hooks/waivers.py).
Exit 0 with a deny JSON blocks the call; anything else lets it through."""
import json, os, re, sys, time
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, "..", "roblox"))
from checklog import missing, strict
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
    if "studio_rec.py" not in cmd:
        return None
    if re.search(r"--(sheet|push-only)\b", cmd):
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
                return "studio_rec.py --frames: write the frame numbers out (a plain comma list), so the gate can read them."
            n = len(nums); stills = n <= 450 and longest_run(nums) <= 8
        if stills:
            return None
    else:
        a = re.search(r"--from\s+(\d+)", cmd); b = re.search(r"--to\s+(\d+)", cmd)
        if b:
            n = int(b.group(1)) - (int(a.group(1)) if a else 0)
    m = re.search(r"projects[\\/]+([\w.-]+)[\\/]", cmd)
    if not m:
        return "studio_rec.py: can't tell which video this records (no projects/<video>/ path in the command)."
    video = m.group(1)
    sf = re.search(r"(projects[\\/]+[\w.-]+[\\/]\S*?shots\S*?\.lua)", cmd, re.I)
    shots = os.path.join(root, sf.group(1)) if sf else None
    try:
        g = json.load(open(os.path.join(root, "projects", video, "gates.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        g = {}
    ok = lambda k: (isinstance(g.get(k), str) and g[k].strip() != "") or waivers.active(root, k, video)
    short = n is not None and n <= 450
    need = ["plan_yes"] + ([] if short else ["v1_yes", "storyboard_sent", "reviewer_run"])
    final = "--tiles" in cmd and not short
    if final:
        need.append("v2_yes")
    if strict(video) and not short:
        need.append("look_stills")
    gone = [k for k in need if not ok(k)]
    if gone:
        return (f"Recording blocked for {video}: zaiyh's {', '.join(gone)} missing in projects/{video}/gates.json. "
                "See workflow/MASTER.md for the stage order." + HOW.format(k=gone[0]))
    # videos started after 2026-12-26: no flicker in the set before any clip, and a long run needs the reviewer's own PASS, not my word
    more = (["zfight"] + ([] if short else ["review_stills"]) + (["review"] if final else [])) if strict(video) else []
    bad = [b for b in missing(video, ["overlap_check", "tech_check", "shot_mix"] + more, root, shots=shots)
           if not waivers.active(root, b.split(" ")[0], video)]
    if bad:
        return (f"Recording blocked for {video}: checks not passed: {'; '.join(bad)}. Run them on this shot file first "
                "(shot_mix.luau + shot_mix.py, --part for one scene): a shot closer than its paper size is re-staged, never "
                "recorded." + HOW.format(k=bad[0].split(" ")[0]))
    if short and isinstance(g.get("v1_yes"), str) and g["v1_yes"].strip() and not (ok("storyboard_sent") and ok("reviewer_run")):
        lp = os.path.join(root, "projects", video, "rec_ledger.json")
        try:
            led = json.load(open(lp, encoding="utf-8-sig"))
        except (OSError, ValueError):
            led = {"frames": 0, "runs": []}
        if led["frames"] + n > ALLOWANCE and not waivers.active(root, "recording", video):
            return (f"Recording blocked for {video}: {led['frames']} of the {ALLOWANCE} test-clip frames allowed before the "
                    f"storyboard and the reviewer are used, and this run is {n} more. After v1_yes the order is: stage each "
                    "scene on stills, shot_mix, storyboard to zaiyh (storyboard_sent), reviewer (reviewer_run), THEN record. "
                    "Use --frames stills until then." + HOW.format(k="recording"))
        if log:
            led["frames"] += n; led["runs"].append({"at": time.strftime("%Y-%m-%d %H:%M:%S"), "frames": n, "cmd": cmd[-160:]})
            json.dump(led, open(lp, "w", encoding="utf-8"), indent=1)
    return None


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v", "studio"))
    c = "python scripts/roblox/studio_rec.py projects/v/studio/Shots.lua out"
    gp, cp = os.path.join(d, "projects", "v", "gates.json"), os.path.join(d, "projects", "v", "checks.json")
    assert decide("git status", d) is None and decide(c + " --frames 1,2", d) is None
    assert decide(c + " --frames 0,15,30,45,60,75,90", d) is None                       # stills
    assert "plan_yes" in decide(c + " --frames " + ",".join(str(i) for i in range(40)), d)   # 40 in a row is a clip
    assert "plan_yes" in decide(c + " --frames $(seq -s, 359 1784)", d)
    assert "plan_yes" in decide(c + " --to 300", d)
    json.dump({"plan_yes": "x"}, open(gp, "w"))
    assert "never run" in decide(c + " --to 300", d)
    P = {"result": "PASS", "unix": time.time() + 5}
    json.dump({"overlap_check": P, "tech_check": P}, open(cp, "w"))
    assert "shot_mix" in decide(c + " --to 300", d)                                     # sizes are measured first
    json.dump({"overlap_check": P, "tech_check": P, "shot_mix": P}, open(cp, "w")); assert "zfight" in decide(c + " --to 300", d)
    json.dump({"overlap_check": P, "tech_check": P, "shot_mix": P, "zfight": P}, open(cp, "w"))
    assert decide(c + " --to 300", d) is None                                           # the V1 first scene
    assert "v1_yes" in decide(c, d)
    json.dump({"plan_yes": "x", "v1_yes": "x"}, open(gp, "w"))
    assert decide(c + " --to 300", d) is None and decide(c + " --to 100", d) is None     # 400 of the 450 used
    assert "allowed before" in decide(c + " --to 100", d)                               # no whole video in pieces
    assert "allowed before" in decide(c + " --frames " + ",".join(str(i) for i in range(60)), d)
    assert decide(c + " --frames 0,20,40", d) is None                                   # stills still run
    waivers.add(d, ["recording"], "v", "waive recording: test"); assert decide(c + " --to 100", d, log=False) is None
    os.remove(waivers.path(d))
    G = {"plan_yes": "x", "v1_yes": "x", "storyboard_sent": "x", "reviewer_run": "x"}
    json.dump(G, open(gp, "w")); assert "look_stills" in decide(c, d)                    # he approved every set and face, not one scene
    json.dump({**G, "look_stills": "x"}, open(gp, "w"))
    assert "review_stills" in decide(c, d)                                              # my word is not the reviewer's
    json.dump({"overlap_check": P, "tech_check": P, "shot_mix": P, "zfight": P, "review_stills": P}, open(cp, "w"))
    assert decide(c, d) is None                                                         # the draft, for the reviewer
    assert "v2_yes" in decide(c + " --tiles", d)                                        # the final waits for zaiyh's yes to the draft
    json.dump({**G, "look_stills": "x", "v2_yes": "x"}, open(gp, "w"))
    r = decide(c + " --tiles", d); assert "review (never run)" in r and "v2_yes" not in r, r  # and for the reviewer
    json.dump({"overlap_check": P, "tech_check": P, "shot_mix": P, "zfight": P, "review_stills": P, "review": P}, open(cp, "w"))
    assert decide(c + " --tiles", d) is None                                            # both given: the final records
    old = os.path.join(d, "projects", "memory-shop", "studio"); os.makedirs(old)        # a video from before keeps its V2 approval
    json.dump(G, open(os.path.join(old, "..", "gates.json"), "w"))
    assert "v2_yes" in decide(c.replace("projects/v/", "projects/memory-shop/") + " --tiles", d)
    assert decide(c + " --tiles --from 0 --to 300", d) is None
    time.sleep(0.02); open(os.path.join(d, "projects", "v", "studio", "S2Shots.lua"), "w").write("--")
    json.dump({"overlap_check": P, "tech_check": P, "shot_mix": {"result": "PASS", "unix": time.time() - 60}}, open(cp, "w"))
    assert "stale" in decide("python scripts/roblox/studio_rec.py projects/v/studio/S2Shots.lua out --to 100", d)


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))   # PowerShell pipes add a BOM
    cmd = (data.get("tool_input") or {}).get("command", "")
    why = decide(cmd, os.path.join(here, "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
