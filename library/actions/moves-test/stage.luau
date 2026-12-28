-- The before/after stage for Moves.lua: the same little scene twice, the old way upstairs, the new way downstairs. Practice only.
local S = game:GetService("ServerStorage")
local Mv, Act, OLD = require(S.MovesNew:Clone()), require(S.MovesOldAct:Clone()), require(S.MovesOldData:Clone())
local T = {}; local V, C, A, RGB, rad = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad
local O = V(0, 0, 900); local UP = 7.7
local CAST = { Boy = { hair = 62234425, skin = RGB(255, 214, 176), top = RGB(236, 184, 58), leg = RGB(52, 74, 130), W = 1.25 }, Girl = { hair = 62724852, skin = RGB(250, 206, 170), top = RGB(94, 146, 150), leg = RGB(92, 62, 58), W = 1.25 } }
local function part(p, n, s, cf, c, m) local q = Instance.new("Part"); q.Name = n; q.Size = s; q.CFrame = cf; q.Color = c; q.Material = m or Enum.Material.SmoothPlastic; q.Anchored = true; q.TopSurface = 0; q.BottomSurface = 0; q.Parent = p; return q end
function T.build()
  local f = workspace:FindFirstChild("MovesTest"); if f then f:Destroy() end; f = Instance.new("Folder"); f.Name = "MovesTest"
  for i = 0, 1 do local y = i * UP
    part(f, "Floor", V(60, 0.6, 12), C(O + V(0, y - 0.3, 0)), RGB(176, 128, 84), Enum.Material.WoodPlanks).CastShadow = false
    part(f, "Wall", V(60, 7.1, 0.6), C(O + V(0, y + 3.55, -6)), i == 1 and RGB(108, 100, 104) or RGB(116, 92, 74)).CastShadow = false
    part(f, "Skirting", V(60, 0.6, 0.2), C(O + V(0, y + 0.3, -5.6)), RGB(120, 82, 54)).CastShadow = false
    for n, c in CAST do
      local d = Instance.new("HumanoidDescription"); d.HairAccessory = tostring(c.hair)
      local ok, r = pcall(function() return game:GetService("Players"):CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6) end)
      if not ok then d.HairAccessory = ""; r = game:GetService("Players"):CreateHumanoidModelFromDescription(d, Enum.HumanoidRigType.R6); warn("no hair", n) end
      r.Name = n .. (i == 1 and "Old" or "New"); for _, q in r:GetDescendants() do if q:IsA("BasePart") then q.Anchored = true; q.CanCollide = false elseif q:IsA("Decal") and q.Parent.Name == "Head" or q:IsA("LuaSourceContainer") or q:IsA("Clothing") or q:IsA("ShirtGraphic") then q:Destroy() end end
      local h = r:FindFirstChildOfClass("Humanoid"); h.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
      local bc = r:FindFirstChildOfClass("BodyColors"); if bc then bc:Destroy() end
      for _, q in { "Head", "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do r[q].Color = q == "Head" and c.skin or q:find("Leg") and c.leg or c.top end
      require(S.OldSoulsRoom:Clone()).faces(r, c.W / 1.8); r.Parent = f
    end
  end
  -- one warm lamp from the camera's side for each floor, over a dim warm room
  local L = game:GetService("Lighting"); for k, v in { Ambient = RGB(104, 90, 78), OutdoorAmbient = RGB(104, 90, 78), Brightness = 0, ClockTime = 0, ExposureCompensation = 0.1 } do if L:GetAttribute("MV_" .. k) == nil then L:SetAttribute("MV_" .. k, L[k]) end; L[k] = v end
  for i = 0, 1 do for _, x in { -12, 7 } do local p = part(f, "Lamp", V(0.2, 0.2, 0.2), C(O + V(x, i * UP + 6.5, 15), O + V(x * 0.8, i * UP + 2.6, 0)), RGB(255, 255, 255)); p.Transparency = 1; local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Front; s.Angle = 100; s.Range = 40; s.Brightness = i == 1 and 0.8 or 0.66; s.Color = RGB(255, 222, 184); s.Shadows = true; s.Parent = p end end
  f.Parent = workspace; return T.check()
end
function T.off() local L = game:GetService("Lighting"); for _, k in { "Ambient", "OutdoorAmbient", "Brightness", "ClockTime", "ExposureCompensation" } do local v = L:GetAttribute("MV_" .. k); if v ~= nil then L[k] = v; L:SetAttribute("MV_" .. k, nil) end end; local f = workspace:FindFirstChild("MovesTest"); if f then f:Destroy() end; return "test stage gone, light back" end
function T.check() local o = {}; for _, r in workspace.MovesTest:GetChildren() do if r:IsA("Model") then local a = 0; for _, q in r:GetDescendants() do if q:IsA("Accessory") then a += 1 end end; o[#o + 1] = r.Name .. " hair " .. a end end; return table.concat(o, ", ") end
local function face(r, eyes, mouth) local n = 0; for _, p in r:GetChildren() do if p.Name == "FacePlate" then n += 1; for _, g in p:GetChildren() do g.Enabled = g.Name == (n <= 2 and eyes or mouth) end end end end

------------------------------------------------ the new way
local W, E = 90, -90                                                              -- yaw: 90 looks to -X, -90 to +X
T.score = {
  Boy = Mv.new({ at = V(-13, 0, 0), yaw = E, seed = 3 }, {
    { 0, "go", to = V(0.4, 0, 0), kind = "walk" }, { 1.9, "look", HT = -8, HU = 3 }, { 3.15, "turn", yaw = -146 }, { 3.3, "look", HT = 6 }, { 4.0, "listen", len = 1.6 }, 
    { 5.75, "talk", len = 1.35, arms = "R" }, { 7.1, "look", HT = -34, HU = 4 }, { 7.35, "start", len = 0.35 }, { 7.8, "look", HT = 0 }, { 7.8, "go", to = V(-22, 0, 0), kind = "run" } }),
  Girl = Mv.new({ at = V(5.7, 0, 0), yaw = 170, seed = 8, back = "L" }, {
    { 0.9, "look", HT = -48, HU = 2 }, { 2.2, "turn", yaw = 142 }, { 2.3, "look", HT = -2 }, { 3.7, "talk", len = 1.95 }, { 5.75, "listen", len = 1.4 },
    { 7.2, "pose", RA = { 98, -6 }, BF = 5, len = 0.9 }, { 8.3, "pose", RA = { 160, 14 }, wave = 20, HU = 5, len = 1.6 } }),
}
------------------------------------------------ the old way, as Memory Shop does it: lerp the body, fade the legs, breathing clip, one arm pose
local J = { "Neck", "Left Shoulder", "Right Shoulder", "Left Hip", "Right Hip" }
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function clip(r, name, t) local d = OLD[name]; local k = d.k; local i = 1; t = t % d.len; while i < #k - 1 and k[i + 1][1] <= t do i += 1 end
  local a, b = k[i], k[i + 1]; local u = math.clamp((t - a[1]) / (b[1] - a[1]), 0, 1)
  local function q(o) return C(0, 0, 0, a[o], a[o + 1], a[o + 2], a[o + 3]):Lerp(C(0, 0, 0, b[o], b[o + 1], b[o + 2], b[o + 3]), u) end
  local rj = joint(r, "RootJoint"); if not rj:GetAttribute("RestC0") then for _, n in { "RootJoint", unpack(J) } do local m = joint(r, n); m:SetAttribute("RestC0", m.C0) end end
  local function set(n, o, p) local m = joint(r, n); local rest = m:GetAttribute("RestC0"); local c = rest.Rotation; m.C0 = rest * (c:Inverse() * q(o) * c + (p or Vector3.zero)) end
  set("RootJoint", 5, rj:GetAttribute("RestC0").Rotation:Inverse() * V(a[2], a[3], a[4]):Lerp(V(b[2], b[3], b[4]), u)); for n, j in J do set(j, 5 + n * 4) end end
local function hash() return 0.2 end
local GAITFN = --[[GAIT]] nil
local function ease(x) x = math.clamp(x, 0, 1); return x * x * (3 - 2 * x) end
local function k01(t, a, b) return ease((t - a) / (b - a)) end
local function put(r, x, yaw) r.HumanoidRootPart.CFrame = C(O + V(x, UP + 3, 0)) * A(0, rad(yaw), 0); for _, n in { "RootJoint", unpack(J) } do local m = joint(r, n); local c = m:GetAttribute("RestC0"); if c then m.C0 = c end end end
local function oldBoy(r, t)
  if t < 3.3 then put(r, -13 + 13.4 * math.clamp(t / 3.3, 0, 1), E); GAITFN(r, "walk", t, { k = 1 - k01(t, 3.1, 3.3), rate = 0.9 }); face(r, "smile", "smile")
  elseif t < 7.8 then put(r, 0.4, -146); clip(r, "breathing_idle", t); local tk = t > 5.75 and t < 7.1; if tk then Act.apply(r, { RA = { 60, 4 } }) end; face(r, "smile", tk and t * 5.5 % 1 < 0.5 and "oh" or "smile"); if t > 7.35 then face(r, "oh", "oh") end
  else put(r, 0.4 - 13 * (t - 7.8), W); GAITFN(r, "run", t, { rate = 1.5 }); face(r, "smile", "oh") end end
local function oldGirl(r, t)
  local tk = t > 3.7 and t < 5.65; put(r, 5.7, 170 - 28 * k01(t, 2.2, 2.5)); clip(r, "breathing_idle", t + 2)
  local ra = 60 * k01(t, 3.7, 3.95) * (1 - k01(t, 5.5, 5.7)); if t > 7.2 then ra = 98 * k01(t, 7.2, 7.4) end; if t > 8.3 then ra = 160 + 20 * math.sin((t - 8.3) * 13.8) end
  if ra > 1 then Act.apply(r, { RA = { ra, 4 } }) end; face(r, "smile", tk and t * 5.5 % 1 < 0.5 and "oh" or "smile") end

function T.pose(_, t)
  local f = workspace.MovesTest
  for n in CAST do
    local r = f[n .. "New"]; local w = Mv.pose(r, T.score[n], t); r.HumanoidRootPart.CFrame += O; Mv.solve(r)
    local sc = n == "Boy" and t > 7.35; face(r, w.blink and "blink" or sc and t < 8.4 and "oh" or "smile", (w.mouth == 2 or sc) and "oh" or w.mouth == 1 and "oh" or "smile")
  end
  oldBoy(f.BoyOld, t); oldGirl(f.GirlOld, t); Mv.solve(f.BoyOld); Mv.solve(f.GirlOld)
  local cam = workspace.CurrentCamera; cam.CameraType = Enum.CameraType.Scriptable; cam.FieldOfView = 10.2; cam.CFrame = C(O + V(-2.2, UP - 0.35, 86)); cam.Focus = cam.CFrame * C(0, 0, -86)
end
-- numbers: how far a foot slides while it is on the ground, and the biggest jump of any part between two frames
function T.measure()
  local f = workspace.MovesTest; local out = {}
  for _, n in { "BoyOld", "BoyNew", "GirlOld", "GirlNew" } do
    local r = f[n]; local slide, frames, below, jump, jt, still, calm = 0, 0, 0, 0, 0, 0, 0; local pf, pv, pp = {}, {}, {}
    for i = 0, 300 do local t = i / 30; T.pose("", t); local mv = 0
      for _, l in { "Right Leg", "Left Leg" } do local q = r[l]; local base = O.Y + (n:find("Old") and UP or 0); local best
        local mn; for _, z in { -0.5, 0.5 } do local p = (q.CFrame * C(0, -1, z)).Position; if not best or p.Y < best.Y then best = p end; local key = l .. z
          local was = pf[key]; if was and p.Y - base < 0.03 and was.Y - base < 0.03 and t < 7.8 then mn = math.min(mn or 9, ((p - was) * V(1, 0, 1)).Magnitude) end; pf[key] = p end; slide += mn or 0
        below = math.max(below, base - best.Y) end
      for _, q in { "Torso", "Head", "Right Arm", "Left Arm" } do local p = r[q].Position; local v = pp[q] and p - pp[q]; if v then mv += v.Magnitude; if pv[q] and (v - pv[q]).Magnitude > jump then jump = (v - pv[q]).Magnitude; jt = t end end; pp[q] = p; pv[q] = v end
      if i > 0 and mv < 0.012 then still += 1 end
    end
    out[#out + 1] = ("%s: planted feet slid %.2f studs in all, worst below floor %.2f, biggest jerk %.2f at %.2fs, dead-still frames %d"):format(n, slide, below, jump, jt, still)
  end
  return table.concat(out, "\n")
end
return T
