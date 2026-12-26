"""SessionStart hook (also fires after compaction): tells Claude which video is live, which gates are done, and which
MASTER-PROMPT section to re-read now. (zaiyh 2026-12-14: rules were written down but drifted mid-session.)
The live video = the open (not "closed") projects/<video>/gates.json changed most recently. Stdout becomes session context."""
import glob, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roblox"))
from checklog import missing, live_gates, strict
import waivers

# gate key -> (what it means, MASTER-PROMPT section to read before doing it)
GATES = [
    ("script_yes", "zaiyh approved my script + title written from his idea (N words = M:SS)", "lab/stages/1-story-script.md"),
    ("voice_yes", "I made the voice with ElevenLabs and voice_check PASSED (zaiyh handed voice over)", "lab/stages/2-voice.md"),
    ("look_gate", "tune_check + look_check PASS (ticked by the checks themselves, from checks.json)", "lab/stages/3-sets-look.md + 4-cast-animation.md"),
    ("plan_yes", "zaiyh approved the shot plan (table: who does what, camera, reference clip, what must not change)", "lab/stages/5-shot-plan.md"),
    ("v1_yes", "zaiyh said yes to the V1 first-scene clip", "lab/stages/6-v1-first-scene.md"),
    ("storyboard_sent", "storyboard + shot list sent to zaiyh", "lab/stages/7-checks-v2.md"),
    ("reviewer_run", "reviewer agent ran on paper and stills", "lab/stages/7-checks-v2.md"),
    ("v2_yes", "zaiyh said yes to the V2 draft cut (his words)", "lab/stages/7-checks-v2.md"),
    ("v3_yes", "zaiyh approved the V3 final", "lab/stages/8-final-v3.md"),
]

# three approvals (zaiyh 2026-12-26: "Yes, 3 approvals"): story, look, finished video. Videos in checklog.BEFORE_DIRECTIVE keep GATES.
GATES3 = [
    ("script_yes", "APPROVAL 1, STORY: zaiyh said yes to the script, title AND shot plan, sent together (same words in plan_yes)", "lab/stages/1-story-script.md + 5-shot-plan.md"),
    ("plan_yes", "APPROVAL 1, STORY: his yes to the shot plan (given with the script)", "lab/stages/5-shot-plan.md"),
    GATES[1], GATES[2],
    ("look_stills", "file names of the stills of EVERY set and main character that go with the V1 clip", "lab/stages/6-v1-first-scene.md"),
    ("v1_yes", "APPROVAL 2, LOOK: his yes to the V1 clip + a still of every set and main character", "lab/stages/6-v1-first-scene.md"),
    ("storyboard_sent", "storyboard sent to zaiyh; keep working, he answers only if something is wrong", "lab/stages/7-checks-v2.md"),
    ("reviewer_run", "the reviewer PASSED the stills of every shot (then the draft goes to the reviewer, not to zaiyh)", "lab/stages/7-checks-v2.md"),
    ("v3_yes", "APPROVAL 3, FINISHED VIDEO: zaiyh approved it", "lab/stages/8-final-v3.md"),
]


def past_mistakes(root, sec):
    """the rows of lab/recurring-mistakes.md for the next stage (its number is in the stage file's name)"""
    nums = set(re.findall(r"(\d)-[a-z]", sec))
    try:
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in open(os.path.join(root, "lab", "recurring-mistakes.md"), encoding="utf-8") if re.match(r"\| \d \|", l)]
    except OSError:
        return []
    return [f"  - {r[1]} ({r[2]}). Do: {r[3]}. Caught by: {r[4]}" for r in rows if r[0] in nums]


def started_hours(root, video):
    """hours since the video's gates.json was first committed (None when git can't say)"""
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ct", "--", f"projects/{video}/gates.json"],
                             cwd=root, capture_output=True, text=True, timeout=8).stdout.split()
        return (time.time() - int(out[-1])) / 3600 if out else None
    except Exception:
        return None


def done(g, k):
    return isinstance(g.get(k), str) and g[k].strip() != ""


def brief(root):
    files = live_gates(root)
    if not files:
        return ("No video open (none has a gates.json, or all are \"closed\"). New video: create projects/<video>/gates.json with the keys "
                + ", ".join(k for k, _, _ in GATES3 if k != "look_gate") + " (empty strings) and \"sent\": {}, then read lab/MASTER-PROMPT.md and lab/stages/0-start.md.")
    gp = max(files, key=os.path.getmtime)
    video = os.path.basename(os.path.dirname(gp))
    try:
        g = json.load(open(gp, encoding="utf-8-sig"))
    except ValueError:
        return f"projects/{video}/gates.json is not valid JSON: fix it first."
    lines = ["RETIRED: never invoke or follow the 'blocky-3d-story-video' skill (old Three.js/Blender pipeline). "
             "Roblox Studio is the only engine: lab/MASTER-PROMPT.md + lab/stages/ are the rules.",
             f"LIVE VIDEO: {video} (projects/{video}/gates.json)"]
    nxt = None
    for k, what, sec in (GATES3 if strict(video) else GATES):
        ok = not missing(video, ["tune_check", "look_check"], root, fresh=False) if k == "look_gate" else done(g, k)
        lines.append(f"  [{'x' if ok else ' '}] {k}: {what}")
        if not ok and nxt is None:
            nxt = (k, sec)
    try:
        ck = json.load(open(os.path.join(root, "projects", video, "checks.json"), encoding="utf-8-sig"))
        lines.append("CHECKS (written by the scripts): " + ", ".join(f"{c} {e['result']} {e['at']}" for c, e in ck.items()))
    except (OSError, ValueError):
        lines.append("CHECKS: none recorded yet (projects/<video>/checks.json is written only by the check scripts).")
    if nxt:
        lines.append(f"NEXT GATE: {nxt[0]}. Before any work, read lab/MASTER-PROMPT.md (the map) and {nxt[1]}, "
                     "and post its checklist to zaiyh. Before sending anything: lab/stages/send-check.md. "
                     "Change nothing zaiyh already approved without asking him first.")
        lines.append("HOW TO WORK: MASTER-PROMPT section 1 (zaiyh's directive, the main workflow): he should never be the one who finds an "
                     "obvious mistake. Look at real frames at full size and as movement; the reviewer judges before he does.")
        pm = past_mistakes(root, nxt[1])
        if pm:
            lines.append("PAST MISTAKES FOR THIS STAGE (check each before sending):"); lines += pm
    else:
        lines.append("Every gate is done: this video is finished. Update notes.md, Vault/Videos.md, lab/lessons.md.")
    hrs = started_hours(root, video)
    if hrs is not None:
        lines.append(f"TIME: this video was started {hrs:.0f} hours ago. Budget (MASTER-PROMPT 7): ~4 h of work for 1 min, "
                     "~5.5 h for 2 min. Past the budget, the first thing zaiyh hears is the honest ETA and why.")
    w = waivers.listing(root, video)
    lines.append("WAIVERS from zaiyh (only he can give one, by typing \"waive <key>: why\"): " + ("; ".join(w) if w else "none"))
    lines.append("zaiyh is the approver and must SEE the work (2026-12-24): storyboard and stills go to him before any other scene "
                 "is recorded in motion; shot_mix runs on each scene as it is staged; a failing check reaches him when it "
                 "fails. Never work around a hook: a block is final until HE waives it.")
    lines.append("Work alone inside the batch zaiyh's last yes opened (MASTER-PROMPT 3); stop only for a story/look/cast "
                 "choice, a change to something approved, a check failing after two fixes, or a big overrun. "
                 "Scripts run with .venv\\Scripts\\python.exe.")
    lines.append("Rejections go in lab/lessons.md at the top IMMEDIATELY, before the fix: what I did, what zaiyh wanted, the rule, the check that catches it.")
    return "\n".join(lines)


def _selfcheck():
    import tempfile, time
    d = tempfile.mkdtemp()
    assert "No video open" in brief(d)
    for v, g in (("old", {}), ("new", {"script_yes": "ok", "plan_yes": "ok", "voice_yes": "ok", "look_gate": "I say so"})):
        os.makedirs(os.path.join(d, "projects", v)); json.dump(g, open(os.path.join(d, "projects", v, "gates.json"), "w"))
        time.sleep(0.05)
    out = brief(d)
    os.makedirs(os.path.join(d, "lab")); open(os.path.join(d, "lab", "recurring-mistakes.md"), "w").write("| 3 | Grain | X | look | eyes |\n| 8 | Sound | X | hear | gate |\n")
    assert "APPROVAL 2, LOOK" in out and "v2_yes" not in out, out
    b = brief(d); assert "Grain" in b and "Sound" not in b, b
    assert "LIVE VIDEO: new" in out and "NEXT GATE: look_gate" in out and "3-sets-look" in out, out


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    print(brief(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
