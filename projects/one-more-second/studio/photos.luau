-- One More Second: the three hall photos (TWO, FIVE, SEVEN) as live ViewportFrames on the frames' pictures. TRAP: a
-- ViewportFrame draws NOTHING in a SurfaceGui that sits under a workspace part; the gui must live in StarterGui with
-- Adornee = the picture part (found 2026-12-22). So the guis are StarterGui.OMS_Photos.<name>.
-- no image upload needed, the recorder films them like anything else. Each is a tiny scene: Mia's own rig at the age's
-- size in another outfit, a few backdrop parts, its own camera, a warm print tint. Eli is in none of them; every scene
-- leaves a boy-sized space beside her (the empty swing seat, the space on the porch, nobody's hands under the toddler).
-- Run after cast.luau, props.luau and the house build.
local SS = game.ServerStorage
local IS = game:GetService("InsertService")
local C = Color3.fromRGB
local house = workspace.SetHouseOMS
local function P(parent, size, cf, col, mat, shape)
  local p = Instance.new("Part"); p.Anchored = true; p.Size = size; p.CFrame = cf; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic
  if shape then p.Shape = shape end; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth; p.Parent = parent; return p
end
local function mia(parent, scale, shirt, pants, cf)
  local m = SS.OMS_Cast.Mia:Clone(); m:ScaleTo(1)
  for kind, id in { Shirt = shirt, Pants = pants } do
    local ok, a = pcall(function() return IS:LoadAsset(id):GetChildren()[1] end)
    if ok and a and a:IsA(kind) then local o = m:FindFirstChildOfClass(kind); if o then o:Destroy() end; a.Parent = m end
  end
  m:ScaleTo(scale); m.Parent = parent; m:PivotTo(cf); return m
end
local function swing(m, joint, part, rot)   -- turn a limb about its joint by rot (in the torso's frame); shoes follow their leg
  local j = m.Torso[joint]; local limb = m[part]; local tc = m.Torso.CFrame
  local p = (tc * j.C0).Position
  local turn = CFrame.new(p) * (tc.Rotation * rot * tc.Rotation:Inverse()) * CFrame.new(-p)
  for _, d in m:GetDescendants() do
    if d:IsA("BasePart") and d ~= limb then local w = d:FindFirstChildOfClass("WeldConstraint"); if w and w.Part0 == limb then d.CFrame = turn * d.CFrame end end
  end
  limb.CFrame = turn * limb.CFrame
end
local function photo(name, sky, build)
  local f = house.Hall:FindFirstChild(name); assert(f, name)
  for _, c in f.Picture:GetChildren() do if c:IsA("SurfaceGui") then c:Destroy() end end
  local host = game.StarterGui:FindFirstChild("OMS_Photos") or Instance.new("Folder", game.StarterGui); host.Name = "OMS_Photos"
  local o = host:FindFirstChild(name); if o then o:Destroy() end
  local g = Instance.new("SurfaceGui"); g.Name = name; g.Face = Enum.NormalId.Back; g.Adornee = f.Picture
  g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 160; g.Parent = host
  g.LightInfluence = 1; g.ClipsDescendants = true
  local vf = Instance.new("ViewportFrame"); vf.Name = "Photo"; vf.Size = UDim2.fromScale(1, 1); vf.BackgroundColor3 = sky; vf.BorderSizePixel = 0
  vf.Ambient = C(214, 196, 170); vf.LightColor = C(255, 240, 214); vf.LightDirection = Vector3.new(-0.5, -1, -0.6); vf.Parent = g
  local cam = Instance.new("Camera"); cam.Parent = vf; vf.CurrentCamera = cam
  build(vf, cam)
  local tint = Instance.new("Frame"); tint.Name = "PrintTint"; tint.Size = UDim2.fromScale(1, 1); tint.BackgroundColor3 = C(255, 214, 150); tint.BackgroundTransparency = 0.84; tint.BorderSizePixel = 0; tint.ZIndex = 5; tint.Parent = g
  local n = 0; for _, d in vf:GetDescendants() do if d:IsA("BasePart") then n += 1 end end; return n
end
local GRASS, SKY = C(118, 176, 92), C(150, 200, 240)
local out = {}

-- TWO: garden, summer. Up in the air laughing, arms out, cut at the waist by the bottom of the picture, nobody holding her.
out[#out + 1] = "TWO " .. photo("Photo_TWO", SKY, function(vf, cam)
  P(vf, Vector3.new(60, 1, 60), CFrame.new(0, -0.5, 0), GRASS, Enum.Material.Grass)
  P(vf, Vector3.new(40, 4, 2), CFrame.new(0, 2, 12), C(70, 130, 70), Enum.Material.Grass)                    -- hedge
  P(vf, Vector3.new(1.2, 9, 1.2), CFrame.new(-6, 4.5, 10), C(110, 80, 60), Enum.Material.Wood)
  for k = 0, 4 do P(vf, Vector3.new(6, 6, 6), CFrame.new(-6 + math.cos(k * 1.3) * 2.4, 10 + (k % 2), 10 + math.sin(k * 1.3) * 2), C(90, 160, 80), Enum.Material.Grass, Enum.PartType.Ball) end
  P(vf, Vector3.new(3, 3, 3), CFrame.new(7, 13, 14), C(255, 236, 150), Enum.Material.Neon, Enum.PartType.Ball)   -- sun
  for k = 0, 5 do P(vf, Vector3.new(0.5, 0.5, 0.5), CFrame.new(-5 + k * 2.1, 0.3, 9), ({ C(250, 220, 90), C(240, 120, 150), C(250, 250, 250) })[k % 3 + 1], nil, Enum.PartType.Ball) end
  local m = mia(vf, 0.5, 7201056042, 12106010521, CFrame.new(0, 5.2, 0) * CFrame.Angles(0, 0, math.rad(-9)))   -- rigs face -Z: toward the photo camera
  swing(m, "Right Shoulder", "Right Arm", CFrame.Angles(0, 0, math.rad(125))); swing(m, "Left Shoulder", "Left Arm", CFrame.Angles(0, 0, math.rad(-125)))
  cam.FieldOfView = 30; cam.CFrame = CFrame.lookAt(Vector3.new(0.3, 5.4, -4.6), Vector3.new(0, 6.0, 0))
end)

-- FIVE: alone on a two-seat swing, the other seat empty and a little lower, as if just left.
out[#out + 1] = "FIVE " .. photo("Photo_FIVE", SKY, function(vf, cam)
  P(vf, Vector3.new(60, 1, 60), CFrame.new(0, -0.5, 0), GRASS, Enum.Material.Grass)
  P(vf, Vector3.new(40, 5, 1), CFrame.new(0, 2.5, 10), C(170, 130, 96), Enum.Material.WoodPlanks)             -- fence
  for _, x in { -4.2, 4.2 } do P(vf, Vector3.new(0.5, 8, 0.5), CFrame.new(x, 4, 0), C(200, 60, 50), Enum.Material.Metal) end
  P(vf, Vector3.new(9, 0.5, 0.5), CFrame.new(0, 8, 0), C(200, 60, 50), Enum.Material.Metal)
  local function seat(x, y, lean)
    local c = CFrame.new(x, 8, 0) * CFrame.Angles(math.rad(lean), 0, 0)
    P(vf, Vector3.new(2, 0.2, 0.9), c * CFrame.new(0, -(8 - y), 0), C(240, 236, 226), Enum.Material.Wood)
    for _, s in { -0.9, 0.9 } do P(vf, Vector3.new(0.08, 8 - y, 0.08), c * CFrame.new(s, -(8 - y) / 2, 0), C(90, 90, 96), Enum.Material.Metal) end
    return c * CFrame.new(0, -(8 - y), 0)
  end
  local s1 = seat(-1.7, 2.0, 6); seat(1.7, 1.7, -14)
  local m = mia(vf, 0.68, 98882444299951, 12106010521, CFrame.new(0, 0, 0))
  m:PivotTo(s1 * CFrame.new(0, 0.1 + m.Torso.Size.Y / 2, 0.05) * (m.Torso.CFrame:ToObjectSpace(m:GetPivot())))
  swing(m, "Right Hip", "Right Leg", CFrame.Angles(math.rad(80), 0, 0)); swing(m, "Left Hip", "Left Leg", CFrame.Angles(math.rad(80), 0, 0))   -- knees toward the camera
  swing(m, "Right Shoulder", "Right Arm", CFrame.Angles(math.rad(35), 0, math.rad(20))); swing(m, "Left Shoulder", "Left Arm", CFrame.Angles(math.rad(35), 0, math.rad(-20)))
  cam.FieldOfView = 34; cam.CFrame = CFrame.lookAt(Vector3.new(0.8, 3.8, -15), Vector3.new(0, 3.9, 0))
end)

-- SEVEN: the porch, first school day. Left of centre, slate "FIRST DAY", a boy-sized space beside her.
out[#out + 1] = "SEVEN " .. photo("Photo_SEVEN", C(214, 190, 160), function(vf, cam)
  P(vf, Vector3.new(30, 1, 12), CFrame.new(0, -0.5, 0), C(150, 140, 128), Enum.Material.WoodPlanks)
  P(vf, Vector3.new(30, 14, 1), CFrame.new(0, 7, 3), C(150, 84, 66), Enum.Material.Brick)
  P(vf, Vector3.new(4.6, 8.6, 0.4), CFrame.new(-1.5, 4.3, 2.4), C(240, 234, 220))                              -- door trim
  P(vf, Vector3.new(4, 8.2, 0.5), CFrame.new(-1.5, 4.1, 2.3), C(170, 40, 46))                                  -- the red door
  P(vf, Vector3.new(0.4, 0.4, 0.4), CFrame.new(-2.9, 4, 2), C(200, 164, 90), Enum.Material.Metal, Enum.PartType.Ball)
  P(vf, Vector3.new(3.4, 4, 0.3), CFrame.new(4.6, 6, 2.5), C(120, 150, 190), Enum.Material.Glass)            -- window
  P(vf, Vector3.new(1.4, 1.2, 1.4), CFrame.new(2.1, 0.6, 1.6), C(230, 120, 40), nil, Enum.PartType.Ball)     -- a pumpkin
  P(vf, Vector3.new(3.2, 0.1, 1.8), CFrame.new(-1.5, 0.05, 1), C(150, 104, 66), Enum.Material.Fabric)          -- the mat
  local m = mia(vf, 0.78, 10284374355, 12106010521, CFrame.new(0.95, 0, 0))   -- the photo camera looks +Z, so +X is picture-left: she stands left of centre, the space in front of the door is empty
  local low = math.huge; for _, p in m:GetDescendants() do if p:IsA("BasePart") then low = math.min(low, p.Position.Y - p.Size.Y / 2) end end
  m:PivotTo(m:GetPivot() * CFrame.new(0, -low, 0))
  m.Torso.Color = C(240, 240, 240)
  swing(m, "Right Shoulder", "Right Arm", CFrame.Angles(math.rad(62), 0, math.rad(-14))); swing(m, "Left Shoulder", "Left Arm", CFrame.Angles(math.rad(62), 0, math.rad(14)))
  local sl = SS.OMS_Kit.Slate:Clone(); sl.Parent = vf; sl:ScaleTo(0.9)
  sl:PivotTo(CFrame.new(m.Torso.Position + Vector3.new(0, -0.15, -0.95)))
  cam.FieldOfView = 32; cam.CFrame = CFrame.lookAt(Vector3.new(0.2, 2.9, -11.5), Vector3.new(0, 2.7, 0))
end)
return table.concat(out, " | ")
