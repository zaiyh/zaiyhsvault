"""Class Photo: chosen frames of the first scene as graded stills, no recording.
usage: stills.py <out name> <shots file.lua> <frame,frame,...>   -> out/class-photo/<out name>/{raw,graded}/<frame>.jpg + sheet.jpg
Same view trick as look_gate.py: the camera lies on its side so 9:16 uses the window's long side."""
import os, re, subprocess, sys, time
import cv2, numpy as np
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
D = "projects/class-photo/studio/"; name, src, want = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")]
O = f"out/class-photo/{name}/"; [os.makedirs(O + d, exist_ok=True) for d in ("raw", "graded")]
s = Studio(timeout=120); sid = re.search(r'"id":"([^"]+)","mode":"[^"]*","name":"Class Photo', s.text(s.sid)); assert sid, "Class Photo is not open in Studio"; s.sid = sid.group(1)
code = open(D + src, encoding="utf-8").read(); assert "]======]" not in code
sets = {}
try:
    assert "true" in s.luau("return tostring(workspace:GetAttribute('ClassPhoto'))"), "not Class Photo's place"
    s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; if _G.CPS then pcall(_G.CPS.finish) end for _, k in {'CAM1','CAM2','CAM3','CAM4','CAM5','CAM6','CAM7','B3','B4','B5'} do _G[k] = nil end local S = game.ServerStorage; local m = S:FindFirstChild('Shots') or Instance.new('ModuleScript'); m.Name = 'Shots'; m.Source = [======[\n" + code + "]======]; m.Parent = S; _G.CPS = require(m:Clone()); return 1")
    # a locked part gets no hover box (the thin white line Studio draws round whatever the mouse is over); unlocked again at the end
    s.luau("_G.LK = {} for _, d in workspace:GetDescendants() do if d:IsA('BasePart') and not d.Locked then d.Locked = true; _G.LK[#_G.LK + 1] = d end end return #_G.LK")
    for i in want:
        r = s.luau(f"local r = _G.CPS.frame({i}); for _, a in game:GetService('CoreGui').DraggerUI:GetDescendants() do if a:IsA('HandleAdornment') then a.Visible = false; a.Transparency = 1 elseif a:IsA('Highlight') then a.Enabled = false; a.OutlineTransparency = 1; a.FillTransparency = 1 end end; task.wait(0.15); return r")
        g = s.luau("local b = workspace.Actors:FindFirstChild('Boy'); if not b then return '' end local a = b['Right Arm']; local m = -math.huge; for _, x in {-.5,.5} do for _, z in {-.5,.5} do m = math.max(m, (a.CFrame * CFrame.new(a.Size.X * x, -a.Size.Y / 2, a.Size.Z * z)).Position.X) end end return string.format('right hand to glass %.2f', 31.80 - m)"); print(r, g); sets.setdefault(re.search(r"set=(\w+)", r).group(1), []).append(i); time.sleep(1.2 if "newface" in r else 0.5)
        im = cv2.rotate(cv2.imdecode(np.frombuffer(s.capture("still"), np.uint8), 1), cv2.ROTATE_90_COUNTERCLOCKWISE); h, w = im.shape[:2]; k = int(w * 16 / 9); im = im[max(0, (h - k) // 2):(h + k) // 2]
        cv2.imwrite(f"{O}raw/{i:05d}.jpg", cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC), [1, 98])
finally:
    s.luau("for _, d in _G.LK or {} do d.Locked = false end _G.LK = nil return 1")
    s.luau("if _G.CPS then _G.CPS.finish(); _G.CPS = nil end return 1"); s.close()
env = dict(os.environ, REC_SETGRADE=D + "setgrade_v1.json", REC_SOFT="0", REC_GRAIN="0")   # as grade_check.py: SOFT 1 measured 0.77x sharp, 2026-12-27
for m, fs in sets.items(): subprocess.run([sys.executable, "scripts/roblox/grade_frames.py", O + "raw", O + "graded", "--set", m, "--only", ",".join(map(str, fs))], check=True, env=env)
ims = [cv2.resize(cv2.imread(f"{O}graded/{i:05d}.jpg"), (360, 640)) for i in want]; c = min(4, len(ims)); ims += [np.zeros_like(ims[0])] * (-len(ims) % c)
cv2.imwrite(O + "sheet.jpg", np.vstack([np.hstack(ims[k:k + c]) for k in range(0, len(ims), c)]), [1, 90]); print(O + "sheet.jpg")
