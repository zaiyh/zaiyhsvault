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
COLS, ROWS, HALF = (-2000, 14000, 30000, 46000), (-28000, -10000, 10000, 28000), 2304   # zaiyh 2026-12-17: maps 3x, spread out (ride tunnel keeps the y=0 row)
XMIN, XMAX, YMAX = -1250, 7650, 7400      # play area, local cm (the train lane is x < -850); sized to the 20 x 30 tile barrier
WX, WY = 7850, 7600                       # walls: east at WX, north/south at +-WY; west edge is the train side at -HALF
GROUNDED = ("Floor", "Station", "Ground", "Path", "Border", "Roof", "House", "Light", "Barrier", "probe", "Sidewalk", "Alley", "Street")
ref = lambda p: p if isinstance(p, dict) else {"refPath": p}
def label_list(prefix): return t(LEVEL, "FindActors", {"filter": {"name": prefix}})[0]
class Stop:
    def __init__(s, name, col, row):
        s.name, s.cx, s.cy = name, COLS[col], ROWS[row]; s.pre = f"MAP{col}{row}_"; s.run = str(int(time.time()))[-5:]
        s.n = 0; s.sz = {}; s.seeds = []; s.bottles = []; s.cover = []; s.skipped = []; s.kinds = {}; s.paths = set(); s.probes = []; s.spare = {}; s.houses = []; s.nav = ([], [])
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
            t("VerseTagsEditor.VerseTagsEditorSubsystem", "AddActorTags", {"actor": a, "tags": ["/InvalidDomain/MyProjectBeastTrainTest/stop_light_tag"]})  # blackouts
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
        s.probes = []; s.ground_all(); old = [a for a in label_list(s.pre) if f"{s.pre}{s.run}_" not in a["label"]]
        for a in old: t(LEVEL, "RemoveFromScene", {"actor": ref(a["actorPath"])})
        P = []
        for what, L, need in (("seed", s.seeds, 20), ("bottle", s.bottles, 12)):
            if len(L) < need: P.append(f"only {len(L)} {what} spots, need {need}")
            for p in L:
                g = s.ground(*p)
                if p[0] > XMAX or abs(p[1]) > YMAX or p[0] < XMIN: P.append(f"{what} {p} is outside the play area")
                elif g is None or g > 60: P.append(f"{what} {p} is not on open ground (ground height {g})")
        if len(s.cover) < 40: P.append(f"only {len(s.cover)} cover pieces, need 40")
        gaps = []
        for i in range(-15, 16):                                        # walls all round (the west side is the train's); the barrier backs them up
            ey, ex = i * WY / 15.5, XMIN + (i + 15) * (WX - XMIN) / 30.5
            for nm, a in (("east", (WX - 500, ey, WX + 300, ey)), ("north(+y)", (ex, WY - 500, ex, WY + 300)), ("south(-y)", (ex, -WY + 500, ex, -WY - 300))):
                if not s.blocked(*a, z=120): gaps.append(f"{nm}@{round(a[1] if nm == 'east' else a[0])}")
        if gaps: P.append("gaps players can walk out of: " + ", ".join(gaps))
        for v in (-900, -450, 0, 450, 900):
            if s.blocked(-1300, v, -1000, v, 100): P.append(f"the way off the train is blocked at y={v}")
        sl = s.sightlines(); print("sightlines: median", sl[0], "m, longer than 25 m", sl[1], "%", flush=True)
        if sl[0] > 14: P.append(f"median sightline {sl[0]} m: too open, want under 14 m")
        if len(s.paths) > 80: P.append(f"{len(s.paths)} different pieces: too much memory, stay under 80")
        kept = s.n - s.kinds.get("probe", 0)                                     # probes are removed above
        if kept > 1600: P.append(f"{kept} pieces placed, stay under 1600")
        if s.floating: P.append(f"{len(s.floating)} pieces float: {s.floating[:6]}")
        json.dump({"name": s.name, "cx": s.cx, "cy": s.cy, "seeds": s.seeds, "bottles": s.bottles, "cover": s.cover, "houses": s.houses, "nav": s.nav, "pieces": s.n, "problems": P}, open(os.path.join(HERE, "stops", s.name + ".json"), "w"), indent=1)
        print(f"{s.name}: {s.n} pieces {s.kinds}; removed old {len(old)}; cover {len(s.cover)}; skipped {s.skipped[:8]}"); print("PROBLEMS:" if P else "ALL CHECKS PASS"); [print(" -", p) for p in P]; return P
    def sightlines(s):
        """From a grid over the play area at eye height, how far you see in 8 directions (capped at 40 m): median m, % over 25 m."""
        D = []
        for x in range(XMIN + 400, XMAX, 1200):
            for y in range(-YMAX + 400, YMAX, 1200):
                for k in range(8):
                    a = k * math.pi / 4; ex, ey = x + 4000 * math.cos(a), y + 4000 * math.sin(a)
                    d = t(LEVEL, "TraceWorld", {"start": {"x": s.cx + x, "y": s.cy + y, "z": 170}, "end": {"x": s.cx + ex, "y": s.cy + ey, "z": 170}})[0]
                    D.append(d if isinstance(d, (int, float)) and d >= 0 else 4000)
        D.sort(); return round(D[len(D) // 2] / 100, 1), round(100 * sum(d > 2500 for d in D) / len(D))
    def barrier(s):
        """One invisible hollow-box Barrier device round the whole map (512 cm units, centred), so nobody climbs out to another stop."""
        a = s._add("Barrier", "/CRD_VolumetricRegion/SetupAssets/PID_Device_Barrier.PID_Device_Barrier", -HALF + 20 * 256, 0, 0, 0, 1)   # sizes come in whole steps: 20 x 30 tiles
        for o, v in (("ZoneShape", "HOLLOW BOX"), ("BarrierDepth", "20.0"), ("BarrierWidth", "30.0"),
                     ("BarrierHeight", "40.0"), ("EnabledOnPhase", "ALWAYS"), ("BarrierMaterial", "INVISIBLE"), ("Collide with Camera", "False")):
            t(CD, "SetClassicDeviceOption", {"devicePath": a, "optionName": o, "value": v})
    def ground_all(s):
        """Drops every prop onto whatever is under it (props must never float). Lists what has nothing under it."""
        s.floating = []; moved = 0
        for a in label_list(f"{s.pre}{s.run}_"):
            kind = a["label"].split("_")[2] if a["label"].count("_") >= 3 else ""
            if kind in GROUNDED: continue
            r = ref(a["actorPath"]); b = t(ACTOR, "GetActorBounds", {"actor": r})[0]; mn, mx = b["min"], b["max"]
            if mn["z"] < 12: continue
            x, y = (mn["x"] + mx["x"]) / 2, (mn["y"] + mx["y"]) / 2; best = None
            for dx, dy in ((0, 0), (.3, .3), (-.3, -.3), (.3, -.3), (-.3, .3)):
                px, py = x + dx * (mx["x"] - mn["x"]), y + dy * (mx["y"] - mn["y"])
                d = t(LEVEL, "TraceWorld", {"start": {"x": px, "y": py, "z": mn["z"] - 1}, "end": {"x": px, "y": py, "z": mn["z"] - 2000}})[0]
                if isinstance(d, (int, float)) and d >= 0: best = d if best is None else min(best, d)
            if best is None: s.floating.append(a["label"].split("_", 2)[-1]); continue
            if best > 4:
                tr = t(ACTOR, "GetActorTransform", {"actor": r})[0]["translation"]
                t(ACTOR, "SetActorTransform", {"actor": r, "translation": {"x": tr["x"], "y": tr["y"], "z": tr["z"] - best - 1}, "bWorldSpace": True}); moved += 1
        print("grounded", moved, "floating", len(s.floating), flush=True)
    def shots(s, out, cams, res=800, fov=85):
        from PIL import Image
        tr = [{"translation": {"x": s.cx + c[0], "y": s.cy + c[1], "z": c[2]}, "rotation": {"pitch": c[3], "yaw": c[4], "roll": 0}, "scale3D": {"x": 1, "y": 1, "z": 1}} for c in cams]
        _, im = t(RENDER, "RenderLevelPOVs", {"transforms": tr, "render": {"resolution": res, "fOV": fov, "bDisableShadows": False}})
        w = min(2, len(im)); sh = Image.new("RGB", (res * w, res * -(-len(im) // w))); [sh.paste(i.resize((res, res)), (res * (k % w), res * (k // w))) for k, i in enumerate(im)]; sh.save(out); print("saved", out, sh.size)
