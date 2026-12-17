"""Toolkit for the 12 stop maps of BEAST TRAIN. Engine XYZ in cm: x forward, y right, z up. Talks to the open UEFN editor.

from stoplib import Stop
s = Stop("farm", col, row)        # its own 4608 cm tile; s.cx, s.cy = centre. All coordinates below are LOCAL (0,0 = centre).
s.find("old barn wall")           # search Fortnite's built-in pieces -> [(asset_path, caption)]. Never pass path filters.
s.size(path)                      # (width_x, depth_y, height) in cm at yaw 0
s.put(kind, path, x, y, z, yaw=0, scale=1)         raw placement at the piece's own pivot
s.fit(kind, path, x, y, bottom=0, h=None, yaw=0, cover=False)   centred on x,y, standing on `bottom`, scaled to height h
s.floor(path, x0, y0, x1, y1, top=0)               tiles a ground piece over an area
s.light(x, y, z, "(R=1.0,G=0.7,B=0.4,A=1.0)", intensity=2.0, size=60, rhythm="Constant")     # Flicker, ShortCircuit, Windy...
s.seed(x, y) / s.bottle(x, y)     # pick-up spots on the ground
s.finish()                        # removes the previous build of this map, checks everything, writes stops/<name>.json, prints problems
s.shots("out.png", [(x,y,z,pitch,yaw), ...])       # 2x2 contact sheet from inside the map (look at it with the Read tool)
"""
import json, math, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ue import t, xf, LEVEL, ACTOR, RENDER
HERE = os.path.dirname(os.path.abspath(__file__)); SE = "SemanticSearchToolset.SemanticSearchToolset"; CD = "CreativeDeviceTools.CreativeDeviceSubsystem"
COLS, ROWS, HALF = (-4096, 1024, 6144), (-10240, -5120, 5120, 10240), 2304
ref = lambda p: p if isinstance(p, dict) else {"refPath": p}
def label_list(prefix): return t(LEVEL, "FindActors", {"filter": {"name": prefix}})[0]
class Stop:
    def __init__(s, name, col, row):
        s.name, s.cx, s.cy = name, COLS[col], ROWS[row]; s.pre = f"MAP{col}{row}_"; s.run = str(int(time.time()))[-5:]
        s.n = 0; s.sz = {}; s.seeds = []; s.bottles = []; s.cover = []; s.skipped = []; s.kinds = {}; s.paths = set(); s.probes = []; s.spare = {}
    def find(s, q, k=12, want="PPID"):
        r = t(SE, "Search", {"query": q, "classFilter": [], "pathRegexes": [], "k": max(k * 2, 20)})[0]
        return [(x["path"]["refPath"], (x["caption"] or "")[:110]) for x in r if want in x["path"]["refPath"]][:k]
    def _add(s, kind, path, x, y, z, yaw, scale):
        s.n += 1
        for k in range(6):
            try: a, _ = t(LEVEL, "AddToSceneFromAsset", {"assetPath": path, "name": f"{s.pre}{s.run}_{kind}_{s.n}", "xform": xf(s.cx + x, s.cy + y, z, yaw, scale)}); break
            except RuntimeError as e:
                if k == 5 or "Could not load" not in str(e): s.skipped.append((kind, path.split(".")[-1], str(e)[:80])); return None
                time.sleep(1)
        t(LEVEL, "SetActorFolder", {"actor": a, "folderPath": f"Stops/{s.name}/{kind}"}); s.kinds[kind] = s.kinds.get(kind, 0) + 1; s.paths.add(path); return a
    def put(s, kind, path, x, y, z=0, yaw=0, scale=1, cover=False):
        a = s._add(kind, path, x, y, z, yaw, scale)
        if a and cover: s._cover(a)
        return a
    def _cover(s, a):
        b = t(ACTOR, "GetActorBounds", {"actor": a})[0]; mn, mx = b["min"], b["max"]
        s.cover.append([round((mn["x"] + mx["x"]) / 2 - s.cx), round((mn["y"] + mx["y"]) / 2 - s.cy), round((mx["x"] - mn["x"]) / 2), round((mx["y"] - mn["y"]) / 2), round(mx["z"])])
    def _probe(s, path, yaw):
        k = (path, yaw)
        if k not in s.sz:
            a = s._add("probe", path, 0, 0, 6000, yaw, 1)
            if not a: s.sz[k] = None; return None
            s.probes.append(a); s.spare[k] = a; b = t(ACTOR, "GetActorBounds", {"actor": a})[0]; mn, mx = b["min"], b["max"]
            s.sz[k] = ((mn["x"] + mx["x"]) / 2 - s.cx, (mn["y"] + mx["y"]) / 2 - s.cy, mn["z"] - 6000, mx["x"] - mn["x"], mx["y"] - mn["y"], mx["z"] - mn["z"])
        return s.sz[k]
    def size(s, path, yaw=0):
        b = s._probe(path, yaw); return b and tuple(round(v) for v in b[3:])
    def fit(s, kind, path, x, y, bottom=0, h=None, yaw=0, cover=False):
        b = s._probe(path, yaw)
        if not b: return None
        k = (h / b[5]) if h and b[5] > 1 else 1; X, Y, Z = x - b[0] * k, y - b[1] * k, bottom - b[2] * k
        a = s.spare.pop((path, yaw), None)                              # reuse the measured piece: some pieces can only be placed once
        if not a: return s.put(kind, path, X, Y, Z, yaw, k, cover)
        s.probes.remove(a); t(ACTOR, "SetActorTransform", {"actor": a, "translation": {"x": s.cx + X, "y": s.cy + Y, "z": Z}, "rotation": {"pitch": 0, "yaw": yaw, "roll": 0}, "scale": {"x": k, "y": k, "z": k}, "bWorldSpace": True})
        t(LEVEL, "SetActorFolder", {"actor": a, "folderPath": f"Stops/{s.name}/{kind}"}); s.kinds[kind] = s.kinds.get(kind, 0) + 1
        if cover: s._cover(a)
        return a
    def floor(s, path, x0, y0, x1, y1, top=0, kind="Ground"):
        b = s._probe(path, 0)
        if not b: return
        w, d = b[3], b[4]; nx, ny = max(1, round((x1 - x0) / w)), max(1, round((y1 - y0) / d)); kx, ky = (x1 - x0) / nx / w, (y1 - y0) / ny / d
        for i in range(nx):
            for j in range(ny): s._add(kind, path, x0 + (i + .5) * w * kx - b[0] * kx, y0 + (j + .5) * d * ky - b[1] * ky, top - (b[2] + b[5]), 0, (kx, ky, 1))
    def light(s, x, y, z, color="(R=1.0,G=0.7,B=0.4,A=1.0)", intensity=2.0, size=60, rhythm="Constant"):
        a = s._add("Light", json.load(open(os.path.join(HERE, "light.json")))["path"], x, y, z, 0, 1)
        if a:
            for o, v in (("LightColor", color), ("LightIntensityPercentage", str(float(max(1, intensity)))), ("LightSizePercentage", str(float(size))), ("RhythmPreset", rhythm), ("LightReflectionIntensity", "20")):
                t(CD, "SetClassicDeviceOption", {"devicePath": a, "optionName": o, "value": v})
        return a
    def seed(s, x, y): s.seeds.append([x, y])
    def bottle(s, x, y): s.bottles.append([x, y])
    def ground(s, x, y, top=240):
        """height of whatever is under this point (local), or None"""
        d = t(LEVEL, "TraceWorld", {"start": {"x": s.cx + x, "y": s.cy + y, "z": top}, "end": {"x": s.cx + x, "y": s.cy + y, "z": -50}})[0]
        return None if not isinstance(d, (int, float)) or d < 0 else top - d
    def blocked(s, x0, y0, x1, y1, z=150):
        """True when something solid stands between the two local points at height z"""
        L = math.hypot(x1 - x0, y1 - y0); d = t(LEVEL, "TraceWorld", {"start": {"x": s.cx + x0, "y": s.cy + y0, "z": z}, "end": {"x": s.cx + x1, "y": s.cy + y1, "z": z}})[0]
        return isinstance(d, (int, float)) and 0 <= d < L - 5
    def finish(s):
        s.n -= len(s.probes)                                            # unused size probes are deleted, they are not part of the map
        for a in s.probes: t(LEVEL, "RemoveFromScene", {"actor": a})
        s.probes = []; old = [a for a in label_list(s.pre) if f"{s.pre}{s.run}_" not in a["label"]]
        for a in old: t(LEVEL, "RemoveFromScene", {"actor": ref(a["actorPath"])})
        P = []
        for what, L, need in (("seed", s.seeds, 14), ("bottle", s.bottles, 8)):
            if len(L) < need: P.append(f"only {len(L)} {what} spots, need {need}")
            for p in L:
                g = s.ground(*p)
                if abs(p[0]) > 2050 or abs(p[1]) > 2050 or p[0] < -1250: P.append(f"{what} {p} is outside the play area")
                elif g is None or g > 60: P.append(f"{what} {p} is not on open ground (ground height {g})")
        if len(s.cover) < 10: P.append(f"only {len(s.cover)} cover pieces, need 10")
        gaps = []
        for i in range(-10, 11):                                        # walls all round (the west side is the train's)
            v = i * 200
            for nm, a in (("east", (1500, v, 2304, v)), ("north(+y)", (v, 1500, v, 2304)), ("south(-y)", (v, -1500, v, -2304))):
                if not s.blocked(*a, z=120): gaps.append(f"{nm}@{v}")
        if gaps: P.append("gaps players can walk out of: " + ", ".join(gaps))
        for v in (-900, -450, 0, 450, 900):
            if s.blocked(-1300, v, -1000, v, 100): P.append(f"the way off the train is blocked at y={v}")
        if len(s.paths) > 45: P.append(f"{len(s.paths)} different pieces: too much memory, stay under 45")
        if s.n > 260: P.append(f"{s.n} pieces placed, stay under 260")
        json.dump({"name": s.name, "cx": s.cx, "cy": s.cy, "seeds": s.seeds, "bottles": s.bottles, "cover": s.cover, "pieces": s.n, "problems": P}, open(os.path.join(HERE, "stops", s.name + ".json"), "w"), indent=1)
        print(f"{s.name}: {s.n} pieces {s.kinds}; removed old {len(old)}; cover {len(s.cover)}; skipped {s.skipped[:8]}"); print("PROBLEMS:" if P else "ALL CHECKS PASS"); [print(" -", p) for p in P]; return P
    def shots(s, out, cams, res=800, fov=85):
        from PIL import Image
        tr = [{"translation": {"x": s.cx + c[0], "y": s.cy + c[1], "z": c[2]}, "rotation": {"pitch": c[3], "yaw": c[4], "roll": 0}, "scale3D": {"x": 1, "y": 1, "z": 1}} for c in cams]
        _, im = t(RENDER, "RenderLevelPOVs", {"transforms": tr, "render": {"resolution": res, "fOV": fov, "bDisableShadows": False}})
        w = min(2, len(im)); sh = Image.new("RGB", (res * w, res * -(-len(im) // w))); [sh.paste(i.resize((res, res)), (res * (k % w), res * (k // w))) for k, i in enumerate(im)]; sh.save(out); print("saved", out, sh.size)
