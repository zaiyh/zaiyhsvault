"""PreToolUse hook on SendUserFile: no video reaches zaiyh until it has passed ("Never send a known fault").

For a video file (.mp4/.mov/.webm), the video it belongs to (a projects/<v> or renders/<v> folder in its path, else the
live video) needs:
  1. fresh PASSes, written by the checks themselves into projects/<v>/checks.json: look_check, video_check,
     overlap_check, tech_check, shot_mix (fresh = newer than the video's newest shot file). After v1_yes a
     one-scene shot_mix (--part) does not count: the whole video's mix is measured (2026-12-24: zero wides in 59 shots);
  2. the eyes half of the send check written down: gates.json "sent": {"<file name>": "<what I looked at>"}.
Videos started after 2026-12-26 (checklog.strict; zaiyh's directive, lab/DIRECTIVE.md 10-11) also need:
  3. zfight (no flickering faces in the set). No reviewer since 2026-12-29 (zaiyh: "waive rules: drop the reviewer");
  4. after v1_yes: approved_check (what he approved has not changed); after storyboard_sent: sound_match and phone_mix;
  5. the eyes note for stills and sheets too (2026-12-26, Class Photo: a sheet went out unchecked).
  6. for his look approval (a file with V1 in its name, before v1_yes): look_stills = the stills of EVERY set and main
     character that go with it (zaiyh 2026-12-26: three approvals; the look is approved whole, not one scene of it).
  7. camera_move (record.py: no still shots, the planned zooms are there), on videos with the rough cut stop.
A FAIL of look_check no longer blocks (zaiyh 2027-01-02: "waive rules: look_check still runs and is reported, but a fail no
longer blocks a send"). It must still have run since the last change to the shots, and the file's "sent" note must name look_check.
Two kinds of video are not the live video's footage (zaiyh 2026-12-31, "waive rules: set up the new workflow"; test clips he had
asked for were blocked). They need the eyes note only:
  - a TEST: a file under lab/ or library/, or in an out/ folder whose name has "test" in it;
  - the ROUGH CUT (STOP 2): exactly the file scripts/roughcut.py made, known by its fingerprint, not by its name.
Only zaiyh can waive a check or the eyes note: he types "waive <key>: why" in chat (scripts/hooks/waivers.py).
Older videos' stills, and all documents, pass freely."""
import glob, hashlib, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, "..", "roblox"))
from checklog import missing, shots_files, video_for, strict
import waivers


def part_only(root, v):
    """the checks whose recorded PASS covers one scene only, once the video is past its first clip"""
    try:
        g = json.load(open(os.path.join(root, "projects", v, "gates.json"), encoding="utf-8-sig"))
        c = json.load(open(os.path.join(root, "projects", v, "checks.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        return []
    past_v1 = isinstance(g.get("v1_yes"), str) and g["v1_yes"].strip() != ""
    return [k for k in ("shot_mix", "camera_move", "overlap_check") if past_v1 and str((c.get(k) or {}).get("summary", "")).endswith(", part")]


def look_told(root, v, f):
    """look_check ran on the code as it is now, failed, and the file's own note says so: reported, not blocking"""
    try:
        e = json.load(open(os.path.join(root, "projects", v, "checks.json"), encoding="utf-8-sig"))["look_check"]
        note = json.load(open(os.path.join(root, "projects", v, "gates.json"), encoding="utf-8-sig"))["sent"][os.path.basename(f)]
        return e["result"] == "FAIL" and "look_check" in note and e["unix"] >= max((os.path.getmtime(s) for s in shots_files(v, root)), default=0)
    except (OSError, ValueError, KeyError, TypeError):
        return False


def is_test(f):
    return bool(re.search(r"(^|[\\/])(lab|library)[\\/]|(^|[\\/])out[\\/][^\\/]*test[^\\/]*[\\/]", f, re.I))


def is_rough(root, v, f):
    try:
        e = json.load(open(os.path.join(root, "projects", v, "checks.json"), encoding="utf-8-sig"))["roughcut"]
        return e["result"] == "PASS" and e["summary"] == hashlib.sha256(open(f if os.path.isabs(f) else os.path.join(root, f), "rb").read()).hexdigest()
    except (OSError, ValueError, KeyError, TypeError):
        return False

VIDEO = (".mp4", ".mov", ".webm")
STILL = (".jpg", ".jpeg", ".png", ".webp")
NEED = ["look_check", "video_check", "overlap_check", "tech_check", "shot_mix"]


def extra(root, v):
    """the checks a video on the 2026-12-26 workflow needs on top of NEED"""
    if not strict(v):
        return []
    try:
        g = json.load(open(os.path.join(root, "projects", v, "gates.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        g = {}
    yes = lambda k: isinstance(g.get(k), str) and g[k].strip() != ""
    draft = yes("storyboard_sent") or (yes("v1_yes") and yes("roughcut_yes"))
    return ["zfight"] + (["camera_move"] if "roughcut_yes" in g else []) + (["approved_check"] if yes("v1_yes") else []) + (["sound_match", "phone_mix"] if draft else [])


def look_part(root, v, f):
    """True when this is the look approval (V1) and the stills of every set and main character are not with it"""
    if not strict(v) or not re.search(r"(?<![A-Za-z0-9])V1(?![0-9])", os.path.basename(f), re.I) or waivers.active(root, "look_stills", v):
        return False
    try:
        g = json.load(open(os.path.join(root, "projects", v, "gates.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    return not str(g.get("v1_yes") or "").strip() and not str(g.get("look_stills") or "").strip()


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
    # a still counts as a video's own only when its path says so: a game's picture is none of this hook's business
    stills = [f for f in files if f.lower().endswith(STILL) and re.search(r"(projects|renders|out)[\\/]", f)]
    if not vids and not stills:
        return None
    why, noted = [], eyes_noted(root)
    for f in stills:
        v = video_for(f, root)
        if v and strict(v) and re.search(rf"[\\/]{re.escape(v)}[\\/]", f) and os.path.basename(f) not in noted and not waivers.active(root, "eyes", v):
            why.append(f"{os.path.basename(f)}: look at it at full size, then write what you saw in gates.json \"sent\"")
    for f in vids:
        v = video_for(f, root)
        if is_test(f) or (v and is_rough(root, v, f)):
            if os.path.basename(f) not in noted and not (v and waivers.active(root, "eyes", v)):
                why.append(f"{os.path.basename(f)}: watch it, then write what you saw in gates.json \"sent\"")
            continue
        need = NEED + (extra(root, v) if v else [])
        bad = missing(v, need, root) if v else ["no video folder with a gates.json"]
        bad += [f"{k} (only one scene was checked: run record.py on the whole video)" for k in (part_only(root, v) if v else []) if not any(b.startswith(k) for b in bad)]
        bad = [b for b in bad if not (v and waivers.active(root, b.split(" ")[0], v))]
        if v and look_told(root, v, f):
            bad = [b for b in bad if not b.startswith("look_check ")]
        if v and look_part(root, v, f):
            why.append(f"{os.path.basename(f)}: the look approval needs a still of every set and main character with it "
                       '(gates.json "look_stills": their file names)')
        if bad:
            why.append(f"{os.path.basename(f)} ({v}): checks not passed: " + "; ".join(bad))
        if os.path.basename(f) not in noted and not (v and waivers.active(root, "eyes", v)):
            why.append(f"{os.path.basename(f)}: the eyes half of workflow/send.md isn't written down "
                       '(gates.json "sent": {"<file name>": "<what I looked at>"})')
    if why:
        return ("Send blocked. " + " | ".join(why) + ". Never send a known fault, and never hand zaiyh the file's path "
                "or a link to it instead: a blocked video stays unsent. Only zaiyh can waive a check, by typing in chat: "
                "waive <check>: <why>.")
    return None


def _selfcheck():
    import tempfile, time
    now = time.time()

    def world(v, gates, checks, **more):
        d = tempfile.mkdtemp(); p = os.path.join(d, "projects", v); os.makedirs(p)
        c = {k: {"result": "PASS", "unix": now, "target": f"projects/{v}|a.mp4"} for k in checks}
        for k, x in more.items(): c[k].update(x)
        json.dump(gates, open(os.path.join(p, "gates.json"), "w")); json.dump(c, open(os.path.join(p, "checks.json"), "w"))
        return d
    sent = {"a.mp4": "read", "b.mp4": "read", "a (phone).mp4": "read", "a beside Old Souls.mp4": "read"}
    # a video that was under way on 2026-12-26 keeps exactly the gates it had
    d = world("class-photo", {}, [])
    assert decide(["a.png", "out/class-photo/s.png"], d) is None
    r = decide(["renders/class-photo/a.mp4"], d); assert "never run" in r and "eyes" in r and "zfight" not in r, r
    assert "eyes" in decide(["renders/class-photo/a.mp4"], world("class-photo", {}, NEED))
    d = world("class-photo", {"v1_yes": "x", "sent": sent}, NEED); assert decide(["C:/x/renders/class-photo/a.mp4"], d) is None
    d = world("class-photo", {"v1_yes": "x", "sent": sent}, NEED, shot_mix={"summary": "W0 F1 M1 C1 I0, 0 closer, part"})
    assert "only one scene" in decide(["renders/class-photo/a.mp4"], d)
    waivers.add(d, ["shot_mix"], "class-photo", "waive shot_mix: test"); assert decide(["renders/class-photo/a.mp4"], d) is None
    # a look_check fail passes only when it is fresh and named in the file's note; nothing else is let through with it
    told, fail = {"sent": {"a.mp4": "look_check FAIL: sharpness"}}, {"look_check": {"result": "FAIL"}}
    a = ["renders/v/a.mp4"]; ok = NEED + ["zfight"]
    assert decide(a, world("v", told, ok, **fail)) is None
    assert "look_check" in decide(a, world("v", {"sent": sent}, ok, **fail))
    assert "never run" in decide(a, world("v", told, ok[1:]))
    assert "video_check" in decide(a, world("v", told, ok, **fail, video_check={"result": "FAIL"}))
    d = world("v", told, ok, **fail); os.makedirs(os.path.join(d, "projects", "v", "studio"))
    s = os.path.join(d, "projects", "v", "studio", "Shots.lua"); open(s, "w").close(); os.utime(s, (now + 60, now + 60))
    assert "look_check" in decide(a, d)
    # a new video: each new check is needed, at its own stage
    r = decide(["renders/v/a.mp4"], world("v", {"sent": sent}, NEED)); assert "zfight" in r and "review" not in r and "approved_check" not in r, r
    d = world("v", {"sent": sent}, NEED + ["zfight"])
    assert decide(["renders/v/a.mp4"], d) is None and decide(["renders/v/a (phone).mp4"], d) is None and decide(["renders/v/a beside Old Souls.mp4"], d) is None
    assert "eyes" in decide(["renders/v/c.mp4"], d)
    assert "full size" in decide(["renders/v/s.png"], d) and decide(["notes.pdf", "game-design/x/out/s.png"], d) is None
    r = decide(["renders/v/a.mp4"], world("v", {"v1_yes": "x", "storyboard_sent": "x", "sent": sent}, NEED + ["zfight"]))
    assert "approved_check" in r and "sound_match" in r and "phone_mix" in r, r
    # tests and the rough cut need the eyes note only; a file that is only called a rough cut is not one
    d = world("v", {"roughcut_yes": "", "sent": sent}, ["roughcut"], roughcut={"summary": hashlib.sha256(b"rough").hexdigest()}); p = os.path.join(d, "projects", "v")
    open(os.path.join(p, "a.mp4"), "wb").write(b"rough"); open(os.path.join(p, "b.mp4"), "wb").write(b"real footage")
    assert decide(["projects/v/a.mp4"], d) is None and "camera_move" in decide(["projects/v/b.mp4"], d)
    assert decide(["out/cam-test/a.mp4", "lab/x/b.mp4"], d) is None and "watch it" in decide(["out/cam-test/new.mp4"], d) and "never run" in decide(["renders/latest/b.mp4"], d)
    s1 = {"v V1.mp4": "read"}; g1 = {"sent": s1}; d = world("v", g1, NEED + ["zfight"], )
    assert "every set" in decide(["renders/v/v V1.mp4"], d) and "every set" not in decide(["renders/v/a.mp4"], d)
    assert decide(["renders/v/v V1.mp4"], world("v", {**g1, "look_stills": "sets.jpg, cast.jpg"}, NEED + ["zfight"])) is None
    assert "every set" not in str(decide(["renders/class-photo/v V1.mp4"], world("class-photo", g1, NEED)))


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    files = (data.get("tool_input") or {}).get("files") or []
    why = decide(files, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
