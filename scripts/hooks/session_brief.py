"""SessionStart hook (also fires after a chat is condensed): prints the whole rules page (workflow/RULES.md, under 20 lines), then a
few lines on the live video: what is done, what is next and which file to read for it. Nothing else: a long message was printed
until 2026-12-31 and not followed (zaiyh: "waive rules: set up the new workflow").
The live video = the open (not "closed") projects/<video>/gates.json changed most recently. Stdout becomes session context."""
import json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roblox"))
from checklog import missing, live_gates, strict
import waivers

# gate key -> (what it means, stage file to read before doing it). Only for the videos in checklog.BEFORE_DIRECTIVE.
GATES = [
    ("script_yes", "zaiyh approved my script + title written from his idea (N words = M:SS)", "workflow/stages/01-story.md"),
    ("voice_yes", "I made the voice with ElevenLabs and voice_check PASSED (zaiyh handed voice over)", "workflow/stages/03-preproduction.md"),
    ("look_gate", "every set and the cast passed their look samples; look_check PASS (ticked by the check itself)", "workflow/stages/04-environment.md + workflow/stages/05-characters.md"),
    ("plan_yes", "zaiyh approved the shot plan (table: who does what, camera, reference clip, what must not change)", "workflow/stages/03-preproduction.md"),
    ("v1_yes", "zaiyh said yes to the V1 first-scene clip", "workflow/stages/06-shots.md"),
    ("storyboard_sent", "storyboard + shot list sent to zaiyh", "workflow/stages/06-shots.md"),
    ("v2_yes", "zaiyh said yes to the V2 draft cut (his words)", "workflow/stages/07-artistic-review.md"),
    ("v3_yes", "zaiyh approved the V3 final", "workflow/stages/10-final.md"),
]

# five stops (zaiyh 2026-12-31): script, rough cut, first clip, draft, final
GATES3 = [
    ("script_yes", "STOP 1, SCRIPT", "workflow/stages/01-story.md"),
    ("plan_yes", "shot cards filled in and checked by me (not a stop)", "workflow/stages/03-preproduction.md"),
    ("voice_yes", "voice made, voice_check PASS (not a stop)", "workflow/stages/03-preproduction.md"),
    ("roughcut_yes", "STOP 2, ROUGH CUT: the whole video in simple stills with the voice", "workflow/stages/03-preproduction.md"),
    ("look_stills", "every set and main character finished: file names of their stills", "workflow/stages/04-environment.md + workflow/stages/05-characters.md"),
    ("v1_yes", "STOP 3, FIRST CLIP, with those stills", "workflow/stages/06-shots.md"),
    ("v2_yes", "STOP 4, DRAFT", "workflow/stages/09-post.md"),
    ("v3_yes", "STOP 5, FINAL", "workflow/stages/10-final.md"),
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
    try:
        rules = re.sub(r"^# .*\n+", "", open(os.path.join(root, "workflow", "RULES.md"), encoding="utf-8").read()).strip()
    except OSError:
        rules = "workflow/RULES.md is missing: tell zaiyh."
    lines = ["THE RULES (workflow/RULES.md)", rules, ""]
    files = live_gates(root)
    if not files:
        return "\n".join(lines + ["No video open (none has a gates.json, or all are \"closed\"). New video: create projects/<video>/gates.json with the keys "
                + ", ".join(k for k, _, _ in GATES3) + " (empty strings) and \"sent\": {}, then read workflow/MASTER.md and workflow/stages/00-session.md."])
    gp = max(files, key=os.path.getmtime)
    video = os.path.basename(os.path.dirname(gp))
    try:
        g = json.load(open(gp, encoding="utf-8-sig"))
    except ValueError:
        return "\n".join(lines + [f"projects/{video}/gates.json is not valid JSON: fix it first."])
    lines.append(f"LIVE VIDEO: {video}. Read projects/{video}/state.md first.")
    # a video zaiyh had already seen moving, or as a storyboard, when the rough cut came in does not go back to it
    past = done(g, "v1_yes") or done(g, "storyboard_sent")
    gates = [x for x in GATES3 if not (x[0] == "roughcut_yes" and past)] if strict(video) else GATES
    ok = lambda k: not missing(video, ["look_check"], root, fresh=False) if k == "look_gate" else done(g, k)
    left = [x for x in gates if not ok(x[0])]
    lines.append("Done: " + (", ".join(k for k, _, _ in gates if ok(k)) or "nothing yet"))
    if left:
        k, what, sec = left[0]
        later = [w.split(":")[0].split(", with")[0] for _, w, _ in left[1:] if w.startswith("STOP")]
        lines.append(f"NEXT: {what} [{k}]. Read {sec}. Then: {'; '.join(later) or 'nothing'}.")
        pm = past_mistakes(root, sec)
        if pm:
            lines.append("Mistakes that came back at this step:"); lines += pm
    else:
        lines.append("Every gate is done: this video is finished. Do workflow/stages/11-learning.md, then update Vault/Videos.md.")
    try:
        ck = json.load(open(os.path.join(root, "projects", video, "checks.json"), encoding="utf-8-sig"))
        lines.append("Checks that last FAILED: " + (", ".join(f"{c} ({e['at'][5:16]})" for c, e in ck.items() if e["result"] != "PASS") or "none"))
    except (OSError, ValueError):
        pass
    hrs = started_hours(root, video)
    if hrs is not None:
        lines.append(f"Started {hrs:.0f} hours ago. Budget: about 4 h of work for 1 min, 5.5 h for 2 min.")
    w = waivers.listing(root, video)
    if w:
        lines.append("Waivers from zaiyh: " + "; ".join(w))
    return "\n".join(lines)


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "workflow"))
    assert "No video open" in brief(d) and "RULES.md is missing" in brief(d)
    open(os.path.join(d, "workflow", "RULES.md"), "w").write("# Rules\n\n1. One rule\n")
    for v in ("old", "new"):
        os.makedirs(os.path.join(d, "projects", v)); json.dump({}, open(os.path.join(d, "projects", v, "gates.json"), "w")); time.sleep(0.05)
    put = lambda **g: json.dump(g, open(os.path.join(d, "projects", "new", "gates.json"), "w"))
    put(script_yes="ok", plan_yes="ok", voice_yes="ok"); out = brief(d)
    assert "1. One rule" in out and "LIVE VIDEO: new" in out and "NEXT: STOP 2, ROUGH CUT" in out and "03-preproduction" in out, out
    assert "Then: STOP 3, FIRST CLIP; STOP 4, DRAFT; STOP 5, FINAL." in out, out
    open(os.path.join(d, "workflow", "mistakes.md"), "w").write("| M10 | 4 | Grain | look |\n| M25 | 9 | Sound | hear |\n| M04 | 1 | Ending | read |\n")
    put(script_yes="ok", plan_yes="ok", voice_yes="ok", roughcut_yes="ok"); out = brief(d); assert "Grain" in out and "Sound" not in out and "[look_stills]" in out, out
    put(script_yes="ok", plan_yes="ok", voice_yes="ok", look_stills="x", v1_yes="ok", storyboard_sent="ok"); assert "NEXT: STOP 4, DRAFT" in brief(d), brief(d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    print(brief(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
