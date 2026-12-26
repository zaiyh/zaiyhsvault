"""Class Photo's gate stills, raw: look_gate.py [s1 s9 ...]  -> out/class-photo/look/<class|hall|halldim>/<n>.jpg and one contact sheet.
The camera lies on its side so a 9:16 picture uses the long side of Studio's window (the recorder's own trick)."""
import json, math, os, re, sys, time
import cv2, numpy as np
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
D = "projects/class-photo/studio/"; rd = lambda n: open(D + n, encoding="utf-8").read(); s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60)
SETS = {"class": ["s1", "s3", "s6", "s21", "s26", "s33"], "hall": ["s9", "s10", "s11", "s12", "s13", "s14"], "halldim": ["s15", "s16", "s17", "s18", "s19", "s20"]}
ids = json.load(open("assets/roblox/class-photo/ids.json")); want = sys.argv[1:]; ims = []
PHOTOS = "local ID = {" + ",".join(f"[{y}]='{ids[f'year{y}']}'" for y in range(6)) + """}
local function hang(p, id, glare) for _, d in p:GetChildren() do d:Destroy() end; local d = Instance.new("Decal"); d.Face = Enum.NormalId.Left; d.Texture = id; d.Parent = p
  local g = Instance.new("SurfaceGui"); g.Name = "Glare"; g.Face = Enum.NormalId.Left; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 80; g.LightInfluence = 0; g.Brightness = 1.15; g.ClipsDescendants = true; g.ZOffset = 0.1; g.Parent = p
  for k, q in { { 0.13, 0.27 }, { 0.36, 0.06 } } do local f = Instance.new("Frame"); f.BorderSizePixel = 0; f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(q[1], 0.5); f.Size = UDim2.fromScale(q[2], 1.7); f.Rotation = 9; f.BackgroundColor3 = Color3.fromRGB(255, 246, 222); f.Parent = g
    local u = Instance.new("UIGradient"); u.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.9), NumberSequenceKeypoint.new(0.25, k == 1 and 0.06 or 0.6), NumberSequenceKeypoint.new(0.75, k == 1 and 0.06 or 0.6), NumberSequenceKeypoint.new(1, 0.95) }); u.Parent = f end end
for _, d in workspace.SET_CLASSROOM:GetDescendants() do if d.Name == "class photo" then hang(d, ID[0]) end end
for i = 1, 5 do hang(workspace.SET_HALLWAY["HallPhoto" .. i]["hall photo " .. i], ID[i]) end; task.wait(1.5) return "six photos hung" """
try:
    assert "true" in s.luau("return tostring(workspace:GetAttribute('ClassPhoto'))"), "not Class Photo's place"
    s.luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21; return 1")   # the recorder's own level: on Automatic the stills get other shadows than the film
    q = "=" * 6; s.luau(f"local S = game.ServerStorage; local m = S:FindFirstChild('CPMoods') or Instance.new('ModuleScript'); m.Name = 'CPMoods'; m.Source = [{q}[\n{rd('CPMoods.lua')}]{q}]; m.Parent = S; return 1"); print(s.luau(PHOTOS))
    for st, shots in SETS.items():
        os.makedirs(f"out/class-photo/look/{st}", exist_ok=True)
        for i, sh in enumerate(shots):
            if want and sh not in want: continue
            print(s.luau(f"local SHOT = '{sh}'\n" + rd("poser.luau") + rd("lookshots.luau")))
            time.sleep(0.8); assert "ok" in s.luau("local c = workspace.CurrentCamera; return math.abs(c.CFrame.RightVector.Y) > 0.9 and 'ok' or 'camera moved: ' .. tostring(c.CFrame)"), "the camera did not stay on its side"
            im = cv2.rotate(cv2.imdecode(np.frombuffer(s.capture("gate"), np.uint8), 1), cv2.ROTATE_90_COUNTERCLOCKWISE); h, w = im.shape[:2]; k = int(w * 16 / 9); im = im[(h - k) // 2:(h + k) // 2]
            im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"out/class-photo/look/{st}/{i:05d}.jpg", im, [1, 98])
            t = cv2.resize(im, (360, 640)); cv2.putText(t, sh, (8, 24), 0, 0.7, (0, 255, 255), 2); ims.append(t)
finally:
    s.luau("workspace:SetAttribute('CamHold', nil); task.wait(0.1); workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed"); s.close()
c = min(6, len(ims)); ims += [np.zeros_like(ims[0])] * (-len(ims) % c); cv2.imwrite("out/class-photo/look/sheet.jpg", np.vstack([np.hstack(ims[k:k + c]) for k in range(0, len(ims), c)]), [1, 86])
