"""QA auto-checks on a recording (lab/MASTER-PROMPT.md "NO-HICCUP SYSTEM" a): judges the per-frame samples that
studio_vrec.py took in Studio with QA.lua (qa.jsonl in the frames folder) plus the recorded frames themselves, and makes
the half-size contact sheet the QA reviewer agent (.claude/agents/qa-reviewer.md) looks at.
usage: python scripts/roblox/qa_check.py <frames_dir> [--sheet out.jpg] [--test]
Writes <frames_dir>/qa_report.txt; exit code 1 if any check fails. Failing frames are marked red on the sheet."""
import argparse, glob, json, os, re, sys
from collections import defaultdict

FEET_FLOAT, FEET_SINK = 0.35, -0.5     # studs under the lower foot: more = on thin air, less = inside the ground
SEAT = 0.25                            # studs between a hair/hat attachment and the head's
WALK_STEP, LEG_RANGE = 0.03, 10        # studs a frame a walker must travel; degrees its leg must swing over 10 frames
SPIN_MIN, SPIN_MAX = 0.03, 0.5         # radians a frame: slower reads as still, faster aliases to still (know-how "Spins")
STILL = 1.5                            # mean grey-level change over a shot below this: nothing moves


def module_hash(src):
    """same as QA.hash in Luau: over the UTF-8 bytes (BOM stripped, as push() sends it)"""
    h = 0
    for b in src.encode("utf-8"):
        h = (h * 31 + b) % 1000003
    return h


def stale_requires(shots_src, pushed):
    """b: modules required without :Clone() run Studio's cached old copy (Sky Drill: two fixes never reached the video)"""
    bad = []
    for name in pushed:
        if name in ("Shots", "QA"): continue
        for m in re.finditer(r"require\(\s*(?:SS|game\.ServerStorage|game:GetService\(\"ServerStorage\"\))\.(\w+)\s*(:Clone\(\))?\)", shots_src):
            if m.group(1) == name and not m.group(2): bad.append(name)
    return sorted(set(bad))


def load(d):
    head, rows = {}, {}
    for line in open(os.path.join(d, "qa.jsonl"), encoding="utf-8"):
        if not line.strip(): continue
        o = json.loads(line)
        if "hashes" in o: head = o
        else: rows[o["i"]] = o            # a re-recorded frame replaces its older sample
    return head, [rows[i] for i in sorted(rows)]


def judge(rows):
    """per-frame faults [(frame, text)] from the Studio samples"""
    bad = []
    by = {o["i"]: o for o in rows}
    for o in rows:
        i = o["i"]
        if o.get("wait", 0) >= 6 or o.get("queue", 0) > 0: bad.append((i, f"assets still loading ({o.get('queue')} in queue)"))
        for r in o["rigs"]:
            f = r.get("feet")
            if f is not None and f > FEET_FLOAT: bad.append((i, f"{r['n']} feet {f:.2f} studs above the ground"))
            if f is not None and f < FEET_SINK: bad.append((i, f"{r['n']} feet {-f:.2f} studs inside the ground"))
            if r.get("seat", 0) > SEAT: bad.append((i, f"{r['n']} {r.get('seatWho')} {r['seat']:.2f} studs off its seat"))
            prev = by.get(i - 1)
            pr = prev and next((x for x in prev["rigs"] if x["n"] == r["n"]), None)
            if r.get("walk") and pr and pr.get("walk") and prev.get("shot") == o.get("shot"):
                step = sum((a - b) ** 2 for a, b in zip(r["p"], pr["p"])) ** 0.5
                if step < WALK_STEP: bad.append((i, f"{r['n']} walking in place (moved {step:.3f} studs)"))
    # walkers step: leg swing over each run of walking frames
    runs = defaultdict(list)
    for o in rows:
        for r in o["rigs"]:
            if r.get("walk") and "leg" in r: runs[r["n"]].append((o["i"], r["leg"]))
    for n, v in runs.items():
        for k in range(0, len(v) - 9, 10):
            w = v[k:k + 10]
            if w[-1][0] - w[0][0] == 9 and max(x[1] for x in w) - min(x[1] for x in w) < LEG_RANGE:
                bad.append((w[0][0], f"{n} glides: legs swing under {LEG_RANGE} deg while walking"))
    # speakers: the face must change during each line (only judged where the head is big enough to read, 40 px)
    talk = defaultdict(list)
    for o in rows:
        for r in o["rigs"]:
            if r.get("talk"): talk[r["n"]].append((o["i"], r.get("face", ""), r.get("hpx", 0)))
    for n, v in talk.items():
        spans, cur = [], [v[0]]
        for x in v[1:]:
            if x[0] == cur[-1][0] + 1: cur.append(x)
            else: spans.append(cur); cur = [x]
        spans.append(cur)
        for s in spans:
            if len(s) >= 6 and max(x[2] for x in s) >= 40 and len({x[1] for x in s}) < 2:
                bad.append((s[0][0], f"{n} speaks for {len(s)} frames but the mouth never moves"))
    # spins
    sp = defaultdict(list)
    for o in rows:
        for x in o["spin"]: sp[x["n"]].append((o["i"], x["a"]))
    for n, v in sp.items():
        for (i0, a0), (i1, a1) in zip(v, v[1:]):
            if i1 != i0 + 1: continue
            import math
            d = max(abs(((b - a + math.pi) % (2 * math.pi)) - math.pi) for a, b in zip(a0, a1))
            if not SPIN_MIN <= d <= SPIN_MAX: bad.append((i1, f"{n} spins {d:.2f} rad/frame (reads as still)"))
    return bad


def image_checks(d, rows):
    """from the real frames: the first second moves, and every shot has something moving"""
    import numpy as np
    from PIL import Image
    def g(i):
        p = os.path.join(d, f"{i:04d}.jpg")
        return np.asarray(Image.open(p).convert("L").resize((135, 240)), np.float32) if os.path.exists(p) else None
    bad = []
    shots = defaultdict(list)
    for o in rows: shots[o.get("shot", "?")].append(o["i"])
    first = min(o["i"] for o in rows)
    if first == 0:
        a, b = g(0), g(min(29, max(o["i"] for o in rows)))
        if a is not None and b is not None and abs(a - b).mean() < STILL: bad.append((0, "the first second has nothing happening"))
    for name, fr in shots.items():
        if len(fr) < 8: continue
        a, b = g(fr[0]), g(fr[-1])
        if a is not None and b is not None and abs(a - b).mean() < STILL: bad.append((fr[0], f"shot {name}: nothing moves"))
    return bad


def sheet(d, rows, bad, out):
    """half-size contact sheet: first, middle and last frame of every shot, plus every failing frame, labelled"""
    from PIL import Image, ImageDraw
    shots = defaultdict(list)
    for o in rows: shots[o.get("shot", "?")].append(o["i"])
    faults = defaultdict(list)
    for i, t in bad: faults[i].append(t)
    pick = []
    for name, fr in shots.items():
        for i in sorted({fr[0], fr[len(fr) // 2], fr[-1]} | {i for i in fr if i in faults}):
            pick.append((i, name))
    pick = pick[:60]
    W, H = 216, 384
    cols = 10; sh = Image.new("RGB", (cols * W, ((len(pick) + cols - 1) // cols) * (H + 30)), (20, 20, 20))
    dr = ImageDraw.Draw(sh)
    for k, (i, name) in enumerate(pick):
        p = os.path.join(d, f"{i:04d}.jpg")
        x, y = (k % cols) * W, (k // cols) * (H + 30)
        if os.path.exists(p): sh.paste(Image.open(p).resize((W, H)), (x, y))
        red = i in faults
        if red: dr.rectangle([x, y, x + W - 1, y + H - 1], outline=(255, 40, 40), width=4)
        dr.text((x + 4, y + H + 2), f"{i} {name}"[:34], fill=(255, 90, 90) if red else (230, 230, 230))
        if red: dr.text((x + 4, y + H + 15), faults[i][0][:34], fill=(255, 90, 90))
    sh.save(out, quality=85)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("frames"); ap.add_argument("--sheet"); a = ap.parse_args()
    head, rows = load(a.frames)
    bad = judge(rows) + image_checks(a.frames, rows)
    bad.sort()
    out = a.sheet or os.path.join(a.frames, "qa_sheet.jpg")
    sheet(a.frames, rows, bad, out)
    lines = [f"QA {a.frames}: {len(rows)} frames, version {head.get('hashes')}"]
    lines += [f"FAIL {i:04d} {t}" for i, t in bad] or ["no auto-check failures"]
    open(os.path.join(a.frames, "qa_report.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines[:40])); print(f"{len(bad)} failures; sheet {out}")
    sys.exit(1 if bad else 0)


def _test():
    assert module_hash("ab") == (97 * 31 + 98) % 1000003
    assert stale_requires('local R = require(SS.SetRigs)\nlocal Q = require(SS.QA)', ["SetRigs", "QA"]) == ["SetRigs"]
    assert stale_requires('local R = require(SS.SetRigs:Clone())', ["SetRigs"]) == []
    rig = lambda **k: dict(n="A", p=[0, 0, 0], face="1", hpx=80, **k)
    rows = [dict(i=0, shot="s", rigs=[rig(feet=0.8)], spin=[]),
            dict(i=1, shot="s", rigs=[rig(feet=0.0, walk=1)], spin=[]),
            dict(i=2, shot="s", rigs=[rig(feet=0.0, walk=1)], spin=[])]
    t = [x[1] for x in judge(rows)]
    assert any("above the ground" in x for x in t) and any("walking in place" in x for x in t), t
    rows = [dict(i=k, shot="s", rigs=[rig(talk=1)], spin=[]) for k in range(8)]
    assert any("mouth never moves" in x[1] for x in judge(rows))
    print("qa_check self-test ok")


if __name__ == "__main__":
    if "--test" in sys.argv: _test()
    else: main()
