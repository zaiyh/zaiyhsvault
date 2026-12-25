"""Record a Studio video frame by frame (lab/roblox-studio-know-how.md "Rendering").
Pushes a Shots ModuleScript (frame(i) poses the world + camera, camera rolled 90 deg), captures each frame through
StudioMCP.exe and writes 1080x1920 jpgs. Studio must stay visible (not minimized) the whole time.
usage: python scripts/roblox/studio_rec.py <Shots.lua> <out_dir> [--from N] [--to N] [--step K] [--frames 1,5,9]
       [--sheet out.jpg] (one half-size contact sheet of the frames rendered)   [--push-only]"""
import argparse, io, json, os, re, sys, time
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio

STUDIO = os.environ.get("REC_STUDIO", "7aaeba8c-65e1-446e-9593-6915f6edd188")   # changes when Studio restarts: list_roblox_studios

def push(s, path):
    src = open(path, encoding="utf-8-sig").read()  # PowerShell writes a BOM; Luau chokes on it
    assert "]=====]" not in src
    s.luau('local SS=game.ServerStorage; local old=SS:FindFirstChild("Shots"); if old then old:Destroy() end; '
           'local m=Instance.new("ModuleScript"); m.Name="Shots"; m.Source=[=====[' + src + ']=====]; m.Parent=SS; return "ok"')

def post(raw):
    im = Image.open(io.BytesIO(raw)).convert("RGB").rotate(ROT, expand=True)   # camera was rolled 90 deg
    w, h = im.size
    fh = round(w * 16 / 9)
    top = (h - fh) // 2
    return im.crop((0, top, w, top + fh)).resize((1080, 1920), Image.LANCZOS)

ROT = int(os.environ.get("REC_ROT", "90"))
POLISH = os.environ.get("REC_POLISH", "1") == "1"
SOFT = os.environ.get("REC_SOFT", "0") == "1"   # off since 2026-12-13: his 1080p picture is crisp (the soften matched a 360p copy)
# FROZEN 2026-12-13 (lab/prep-done.md): tune_search.py on the living room vs his 1080p videos, 11/14 tune_check targets
BP, GAMMA = float(os.environ.get("REC_BP", "0.052")), float(os.environ.get("REC_GAMMA", "0.099"))   # final black point + lift
GAIN, COOL = float(os.environ.get("REC_GAIN", "0.815")), float(os.environ.get("REC_COOL", "0.007"))   # pre-look exposure + white balance
VIG = float(os.environ.get("REC_VIG", "0"))   # was 0.2 before 2026-12-13
LIFT = float(os.environ.get("REC_LIFT", "0.0"))   # gamma on the mids for every frame; a frame whose info ends " lift=X" (a set exposed under in Studio) uses X   # texture flatten + light soften to Old Souls level (REC_SOFT=0 to skip)


def shlift(a, s):
    """Shadow/mid lift that leaves highlights almost alone (a gamma lift flattened white hair: QA Well round 6).
    +s*a*(1-a)^2: biggest at a=1/3, ~0 at white; monotonic for s < 3."""
    a = np.clip(a, 0, 1); return a + s * a * (1 - a) ** 2

def polish(im, k=1.0, lift=None):
    """The look pass that Studio's script-locked lighting can't do (zaiyh: graphics grainy and weak next to Old Souls).
    Edge-preserving smoothing takes the grain out of textures, bright areas glow (two blur sizes), a light soften,
    then a warm S-curve grade with a bit more colour and a vignette. k scales the whole pass."""
    import cv2
    a = np.clip(np.asarray(im, np.float32) / 255 * GAIN * np.array([1 - COOL, 1, 1 + COOL], np.float32), 0, 1)
    s = cv2.bilateralFilter(a, 9, 0.1, 6)                          # grain out, edges kept
    a = a + (s - a) * 0.15 * k   # v2: was 0.7; Old Souls measures 1.7x our fine detail, it is crisp, not smoothed
    sm = cv2.resize(a, (a.shape[1] // 4, a.shape[0] // 4), interpolation=cv2.INTER_AREA)
    lum = (sm * np.array([0.3, 0.6, 0.1], np.float32)).sum(2, keepdims=True)  # luminance: a blue sky is not a hot spot
    hi = np.clip((lum - 0.8) / 0.2, 0, 1) ** 2 * sm                 # only hot spots: lamps, neon, sun glints
    g = cv2.GaussianBlur(hi, (0, 0), 5) + cv2.GaussianBlur(hi, (0, 0), 16) * 0.7
    g = cv2.resize(g, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_LINEAR)
    a = 1 - (1 - a) * (1 - np.clip(g * 0.05 * k, 0, 1))            # screen the glow on (faint: Old Souls barely glows)
    a = a + (a - cv2.GaussianBlur(a, (0, 0), 1.2)) * SHARP * k      # light unsharp (v2: was a soften; Old Souls is crisp)
    a = shlift(a, lift if lift is not None else LIFT)   # v3: lift darks and mids of a set exposed under in Studio; whites keep their drawing
    a = a + ((a * a * (3 - 2 * a)) - a) * 0.18 * k                  # gentle S-curve
    # highlight roll-off: values above 0.7 ease toward white instead of clipping (bright faces keep their drawing)
    a = np.where(a > 0.7, 0.7 + 0.3 * (1 - np.exp(-(a - 0.7) / 0.3 * 1.4)) / (1 - np.exp(-1.4)), a)
    # part-neutralise the frame's colour cast (lantern orange, mossy green) so skin and clothes keep their own colours
    m = a.reshape(-1, 3).mean(0); a = a * ((m.mean() / np.maximum(m, 1e-3)) ** (NEUT * k)).astype(np.float32)   # v2: was 0.6; Old Souls keeps its warm lamp colour
    l = a.mean(2, keepdims=True); a = l + (a - l) * (1 + 0.04 * k)  # colour near neutral, not milky (Old Souls)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r2 = ((xx / w - 0.5) / 0.5) ** 2 + ((yy / h - 0.5) / 0.5) ** 2
    a = a * (1 - VIG * k * np.clip(r2 - 0.25, 0, 1))[..., None]    # vignette: off by default (Old Souls has none, measured 2026-12-13)
    if SOFT:   # v3 (Well, 2026-12-13): measured 2.0x Old Souls sharpness, 1.7x detail (texture grain); this lands both in the 15% band
        a = cv2.GaussianBlur(cv2.bilateralFilter(np.clip(a, 0, 1).astype(np.float32), -1, 0.25, 8), (0, 0), 0.55)
    # v3 final grade: Old Souls is brighter AND has deeper blacks than our lifted frames; black point then lift (measured on the Well sheet)
    a = shlift(np.clip((np.clip(a, 0, 1) - BP) / (1 - BP), 0, 1), GAMMA)
    if OS_GRADE: a = grade_os(a)
    if GRAIN > 0:   # fine luminance grain, mostly in the mids (Old Souls' flat areas carry ~2x ours: tune_check "grain")
        l = a.mean(2)
        a = a + (np.random.standard_normal(l.shape).astype(np.float32) * GRAIN * 4 * l * (1 - l))[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


NEUT = float(os.environ.get("REC_NEUT", "0.3"))     # how much of the frame's own colour cast is removed; near 0 keeps a lamplit room warm (0.3 turns its whites blue)
SHARP = float(os.environ.get("REC_SHARP", "0.4"))   # unsharp amount in polish
GRAIN = float(os.environ.get("REC_GRAIN", "0"))     # opt-in grain (Back Row look pass 2026-12-14); 0 = as before
OS_GRADE = os.environ.get("REC_GRADE", "os") == "os"   # REC_GRADE=0 for the pre-2026-12-13 look


def grade_os(a, bp=None, warm=None, sat=None):
    """Old Souls grade, from lab/old-souls-deep-look.md (measured on his whole video): real blacks (he crushes ~7% of
    pixels), warm highlights over neutral shadows, no green, colours that reach full saturation, whites that never clip.
    a: float RGB 0..1 (H, W, 3)."""
    bp = GBP if bp is None else bp; warm = GWARM if warm is None else warm; sat = GSAT if sat is None else sat
    a = np.clip((a - bp) / (1 - bp), 0, 1) ** GMID                          # black point: shadows go to real black; mids a touch down
    y = (a * np.array([0.299, 0.587, 0.114], np.float32)).sum(2, keepdims=True)
    w = np.clip((y - 0.05) / 0.75, 0, 1); w = w * w * (3 - 2 * w)           # mids-to-highlights weight
    sh = 1 - np.clip(y / 0.3, 0, 1)                                          # shadow weight
    a = a + w * np.array([warm, warm * 0.25, -warm * 0.8], np.float32)      # warm mids and highlights
    a = a * (1 + sh * np.array([-0.55, 0, 0.45], np.float32))              # shadows back toward neutral (multiplied: black stays black)
    a[..., 1] -= 0.035                                                       # take the green out
    y = (a * np.array([0.299, 0.587, 0.114], np.float32)).sum(2, keepdims=True)
    c = a - y; s = np.abs(c).max(2, keepdims=True)
    a = y + c * (1 + sat * np.clip(s / 0.25, 0, 1))                         # vibrance: coloured things get more colour
    a = np.clip(a, 0, None)
    a = np.where(a > 0.85, 0.85 + 0.1 * (1 - np.exp(-(a - 0.85) / 0.1)), a)   # whites roll off below 0.95: no clip
    if GSOFT > 0: a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), GSOFT * a.shape[1] / 1080)   # the extra contrast reads as extra sharpness
    return a


GBP, GWARM, GSAT = float(os.environ.get("REC_GBP", "0.006")), float(os.environ.get("REC_GWARM", "0.032")), float(os.environ.get("REC_GSAT", "0.002"))
GMID = float(os.environ.get("REC_GMID", "1.206"))
GSOFT = float(os.environ.get("REC_GSOFT", "0.81"))

# --- tiled mode: native-resolution 1080x1920 from a landscape viewport --------------------------------------------
# The frame's camera is pitched to a few angles about its own centre (pure rotation, so the tiles stitch exactly) and
# each final pixel's ray is looked up in the tile nearest its pitch. Tile focal = SS x the final focal (SS >= 1: the
# tiles are a little sharper than the output, never stretched).
import numpy as np, cv2, math
OW, OH = 1080, 1920
# SS: supersampling. The stitch is made at SS x the output size and shrunk with area averaging, which smooths edges and
# the stair-steps of magnified clothing textures (the "grain" next to Old Souls). Tiles render at that same focal.
SS = float(os.environ.get("REC_SS", "1.25"))  # 1.25 keeps one tile column in a 1452 px viewport; more needs a wider one
_maps = {}

def tile_plan(vfov, W, H):
    """pitches (deg), tile vertical fov (deg) and remap tables for a frame of vertical fov `vfov` (deg)."""
    key = (round(vfov, 2), W, H)
    if key in _maps: return _maps[key]
    ow, oh = round(OW * SS), round(OH * SS)                       # stitch size, shrunk to OW x OH afterwards
    f = (oh / 2) / math.tan(math.radians(vfov) / 2); ft = f * 1.02
    a = math.atan((H / 2) / ft)                                   # tile half-angle (vertical)
    if (W / 2) / ft < (ow / 2) / f * 1.03:                        # frame wider than one tile: shrink tile focal to fit
        ft = (W / 2) / ((ow / 2) / f * 1.03); a = math.atan((H / 2) / ft)
    half = math.radians(vfov) / 2
    n = max(1, math.ceil(2 * half / (2 * a * 0.95)))             # 5% overlap: each extra tile costs ~0.5 s a frame
    pitches = [0.0] if n == 1 else list(np.linspace(-(half - a * 0.95), half - a * 0.95, n))
    u, v = np.meshgrid(np.arange(ow) + 0.5 - ow / 2, np.arange(oh) + 0.5 - oh / 2)
    x, y, z = u / f, -v / f, -np.ones_like(u)                      # camera space: looks down -Z, +Y up
    phi = np.arctan2(y, np.sqrt(x * x + z * z))
    pick = np.argmin(np.abs(phi[..., None] - np.array(pitches)[None, None, :]), axis=2)
    mx = np.zeros((oh, ow), np.float32); my = np.zeros((oh, ow), np.float32)
    for k, p in enumerate(pitches):                                # ray into tile k: rotate by -p about X
        c, s = math.cos(-p), math.sin(-p)
        yk, zk = y * c - z * s, y * s + z * c
        m = pick == k
        mx[m] = (W / 2 + ft * x[m] / -zk[m]) + k * W              # tiles sit side by side in one strip
        my[m] = H / 2 - ft * yk[m] / -zk[m]
    plan = ([math.degrees(p) for p in pitches], math.degrees(2 * a), mx, my)
    _maps[key] = plan
    return plan

def capture_tiled(s, W, H):
    vfov = float(s.luau("return require(game.ServerStorage.Shots).view.vfov"))
    pitches, tfov, mx, my = tile_plan(vfov, W, H)
    tiles = []
    for p in pitches:
        s.luau(f"return require(game.ServerStorage.Shots).tile({p:.5f}, {tfov:.5f})")
        im = cv2.imdecode(np.frombuffer(s.capture(), np.uint8), cv2.IMREAD_COLOR)
        assert im.shape[:2] == (H, W), f"viewport changed size: {im.shape}"
        tiles.append(im)
    out = cv2.remap(np.hstack(tiles), mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    if out.shape[1] != OW: out = cv2.resize(out, (OW, OH), interpolation=cv2.INTER_AREA)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))

def _selfcheck():
    assert abs(shlift(np.float32(1.0), 1.5) - 1) < 1e-6 and shlift(np.float32(0.9), 1.5) < 0.92 and shlift(np.float32(0.3), 1.5) > 0.5
    # the frame pixel straight down each tile's axis lands on that tile's centre
    vf = 60; p, _, mx, my = tile_plan(vf, 1452, 645); oh, ow = mx.shape; f = (oh / 2) / math.tan(math.radians(vf) / 2)
    for k, pk in enumerate(p):
        row = int(oh / 2 - f * math.tan(math.radians(pk)))
        assert abs(my[row, ow // 2] - 645 / 2) < 2 and abs(mx[row, ow // 2] - k * 1452 - 726) < 2, (k, my[row, ow // 2], mx[row, ow // 2])
_selfcheck()

# Per-set grade (zaiyh 2026-12-14: "each set is different lighting ... each set is going to need different lighting"):
# REC_SETGRADE=<json> maps a set/mood name (the frame info's set=X) to grade values {"GAIN": .., "GSAT": .., ...};
# a frame whose set is listed uses them, any other frame the env/default values.
_GKEYS = ("GAIN", "COOL", "LIFT", "BP", "GAMMA", "GBP", "GMID", "GWARM", "GSAT", "GSOFT", "GRAIN", "SHARP", "NEUT")
_gbase = {k: globals()[k] for k in _GKEYS}
_gsets = json.load(open(os.environ["REC_SETGRADE"], encoding="utf-8")) if os.environ.get("REC_SETGRADE") else {}
def setgrade(info):
    m = re.search(r"set=(\S+)", str(info)); g = _gsets.get(m.group(1), {}) if m else {}
    for k in _GKEYS: globals()[k] = float(g.get(k, _gbase[k]))

_set = [None]
def settle(s, info):
    """After a set/mood change Studio needs a few renders for time of day and clouds (Star Gap 650, 1310 popped one
    frame in): capture and throw away until two captures in a row match, at most 10."""
    m = re.search(r"set=(\S+)", str(info))
    if not m or m.group(1) == _set[0]: return
    _set[0], prev = m.group(1), None
    for _ in range(10):
        a = cv2.imdecode(np.frombuffer(s.capture(), np.uint8), cv2.IMREAD_GRAYSCALE).astype(np.float32).mean()
        if prev is not None and abs(a - prev) < 0.5: return
        prev = a

# Studio draws a ruler and an outline over whatever the mouse pointer rests on (CoreGui.DraggerUI), and the captures hold
# them: thin white lines on floors and walls (Streetlight, 2026-12-25). Hiding it once per frame was not enough: Studio
# draws it anew between the call and the capture (s25 f853). A listener hides it before EVERY rendered frame instead,
# from the first frame to the end of the run, and is taken away again at the end.
def overlay(on):
    hide = ('local function vis(v) local f = game:GetService("CoreGui"):FindFirstChild("DraggerUI"); if f then for _, d in f:GetDescendants() do '
            'pcall(function() if d:IsA("Highlight") then d.Enabled = v else d.Visible = v end end) end end end; '
            'if _G.RecGuard then _G.RecGuard:Disconnect(); _G.RecGuard = nil end; ')
    return hide + ("vis(true); " if on else
                   '_G.RecGuard = game:GetService("RunService").RenderStepped:Connect(function() vis(false) end); vis(false); ')

def warm_faces(s, info):
    """The first frame a face texture is on screen can hold its low-resolution copy (Streetlight f1624): a shot file that
    puts ' newface' in the frame info gets a short wait and two throw-away captures."""
    if " newface" in str(info):
        s.capture(); time.sleep(0.8); s.capture()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("out")
    ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int, default=None)
    ap.add_argument("--step", type=int, default=1); ap.add_argument("--frames", default=None)
    ap.add_argument("--sheet", default=None); ap.add_argument("--push-only", action="store_true"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--tiles", action="store_true", help="native-resolution frames stitched from pitched tiles (about 3x slower)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    s = Studio(studio_id=STUDIO)
    try:
        push(s, a.shots)
        # Automatic quality drops shadows/detail when Studio is busy (found 2026-12-13): pin it to max for every recording
        s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; return 1")
        # the automatic frame-rate manager and distance mesh LOD flipped wall/cloth detail frame to frame (Shield Summon V2 "walls glitching")
        s.luau("local r = settings().Rendering; pcall(function() r.FrameRateManager = Enum.FramerateManagerMode.Off end); pcall(function() r.MeshPartDetailLevel = Enum.MeshPartDetailLevel.Level04 end); return 1")
        if a.push_only: print("pushed"); return
        n = int(s.luau("return require(game.ServerStorage.Shots).count()"))
        frames = [int(x) for x in a.frames.split(",")] if a.frames else list(range(a.a, min(a.b or n, n), a.step))
        s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; return 1")
        s.luau(overlay(False) + "return 1")
        s.luau(f"return require(game.ServerStorage.Shots).frame({frames[0]})"); time.sleep(0.3)
        w = Image.open(io.BytesIO(s.capture())).size   # warm-up; also the viewport size for --tiles
        global VP; VP = w
        done, t0, thumbs = 0, time.time(), []
        for i in frames:
            dst = os.path.join(a.out, f"{i:04d}.jpg")
            if os.path.exists(dst) and not a.force and not a.sheet:
                continue
            for tries in range(5):
                try:
                    info = s.luau(f"return require(game.ServerStorage.Shots).frame({i})")
                    settle(s, info); warm_faces(s, info)
                    img = capture_tiled(s, *VP) if a.tiles else post(s.capture())
                    # a window over Studio (full-screen Roblox Player, NVIDIA panel) records flat frames: stop, don't save them
                    if np.asarray(img.convert("L").resize((108, 192))).std() < 4: raise RuntimeError("blank frame: is a window covering Studio?")
                    break
                except Exception as e:
                    print("retry", i, str(e)[:200], flush=True); time.sleep(2)
            else:
                sys.exit(f"frame {i} failed")
            if POLISH:
                setgrade(info)
                m = re.search(r"lift=([\d.]+)", str(info)); img = polish(img, lift=float(m.group(1)) if m else None)
            img.save(dst, quality=98, subsampling=0); done += 1   # q92 4:2:0 left 8x8 blocks (Star Gap research 2026-12-14)
            if a.sheet: thumbs.append((info, img.resize((270, 480))))
            if done % 30 == 0: print(f"{done} frames, {(time.time() - t0) / done:.2f} s/frame, at {info}", flush=True)
        if a.sheet and thumbs:
            from PIL import ImageDraw
            cols = min(10, len(thumbs)); rows = (len(thumbs) + cols - 1) // cols
            sh = Image.new("RGB", (cols * 270, rows * 500), "white"); d = ImageDraw.Draw(sh)
            for k, (info, t) in enumerate(thumbs):
                x, y = (k % cols) * 270, (k // cols) * 500
                sh.paste(t, (x, y)); d.text((x + 4, y + 482), info[:40], fill="black")
            sh.save(a.sheet, quality=80)
        print(f"done {done} frames in {time.time() - t0:.0f} s")
    finally:
        try: s.luau(overlay(True) + "require(game.ServerStorage.Shots).finish(); return 1")
        except Exception: pass
        s.close()

if __name__ == "__main__":
    main()
