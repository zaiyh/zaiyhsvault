"""SessionStart hook (also fires after compaction): tells Claude which video is live, which gates are done, and which
workflow stage to re-read now. (zaiyh 2026-12-14: rules were written down but drifted mid-session.)
The live video = the open (not "closed") projects/<video>/gates.json changed most recently. Stdout becomes session context."""
import glob, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roblox"))
from checklog import missing, live_gates, strict
import waivers

# gate key -> (what it means, stage file to read before doing it)
GATES = [
    ("script_yes", "zaiyh approved my script + title written from his idea (N words = M:SS)", "workflow/stages/01-story.md"),
    ("voice_yes", "I made the voice with ElevenLabs and voice_check PASSED (zaiyh handed voice over)", "workflow/stages/03-preproduction.md"),
    ("look_gate", "every set and the cast passed their look samples; look_check PASS (ticked by the check itself)", "workflow/stages/04-environment.md + workflow/stages/05-characters.md"),
    ("plan_yes", "zaiyh approved the shot plan (table: who does what, camera, reference clip, what must not change)", "workflow/stages/03-preproduction.md"),
    ("v1_yes", "zaiyh said yes to the V1 first-scene clip", "workflow/stages/06-shots.md"),
    ("storyboard_sent", "storyboard + shot list sent to zaiyh", "workflow/stages/06-shots.md"),
    ("reviewer_run", "reviewer agent ran on paper and stills", "workflow/stages/07-artistic-review.md"),
    ("v2_yes", "zaiyh said yes to the V2 draft cut (his words)", "workflow/stages/07-artistic-review.md"),
    ("v3_yes", "zaiyh approved the V3 final", "workflow/stages/10-final.md"),
]

# four stops (zaiyh 2026-12-27): script, first clip, draft, final. The shot plan is not a stop. Videos in checklog.BEFORE_DIRECTIVE keep GATES.
GATES3 = [
    ("script_yes", "STOP 1, SCRIPT: zaiyh said yes to the script and title. Nothing is made before it: no voice, sets, characters or shots", "workflow/stages/01-story.md"),
    ("plan_yes", "NOT a stop, do not ask zaiyh: the reviewer passed the shot plan (write the review's file name)", "workflow/stages/03-preproduction.md"),
    GATES[1], GATES[2],
    ("look_stills", "file names of the stills of EVERY set and main character that go with the V1 clip", "workflow/stages/06-shots.md"),
    ("v1_yes", "STOP 2, FIRST CLIP: his yes to the V1 clip + a still of every set and main character", "workflow/stages/06-shots.md"),
    ("storyboard_sent", "NOT a stop: storyboard sent to zaiyh; keep working, he answers only if something is wrong", "workflow/stages/06-shots.md"),
    ("reviewer_run", "the reviewer PASSED the stills of every shot (then record the draft)", "workflow/stages/07-artistic-review.md"),
    ("v2_yes", "STOP 3, DRAFT: his yes to the whole cut, sent with every small shot change listed", "workflow/stages/09-post.md"),
    ("v3_yes", "STOP 4, FINAL: zaiyh approved it", "workflow/stages/10-final.md"),
]


def past_mistakes(root, sec):
    """the rows of workflow/mistakes.md for the next stage (its number is in the stage file's name)"""
    nums = {str(int(n)) for n in re.findall(r"stages/(\d\d)-", sec)}
    try:
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in open(os.path.join(root, "workflow", "mistakes.md"), encoding="utf-8") if re.match(r"\| M\d+ \|", l)]
    except OSError:
        return []
    return [f"  - {r[0]} {r[2]}. Do: {r[3]}" for r in rows if r[1] in nums]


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
                + ", ".join(k for k, _, _ in GATES3 if k != "look_gate") + " (empty strings) and \"sent\": {}, then read workflow/MASTER.md and workflow/stages/00-session.md.")
    gp = max(files, key=os.path.getmtime)
    video = os.path.basename(os.path.dirname(gp))
    try:
        g = json.load(open(gp, encoding="utf-8-sig"))
    except ValueError:
        return f"projects/{video}/gates.json is not valid JSON: fix it first."
    lines = ["RETIRED: never invoke or follow the 'blocky-3d-story-video' skill (old Three.js/Blender pipeline). "
             "Roblox Studio is the only engine: workflow/MASTER.md + workflow/stages/ are the rules, with the skills in .claude/skills. Nothing in archive/ is a rule.",
             f"LIVE VIDEO: {video} (projects/{video}/gates.json)"]
    nxt = None
    for k, what, sec in (GATES3 if strict(video) else GATES):
        ok = not missing(video, ["look_check"], root, fresh=False) if k == "look_gate" else done(g, k)
        lines.append(f"  [{'x' if ok else ' '}] {k}: {what}")
        if not ok and nxt is None:
            nxt = (k, sec)
    try:
        ck = json.load(open(os.path.join(root, "projects", video, "checks.json"), encoding="utf-8-sig"))
        lines.append("CHECKS (written by the scripts): " + ", ".join(f"{c} {e['result']} {e['at']}" for c, e in ck.items()))
    except (OSError, ValueError):
        lines.append("CHECKS: none recorded yet (projects/<video>/checks.json is written only by the check scripts).")
    if nxt:
        lines.append(f"NEXT GATE: {nxt[0]}. Before any work, read workflow/MASTER.md, projects/{video}/state.md and {nxt[1]}, "
                     "and post its exit list to zaiyh. Before sending anything: workflow/send.md. "
                     "Change nothing zaiyh already approved without asking him first.")
        lines.append("HOW TO WORK: the loop in workflow/MASTER.md: aim, retrieve the skill and 2-4 references, hardest first, look blind, fix the cause. zaiyh should never be the one who finds an "
                     "obvious mistake. Look at real frames at full size and as movement; the reviewer judges before he does.")
        pm = past_mistakes(root, nxt[1])
        if pm:
            lines.append("PAST MISTAKES FOR THIS STAGE (check each before sending):"); lines += pm
    else:
        lines.append("Every gate is done: this video is finished. Do workflow/stages/11-learning.md, then update Vault/Videos.md.")
    hrs = started_hours(root, video)
    if hrs is not None:
        lines.append(f"TIME: this video was started {hrs:.0f} hours ago. Budget: ~4 h of work for 1 min, "
                     "~5.5 h for 2 min. Past the budget, the first thing zaiyh hears is the honest ETA and why.")
    w = waivers.listing(root, video)
    lines.append("WAIVERS from zaiyh (only he can give one, by typing \"waive <key>: why\"): " + ("; ".join(w) if w else "none"))
    lines.append("zaiyh is the approver and must SEE the work (2026-12-24): storyboard and stills go to him before any other scene "
                 "is recorded in motion; shot_mix runs on each scene as it is staged; a failing check reaches him when it "
                 "fails. Never work around a hook: a block is final until HE waives it.")
    lines.append("zaiyh is stopped four times only: script, first clip, draft, final. Between stops work alone; ask only for money, "
                 "a change to something approved, a check failing after two fixes, or a big overrun. "
                 "Scripts run with .venv\\Scripts\\python.exe.")
    lines.append("Rejections go in workflow/rejections.md at the top IMMEDIATELY, before the fix, by the method in workflow/learning.md.")
    return "\n".join(lines)


def _selfcheck():
    import tempfile, time
    d = tempfile.mkdtemp()
    assert "No video open" in brief(d)
    for v, g in (("old", {}), ("new", {"script_yes": "ok", "plan_yes": "ok", "voice_yes": "ok", "look_gate": "I say so"})):
        os.makedirs(os.path.join(d, "projects", v)); json.dump(g, open(os.path.join(d, "projects", v, "gates.json"), "w"))
        time.sleep(0.05)
    out = brief(d)
    os.makedirs(os.path.join(d, "workflow")); open(os.path.join(d, "workflow", "mistakes.md"), "w").write("| M10 | 4 | Grain | look |\n| M25 | 9 | Sound | hear |\n| M04 | 1 | Ending | read |\n")
    assert [x[4:7] for x in past_mistakes(d, "workflow/stages/01-story.md")] == ["M04"] and not past_mistakes(d, "workflow/stages/06-shots.md")
    assert all(s in out for s in ("STOP 1, SCRIPT", "STOP 2, FIRST CLIP", "STOP 3, DRAFT", "STOP 4, FINAL")) and "APPROVAL" not in out, out
    b = brief(d); assert "Grain" in b and "Sound" not in b, b
    assert "LIVE VIDEO: new" in out and "NEXT GATE: look_gate" in out and "04-environment" in out, out


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    print(brief(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
