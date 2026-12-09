"""Camera study of a reference video: cuts, then per shot the camera move from frame-to-frame similarity transforms.
usage: python -I cam_study.py <video> <out.json>"""
import sys, json, cv2, numpy as np

cap = cv2.VideoCapture(sys.argv[1]); fps = cap.get(cv2.CAP_PROP_FPS)
prev = prevh = None; rows = []; i = 0
orb = cv2.ORB_create(800)
while True:
    ok, fr = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(fr, (360, 640)), cv2.COLOR_BGR2GRAY)
    h = cv2.calcHist([g], [0], None, [32], [0, 256]); h = cv2.normalize(h, h).flatten()
    r = {"f": i, "cut": False, "s": 1.0, "tx": 0.0, "ty": 0.0, "rot": 0.0, "ok": 0}
    if prev is not None:
        hd = cv2.compareHist(prevh, h, cv2.HISTCMP_BHATTACHARYYA)
        p0 = cv2.goodFeaturesToTrack(prev, 300, 0.01, 8)
        if p0 is not None and len(p0) > 20:
            p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None)
            a, b = p0[st == 1], p1[st == 1]
            if len(a) > 15:
                M, inl = cv2.estimateAffinePartial2D(a, b, ransacReprojThreshold=2.0)
                if M is not None:
                    s = float(np.hypot(M[0, 0], M[1, 0])); rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
                    r.update(s=s, tx=float(M[0, 2]), ty=float(M[1, 2]), rot=rot, ok=float(inl.mean()))
        r["cut"] = bool(hd > 0.35 or (hd > 0.2 and r["ok"] < 0.3))
    rows.append(r); prev, prevh = g, h; i += 1

# shots
cuts = [0] + [r["f"] for r in rows if r["cut"]] + [len(rows)]
shots = []
for a, b in zip(cuts, cuts[1:]):
    if b - a < 3: continue
    seg = [r for r in rows[a + 1:b] if r["ok"] > 0.4]
    if not seg: shots.append({"start": a / fps, "dur": (b - a) / fps, "move": "?"}); continue
    zoom = float(np.prod([r["s"] for r in seg]))            # >1 push in
    # translation relative to frame centre zoom: pan = sum tx (px of 360 wide), tilt = sum ty
    pan = sum(r["tx"] for r in seg) / 360; tilt = sum(r["ty"] for r in seg) / 640
    roll = sum(r["rot"] for r in seg)
    jit = float(np.std([r["tx"] for r in seg]) + np.std([r["ty"] for r in seg]))
    speed = float(np.mean([abs(r["tx"]) + abs(r["ty"]) + abs(r["s"] - 1) * 400 for r in seg]))
    mv = []
    if zoom > 1.04: mv.append(f"push {100*(zoom-1):.0f}%")
    if zoom < 0.96: mv.append(f"pull {100*(1-zoom):.0f}%")
    if abs(pan) > 0.08: mv.append(f"pan {'L' if pan > 0 else 'R'} {abs(pan):.2f}w")
    if abs(tilt) > 0.06: mv.append(f"tilt {'up' if tilt > 0 else 'down'} {abs(tilt):.2f}h")
    if abs(roll) > 2: mv.append(f"roll {roll:+.0f}deg")
    if jit > 1.2: mv.append(f"shake {jit:.1f}")
    shots.append({"start": round(a / fps, 2), "dur": round((b - a) / fps, 2), "move": ", ".join(mv) or "static",
                  "zoom": round(zoom, 3), "pan": round(pan, 3), "tilt": round(tilt, 3), "roll": round(roll, 1),
                  "jitter": round(jit, 2), "speed": round(speed, 2)})
json.dump({"fps": fps, "frames": len(rows), "shots": shots}, open(sys.argv[2], "w"), indent=1)
d = [s["dur"] for s in shots]; mov = [s for s in shots if s["move"] not in ("static", "?")]
print(f"{len(rows)/fps:.1f}s, {len(shots)} shots, mean {np.mean(d):.2f}s, median {np.median(d):.2f}s; moving {len(mov)}/{len(shots)}")
from collections import Counter
c = Counter(k.split()[0] for s in shots for k in s["move"].split(", "))
print(dict(c))
print("mean |frame speed|", round(float(np.mean([s.get("speed", 0) for s in shots])), 2))
