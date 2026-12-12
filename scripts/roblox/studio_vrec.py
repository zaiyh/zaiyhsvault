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
from studio_rec import STUDIO, push, polish

HOLD, SEG, WARM = 0.2, 60, 1.5   # hold per pose, poses per batch, settle time after each cut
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
return 1"""

# one batch: flash, then each pose held HOLD s; returns each pose's start, seconds after the flash went away
BATCH = """
local S = require(game.ServerStorage.Shots); local cam = workspace.CurrentCamera; local f = workspace.SyncFlash
local function pose(i)                         -- unrolled: the viewport is portrait already; returns the shot name
  local info = S.frame(i); cam.CFrame = S.view.cf; cam.FieldOfView = S.view.vfov; return info:match("^%%d+ (%%S+)")
end
local shot = pose(%d); task.wait(%f); f.CFrame = cam.CFrame * CFrame.new(0, 0, -1); task.wait(0.5)
f.CFrame = CFrame.new(0, -5000, 0); task.wait(); local c0 = os.clock()
local ts = {}
for _, i in {%s} do
  local sh = pose(i)
  -- after a cut the camera has jumped: Studio's lighting takes ~1 s to settle (frames came out washed bright)
  if sh ~= shot then shot = sh; task.wait(%f) end
  task.wait()                                   -- one render with the new pose
  local s = os.clock(); ts[#ts + 1] = s - c0
  while os.clock() - s < %f do task.wait() end
end
f.CFrame = cam.CFrame * CFrame.new(0, 0, -1); task.wait(); local c1 = os.clock() - c0; task.wait(0.5)
f.CFrame = CFrame.new(0, -5000, 0)
return game:GetService("HttpService"):JSONEncode({ ts = ts, c1 = c1 })"""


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
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    s = Studio(studio_id=STUDIO)
    batches, before = [], set(glob.glob(os.path.join(VID, "*.mp4")))
    try:
        push(s, a.shots)
        n = int(s.luau("return require(game.ServerStorage.Shots).count()"))
        frames = [int(x) for x in a.frames.split(",")] if a.frames else list(range(a.a, min(a.b or n, n)))
        s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; return 1")
        vp = s.luau(SETUP); assert vp.replace(" ", "") == "1080,1920", f"viewport {vp}"
        s.call("open_plugin", {"plugin_id": "ViewSelector", "item_id": "Toggle", "plugin_type": "Feature",
                               "data_model": "Standalone", "open": False})   # the view cube is recorded otherwise
        t0 = time.time(); plugin(s, True); rec = True; time.sleep(1.5)
        for k in range(0, len(frames), SEG):
            seg = frames[k:k + SEG]
            r = json.loads(s.luau(BATCH % (seg[0], WARM, ",".join(map(str, seg)), WARM, HOLD)))
            batches.append((list(zip(seg, r["ts"])), r["c1"]))
            print(f"{k + len(seg)}/{len(frames)} posed, {(time.time() - t0) / (k + len(seg)):.2f} s/frame", flush=True)
        time.sleep(0.5); plugin(s, False); rec = False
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
    # pass 1: white runs (start, end); each batch is bracketed by two: its times are stretched to fit between them,
    # since the recording's clock and Studio's os.clock() drift ~1% apart
    runs, start, last = [], None, 0
    for t, m, _ in read_video(video):
        if m > 235 and start is None: start = t
        elif m <= 235 and start is not None: runs.append((start, t)); start = None
        last = t
    if start is not None: runs.append((start, last))
    assert len(runs) == 2 * len(batches), f"found {len(runs)} flashes for {len(batches)} batches (2 each)"
    want = []
    for k, (b, c1) in enumerate(batches):
        e, s1 = runs[2 * k][1], runs[2 * k + 1][0]
        want += [(e + (ts + HOLD / 2) * (s1 - e) / c1, i) for i, ts in b]
    want.sort()
    # pass 2: the video frame nearest each pose's mid-hold
    errs, got = [], 0

    def save(i, fr):   # saved as found: a whole video's frames held in memory would need ~17 GB
        nonlocal got; got += 1
        im = Image.fromarray(fr)
        if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
        im = polish(im); im.save(os.path.join(a.out, f"{i:04d}.jpg"), quality=92)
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
    os.remove(video)                                         # the vault keeps the frames, not the raw recording
    if errs:
        errs.sort(); off = [e for e in errs if e[2] != 0]
        print("check vs reference: median diff %.1f, worst %s; %d of %d frames closer to a neighbour: %s"
              % (errs[len(errs) // 2][0], errs[-3:], len(off), len(errs), off[:8]))
    print(f"done {got} frames in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
