"""The checks tick their own boxes (zaiyh 2026-12-14: "take the pen away"). Every check script calls record() with its
real result; it lands in projects/<video>/checks.json. Claude may not write that file (scripts/hooks/guard.py blocks it);
the recording and send hooks trust only what is in it.

checks.json: {"<check>": {"result": "PASS"|"FAIL", "unix": <time>, "at": "<local time>", "target": "...", "summary": "..."}}
A result counts as FRESH when it is newer than the video's projects/<video>/studio/Shots.lua (else the code changed
after the check ran)."""
import glob, json, os, re, time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def live_gates(root=ROOT):
    """the open videos' gates.json files; a video zaiyh closed ("closed" set in its gates.json) is never the live one"""
    out = []
    for g in glob.glob(os.path.join(root, "projects", "*", "gates.json")):
        try:
            if json.load(open(g, encoding="utf-8-sig")).get("closed"):
                continue
        except (OSError, ValueError):
            pass
        out.append(g)
    return out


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


def missing(video, need, root=ROOT, fresh=True):
    """the checks in `need` that have no PASS (or only a stale one) for this video, with why"""
    try:
        d = json.load(open(os.path.join(root, "projects", video, "checks.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        d = {}
    shots = os.path.join(root, "projects", video, "studio", "Shots.lua")
    since = os.path.getmtime(shots) if fresh and os.path.exists(shots) else 0
    out = []
    for c in need:
        e = d.get(c)
        if not e:
            out.append(f"{c} (never run)")
        elif e.get("result") != "PASS":
            out.append(f"{c} (last run FAILED {e.get('at')})")
        elif e.get("unix", 0) < since:
            out.append(f"{c} (stale: Shots.lua changed after it ran)")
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
