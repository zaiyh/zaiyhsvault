"""Fast 1080x1920 recording through Studio's own Video Record (lab/roblox-studio-know-how.md "Recording above the
monitor's size"). Studio records its render, not the screen, so a portrait device on Actual Resolution gives full-size
frames on a 1080p monitor in one pass (~0.4 s a frame instead of ~3 s for studio_rec.py --tiles).

How frames are found in the real-time recording: frames go in batches. Each batch opens with a white flash (a neon
card in front of the lens). Studio times every pose against the end of that flash with os.clock(), and each pose is held
HOLD seconds. Afterwards each frame is taken from the middle of its hold, counted from the flash's end in the video.
usage: python scripts/roblox/studio_vrec.py <Shots.lua> <out_dir> [--from N] [--to N] [--frames 1,5,9] [--check DIR]
  --check DIR: compare each frame with a studio_rec.py frame of the same number in DIR (proves the sync)"""
import argparse, glob, json, os, subprocess, sys, time
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio
import studio_rec
from studio_rec import STUDIO, push, polish

HOLD, SEG, WARM = 0.1, 30, 1.5   # SEG 30: a 60-pose batch in a crowd scene returned >100 KB and the MCP reply was cut (Back Row 2026-12-15); hold per pose (0.1 proven exact on 174 frames incl. fast motion, 2026-12-12; was 0.2), poses per batch, settle after a cut
FF = os.path.join(os.path.dirname(__file__), "..", "..", "node_modules", "@remotion", "compositor-win32-x64-msvc")
VID = os.path.expandvars(r"%USERPROFILE%\Videos\Roblox")
DEVICE = "Video 1080x1920"

SETUP = """
local svc = game:GetService("StudioDeviceSimulatorService")
local id = "%s"
local ok = pcall(function() svc:GetDeviceInfoAsync(id) end)
local cfg = { Name = id, Width = 1940, Height = 1080, PixelDensity = 96, DeviceForm = Enum.DeviceForm.Phone }
if ok then svc:UpdateDeviceAsync(id, cfg) else svc:CreateDeviceAsync(cfg) end -- 1940: the top bar takes 20 px
svc:SetDeviceAsync(id); task.wait(0.3)
svc:SetOrientationAsync(Enum.ScreenOrientation.Portrait); task.wait(0.3)
svc:SetScalingModeAsync(Enum.DeviceSimulatorScalingMode.ActualResolution); task.wait(0.8)
game:GetService("Selection"):Set({})
-- the Select tool draws a white dot with axis lines (its snap guide) into the picture, even with the mouse elsewhere: hidden while recording
pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = false end) end for _, x in game.CoreGui:GetDescendants() do if x.Name == "SnapTo" or x.Name == "OnTop" or x.Name == "Underneath" then pcall(function() x.Visible = false end) end end end)
local f = workspace:FindFirstChild("SyncFlash") or Instance.new("Part")
f.Name = "SyncFlash"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.CastShadow = false
f.Material = Enum.Material.Neon; f.Color = Color3.new(1, 1, 1); f.Size = Vector3.new(40, 40, 0.2)
f.CFrame = CFrame.new(0, -5000, 0); f.Parent = workspace
return tostring(workspace.CurrentCamera.ViewportSize)""" % DEVICE

RESTORE = """
local svc = game:GetService("StudioDeviceSimulatorService")
pcall(function() svc:SetScalingModeAsync(Enum.DeviceSimulatorScalingMode.FitToWindow) end); task.wait(0.2)
pcall(function() svc:SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft) end); task.wait(0.2)
pcall(function() svc:StopSimulationAsync() end)
local f = workspace:FindFirstChild("SyncFlash"); if f then f:Destroy() end
pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = true end) end end)
return 1"""

# one batch: flash, then each pose held HOLD s; returns each pose's start, seconds after the flash went away
BATCH = """
local S = require(game.ServerStorage.Shots); local cam = workspace.CurrentCamera; local f = workspace.SyncFlash
local Q = require(game.ServerStorage.QA:Clone()); local HS = game:GetService("HttpService"); local qa = {}
local function pose(i)                         -- unrolled: the viewport is portrait already; returns the shot name
  local A, P = workspace:FindFirstChild("Actors") or workspace, workspace:FindFirstChild("ShotProps") or workspace
  Q.reset({ A, P })
  local info = S.frame(i); cam.CFrame = S.view.cf; cam.FieldOfView = S.view.vfov
  local sh = info:match("^%%d+ (%%S+)")
  local w, q = Q.loaded()                       -- c: every image, mesh and decal in view has loaded
  local o = Q.sample(i, A, P); o.shot = sh; o.set = info:match("set=(%%S+)"); o.wait = w; o.queue = q; qa[#qa + 1] = HS:JSONEncode(o)
  return sh
end
local guide = game:GetService("RunService").PreRender:Connect(function() pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = false end) end end) end)   -- the Select tool makes its guide again after every camera jump
-- the card must reach the film pure white: colour effects off while it is up (an amber tint made it 218, under the 235
-- the finder needs), and it hangs right behind the near plane, so no wall close to the lens can stand before it
local function card(up)
  for _, x in game.Lighting:GetChildren() do if x:IsA("ColorCorrectionEffect") then
    if up then x:SetAttribute("CardOff", x.Enabled); x.Enabled = false
    elseif x:GetAttribute("CardOff") ~= nil then x.Enabled = x:GetAttribute("CardOff"); x:SetAttribute("CardOff", nil) end end end
  f.CFrame = up and cam.CFrame * CFrame.new(0, 0, cam.NearPlaneZ - 0.12) or CFrame.new(0, -5000, 0)
end
local shot = pose(%d); task.wait(%f); card(true); task.wait(0.5)
card(false); task.wait(); local c0 = os.clock()
local ts = {}
for _, i in {%s} do
  local sh = pose(i)
  -- after a cut the camera has jumped: Studio's lighting takes ~1 s to settle (frames came out washed bright)
  if sh ~= shot then shot = sh; task.wait(%f) end
  task.wait()                                   -- one render with the new pose
  local s = os.clock(); ts[#ts + 1] = s - c0
  while os.clock() - s < %f do task.wait() end
end
card(true); task.wait(); local c1 = os.clock() - c0; task.wait(0.5)
card(false)
guide:Disconnect()
return HS:JSONEncode({ ts = ts, c1 = c1, qa = qa })"""


def push_all(s, shots):
    """b: version stamp. Pushes QA.lua and every .lua beside Shots.lua as ServerStorage modules, reads each module's
    Source back through QA.hash, and refuses to record if one differs from the file on disk or if Shots.lua requires a
    pushed module without :Clone() (Studio would run its cached old copy)."""
    from qa_check import module_hash, stale_requires
    files = {"QA": os.path.join(os.path.dirname(os.path.abspath(__file__)), "QA.lua")}
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(shots)), "*.lua")):
        files[os.path.splitext(os.path.basename(f))[0]] = f
    files["Shots"] = shots
    bad = stale_requires(open(shots, encoding="utf-8-sig").read(), list(files))
    if bad: sys.exit(f"refusing to record: Shots.lua requires {bad} without :Clone() (Studio would run its cached copy)")
    want = {}
    for name, f in files.items():
        src = open(f, encoding="utf-8-sig").read(); assert "]=====]" not in src
        s.luau('local SS=game.ServerStorage; local old=SS:FindFirstChild("%s"); if old then old:Destroy() end; '
               'local m=Instance.new("ModuleScript"); m.Name="%s"; m.Source=[=====[' % (name, name) + src + ']=====]; m.Parent=SS; return "ok"')
        want[name] = module_hash(src)
    got = json.loads(s.luau('local Q = require(game.ServerStorage.QA:Clone()); local o = {}; for _, n in {%s} do '
                            'o[n] = Q.hash(game.ServerStorage[n].Source) end; return game:GetService("HttpService"):JSONEncode(o)'
                            % ",".join('"%s"' % n for n in files)))
    off = [n for n in files if got.get(n) != want[n]]
    if off: sys.exit(f"refusing to record: Studio's {off} do not match the files on disk")
    print("version stamp", want, flush=True)
    return want


def plugin(s, on):
    s.call("open_plugin", {"plugin_id": "VideoRecord", "item_id": "Toggle", "plugin_type": "Feature",
                           "data_model": "Standalone", "open": on})


def read_video(path):
    """yields (pts seconds, small grey copy, full frame) for every frame in the file."""
    import cv2   # Remotion's ffmpeg build has no rawvideo output
    cap = cv2.VideoCapture(path)
    while True:
        ok, a = cap.read()
        if not ok: break
        yield cap.get(cv2.CAP_PROP_POS_MSEC) / 1000, a[::16, ::16].mean(), a[..., ::-1]
    cap.release()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots"); ap.add_argument("out")
    ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int, default=None)
    ap.add_argument("--frames", default=None); ap.add_argument("--check", default=None)
    ap.add_argument("--hold", type=float, default=None, help="seconds each pose is held (default HOLD)")
    ap.add_argument("--resync", default=None, help="a vrec_sync.json: extract again from its recording, no Studio")
    ap.add_argument("--mids", type=float, default=None, help="framing sheet: one frame per shot, at this fraction of it")
    a = ap.parse_args()
    global HOLD
    if a.hold: HOLD = a.hold
    os.makedirs(a.out, exist_ok=True)
    if a.resync:
        d = json.load(open(a.resync)); video, batches, t0 = d["video"], d["batches"], time.time()
        extract(a, video, batches, t0); return
    rest = None
    while True:   # one recording per MAXF frames: Studio's Video Record stops at 14 min (840 s) on its own
        video, batches, t0, rest = record(a, rest)
        extract(a, video, batches, t0)
        if not rest: break
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "qa_check.py"), a.out])


LIFTS = []
MAXF = 2500   # ~12.5 min of recording at 0.24 s a frame plus cuts and flashes


def record(a, frames=None):
    s = Studio(studio_id=STUDIO)
    batches, before = [], set(glob.glob(os.path.join(VID, "*.mp4")))
    try:
        stamp = push_all(s, a.shots)
        with open(os.path.join(a.out, "qa.jsonl"), "a", encoding="utf-8") as fq: fq.write(json.dumps({"hashes": stamp}) + "\n")
        n = int(s.luau("return require(game.ServerStorage.Shots).count()"))
        if frames is None and a.mids is not None:   # e: framing sheet, one still per shot
            frames = sorted({int(x) for x in s.luau("return require(game.ServerStorage.Shots).mids(%f)" % a.mids).split(",")})
        if frames is None: frames = [int(x) for x in a.frames.split(",")] if a.frames else list(range(a.a, min(a.b or n, n)))
        global LIFTS   # per-set midtone lift (a set exposed under in Studio), the same as studio_rec reads from frame()
        try: LIFTS = [(int(x), int(y), float(z)) for x, y, z in (r.split(":") for r in s.luau("return require(game.ServerStorage.Shots).lifts()").split(";") if r)]
        except Exception: LIFTS = []   # drivers without M.lifts()
        frames, rest = frames[:MAXF], frames[MAXF:]
        s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; return 1")
        vp = s.luau(SETUP); assert vp.replace(" ", "") == "1080,1920", f"viewport {vp}"
        s.call("open_plugin", {"plugin_id": "ViewSelector", "item_id": "Toggle", "plugin_type": "Feature",
                               "data_model": "Standalone", "open": False})   # the view cube is recorded otherwise
        t0 = time.time(); plugin(s, True); rec = True; time.sleep(1.5)
        for k in range(0, len(frames), SEG):
            seg = frames[k:k + SEG]
            r = json.loads(s.luau(BATCH % (seg[0], WARM, ",".join(map(str, seg)), WARM, HOLD)))
            batches.append((list(zip(seg, r["ts"])), r["c1"]))
            # QA samples (the first is the warm-up pose before the flash, also seg[0])
            with open(os.path.join(a.out, "qa.jsonl"), "a", encoding="utf-8") as fq: fq.write("\n".join(r["qa"][1:]) + "\n")
            print(f"{k + len(seg)}/{len(frames)} posed, {(time.time() - t0) / (k + len(seg)):.2f} s/frame", flush=True)
        time.sleep(2.5); plugin(s, False); rec = False   # 0.5 s cut off the closing flash: the recording lags
    finally:
        # the action is a toggle whatever "open" says: a second press starts a new recording (it did, and that
        # 0.3 MB file was read instead of the real one)
        if "rec" in locals() and rec:
            try: plugin(s, False)
            except Exception: pass
        try: s.luau("require(game.ServerStorage.Shots).finish(); return 1"); s.luau(RESTORE)
        except Exception: pass
        s.call("open_plugin", {"plugin_id": "ViewSelector", "item_id": "Toggle", "plugin_type": "Feature",
                               "data_model": "Standalone", "open": True})
        s.close()
    for _ in range(60):                                       # Studio finishes writing the file after the toggle
        new = sorted(set(glob.glob(os.path.join(VID, "*.mp4"))) - before, key=os.path.getmtime)
        if new and time.time() - os.path.getmtime(new[-1]) > 3: break
        time.sleep(1)
    else:
        sys.exit("no recording appeared in " + VID)
    video = max(new, key=os.path.getsize); print("recording", video, flush=True)
    # the pose timings, so a failed extraction can be redone from the same recording (python -c, by hand)
    json.dump({"video": video, "batches": batches}, open(os.path.join(a.out, "vrec_sync.json"), "w"))
    return video, batches, t0, rest


def pair(runs, batches):
    """(open flash end, close flash start) per batch. A white run is a flash only if ~0.5 s long (a white sky shot made a
    2.4 s one); the close is the run starting nearest open + c1. A missing close (the end of the recording) falls back
    to open + c1, off by the ~1% clock drift (0.1 s on a 10 s batch)."""
    # A flash next to a white sky pose merges into one long run: then only its far edge is a flash edge, and the other
    # end comes from Studio's clock (c1) instead.
    flashes = [r for r in runs if r[1] - r[0] > 0.35]
    short = lambda r: r[1] - r[0] < 0.8
    out, j = [], 0
    for _, c1 in batches:
        o = flashes[j]
        if short(o): e = o[1]
        else:   # open merged: the close flash, found from the run's start (if the white came after) or its end
            e = None
        cand = []
        for k in range(j + 1, len(flashes)):
            r = flashes[k]
            if e is not None:
                if abs(r[0] - (e + c1)) < 0.6: cand.append((abs(r[0] - (e + c1)), k, r[0]))
            elif short(r) and abs(r[0] - (o[0] + c1)) < 3: cand.append((0, k, r[0]))
            if r[0] > (e or o[1]) + c1 + 3: break
        if cand:
            _, k, s1 = min(cand); j = k + 1
            if e is None: e = s1 - c1
        else:
            if e is None: e = o[1]
            s1 = e + c1; j = next((k for k, r in enumerate(flashes) if r[0] > s1 + 0.3), len(flashes))
        if not cand or not short(o): print(f"batch at {e:.1f}s: one edge from Studio's clock", flush=True)
        out.append((e, s1))
        if j >= len(flashes): j = len(flashes) - 1
    return out


assert pair([(0, .5), (5, 5.5), (5.6, 8), (10.5, 11), (12, 12.5), (22.6, 23)], [(0, 10), (0, 10)]) == [(.5, 10.5), (12.5, 22.6)]


def extract(a, video, batches, t0):
    # pass 1: white runs (start, end); each batch is bracketed by two: its times are stretched to fit between them,
    # since the recording's clock and Studio's os.clock() drift ~1% apart
    runs, start, last = [], None, 0
    for t, m, _ in read_video(video):
        if m > 235 and start is None: start = t
        elif m <= 235 and start is not None: runs.append((start, t)); start = None
        last = t
    if start is not None: runs.append((start, last))
    want = []
    for (b, c1), (e, s1) in zip(batches, pair(runs, batches)):
        want += [(e + (ts + HOLD / 2) * (s1 - e) / c1, i) for i, ts in b]
    want.sort()
    # pass 2: the video frame nearest each pose's mid-hold
    from concurrent.futures import ThreadPoolExecutor
    errs, got, busy = [], 0, []
    pool = ThreadPoolExecutor(6)   # polish is OpenCV, which lets threads run in parallel: one thread took 0.36 s a frame

    # per-set grade (REC_SETGRADE, as studio_rec): set names come from qa.jsonl; the pool drains at each set change,
    # since setgrade() swaps module globals that polish() reads
    sets, cur = {}, [None]
    for l in open(os.path.join(a.out, "qa.jsonl"), encoding="utf-8"):
        o = json.loads(l)
        if "i" in o and o.get("set"): sets[o["i"]] = o["set"]

    def save(i, fr):   # saved as found (at most 24 waiting): a whole video's frames in memory would need ~17 GB
        nonlocal got; got += 1
        if sets.get(i) != cur[0]:
            for f in busy: f.result()
            busy.clear(); cur[0] = sets.get(i); studio_rec.setgrade("set=%s" % cur[0])
        busy.append(pool.submit(save1, i, fr))
        while len(busy) > 24: busy.pop(0).result()

    def save1(i, fr):
        im = Image.fromarray(fr)
        if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
        if studio_rec.POLISH: im = polish(im, lift=next((l for f0, f1, l in LIFTS if f0 <= i < f1), None))   # REC_POLISH=0: Studio's own picture, as in studio_rec (ignored here until 2026-12-28)
        im.save(os.path.join(a.out, f"{i:04d}.jpg"), quality=92)
        if a.check:   # sync proof: the frame must match its own reference better than the neighbours' references
            x = np.asarray(im.resize((135, 240)), np.float32); d = {}
            for o in (-1, 0, 1):
                ref = os.path.join(a.check, f"{i + o:04d}.jpg")
                if os.path.exists(ref): d[o] = float(np.abs(x - np.asarray(Image.open(ref).resize((135, 240)), np.float32)).mean())
            if 0 in d: errs.append((d[0], i, min(d, key=d.get)))
    j, prev = 0, None
    for t, _, fr in read_video(video):
        while j < len(want) and (prev is not None and abs(prev[0] - want[j][0]) <= abs(t - want[j][0])):
            save(want[j][1], prev[1]); j += 1
        prev = (t, fr)
        if j >= len(want): break
    while j < len(want): save(want[j][1], prev[1]); j += 1
    for f in busy: f.result()
    pool.shutdown()
    os.remove(video)                                        # the vault keeps the frames, not the raw recording
    if errs:
        errs.sort(); off = [e for e in errs if e[2] != 0]
        print("check vs reference: median diff %.1f, worst %s; %d of %d frames closer to a neighbour: %s"
              % (errs[len(errs) // 2][0], errs[-3:], len(off), len(errs), off[:8]))
    print(f"done {got} frames in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
