"""The checks tick their own boxes (zaiyh 2026-12-14: "take the pen away"). Every check script calls record() with its
real result; it lands in projects/<video>/checks.json. Claude may not write that file (scripts/hooks/guard.py blocks it);
the recording and send hooks trust only what is in it.

checks.json: {"<check>": {"result": "PASS"|"FAIL", "unix": <time>, "at": "<local time>", "target": "...", "summary": "..."}}
A result counts as FRESH when it is newer than the video's projects/<video>/studio/Shots.lua (else the code changed
after the check ran)."""
import glob, json, os, re, time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def live_gates(root=ROOT):
    """the open videos' gates.json files; a video zaiyh closed ("closed" set in its gates.json) is never the live one.
    Two computers, two videos (zaiyh 2026-12-31): .claude/live_video.txt (never in git) names the one this computer works on."""
    out = []
    try: mine = open(os.path.join(root, ".claude", "live_video.txt"), encoding="utf-8-sig").read().strip()
    except OSError: mine = ""
    for g in glob.glob(os.path.join(root, "projects", "*", "gates.json")):
        try:
            if json.load(open(g, encoding="utf-8-sig")).get("closed"):
                continue
        except (OSError, ValueError):
            pass
        out.append(g)
    return [g for g in out if os.path.basename(os.path.dirname(g)) == mine] or out


def video_for(target, root=ROOT):
    """the video a check is about: a projects/<v>, renders/<v> or out/<v> folder named in its target, else the live video
    (the gates.json changed most recently, as the session brief picks it)"""
    names = {os.path.basename(os.path.dirname(g)) for g in glob.glob(os.path.join(root, "projects", "*", "gates.json"))}
    m = re.search(r"(?:projects|renders|out)[\\/]+([\w.-]+)", str(target or "").replace(os.sep, "/"))
    if m and m.group(1) in names:
        return m.group(1)
    files = live_gates(root)
    return os.path.basename(os.path.dirname(max(files, key=os.path.getmtime))) if files else None


def record(check, passed, summary="", target="", root=ROOT):
    v = video_for(target, root)
    if not v:
        return None
    p = os.path.join(root, "projects", v, "checks.json")
    try:
        d = json.load(open(p, encoding="utf-8-sig"))
    except (OSError, ValueError):
        d = {}
    d[check] = {"result": "PASS" if passed else "FAIL", "unix": time.time(), "at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "target": str(target), "summary": str(summary)[:300]}
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
    with open(os.path.join(root, "projects", v, "checks.log"), "a", encoding="utf-8") as f:
        f.write(f"{d[check]['at']} {check} {d[check]['result']} {target} | {d[check]['summary']}\n")
    print(f"[checklog] {v}: {check} {d[check]['result']}")
    return v


# Videos already under way (or finished) when the 2026-12-26 workflow came in keep the gates they started with; every other
# video is on the new ones. Never add a new video here.
BEFORE_DIRECTIVE = {"back-row", "blue-door", "class-photo", "eyes-down", "memory-shop", "name-bell", "one-more-second", "raffle",
                    "shield-summon", "sky-drill", "star-gap", "streetlight", "well"}


def strict(video):
    return bool(video) and video not in BEFORE_DIRECTIVE


def reviewed(video, sent, root=ROOT):
    """was THIS file the one the reviewer passed? (a phone copy of it counts, by its name)"""
    norm = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"\bphone\b", "", os.path.splitext(os.path.basename(s))[0].lower()))
    try:
        e = json.load(open(os.path.join(root, "projects", video, "checks.json"), encoding="utf-8-sig")).get("review") or {}
    except (OSError, ValueError):
        return False
    return e.get("result") == "PASS" and norm(str(e.get("target", "")).split("|")[-1]) == norm(sent)


def shots_files(video, root=ROOT):
    """every shot file of the video: projects/<video>/studio/*shots*.lua (Shots.lua, V1Shots.lua, S2Shots.lua, ...)"""
    return [f for f in glob.glob(os.path.join(root, "projects", video, "studio", "*.lua")) if "shots" in os.path.basename(f).lower()]


def missing(video, need, root=ROOT, fresh=True, shots=None):
    """the checks in `need` that have no PASS (or only a stale one) for this video, with why. Fresh = newer than
    `shots` (the shot file being recorded) or, without it, the video's NEWEST shot file (2026-12-24: One More Second
    has a shot file per scene and no Shots.lua, so nothing was ever stale)."""
    try:
        d = json.load(open(os.path.join(root, "projects", video, "checks.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        d = {}
    files = [shots] if shots and os.path.exists(shots) else shots_files(video, root)
    since = max((os.path.getmtime(f) for f in files), default=0) if fresh else 0
    out = []
    for c in need:
        e = d.get(c)
        if not e:
            out.append(f"{c} (never run)")
        elif e.get("result") != "PASS":
            out.append(f"{c} (last run FAILED {e.get('at')})")
        elif e.get("unix", 0) < since:
            out.append(f"{c} (stale: the shot file changed after it ran)")
    return out


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp()
    for v in ("old", "new"):
        os.makedirs(os.path.join(d, "projects", v, "studio")); json.dump({}, open(os.path.join(d, "projects", v, "gates.json"), "w"))
        time.sleep(0.02)
    assert video_for("renders/old/v1_full", d) == "old" and video_for("C:/x/frames", d) == "new"
    assert missing("new", ["look_check"], d) == ["look_check (never run)"]
    record("look_check", False, "x", "", d); assert "FAILED" in missing("new", ["look_check"], d)[0]
    record("look_check", True, "x", "", d); assert missing("new", ["look_check"], d) == []
    time.sleep(0.02); open(os.path.join(d, "projects", "new", "studio", "Shots.lua"), "w").write("--")
    assert "stale" in missing("new", ["look_check"], d)[0] and missing("new", ["look_check"], d, fresh=False) == []
    json.dump({"closed": "done"}, open(os.path.join(d, "projects", "new", "gates.json"), "w"))
    assert video_for("C:/x/frames", d) == "old" and video_for("renders/new/a.mp4", d) == "new"


if __name__ == "__main__":
    _selfcheck(); print("ok")
