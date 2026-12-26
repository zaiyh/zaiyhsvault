---------------------------------------------------------------- V1: shots s1-s5 (projects/memory-shop/shots.md), 30 fps
-- Cuts = each row's first word (words.json). s4 cuts in 0.2 s before "Clink" so the marble LANDS on the word (2.96).
-- PLAN coordinates (x east, z north); the room: door side x -11, jar wall x -34, counter front x -25.95, floor y 12.37.
local FPS, CUTS = 30, { 0, 0.88, 2.13, 2.75, 3.49, 5.66 }
local END, T_LAND = CUTS[#CUTS], 2.96
local FL, STEP, TOP = 12.366, 13.066, 15.066            -- floor, the children's step, counter top
local SHOP = workspace.TernBay.Dunns
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local VER = 9
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end
local function stand(who, x, z, a, y)                    -- a = plan angle: 0 east, 90 north, 180 west
  local r = actor(who); put(r, 60000 - x, 16, z, 60000 - (x + 10 * math.cos(rad(a))), z + 10 * math.sin(rad(a)), { y = y or FL }); return r
end
local function boyFace(r, emo) bface(r, emo) end
-- point an arm at a world point: the shoulder turns so the hand lies on the line to it (k blends from the posed arm)
local function reach(r, side, target, k)
  if k <= 0 then return end
  solve(r); local s = r:GetScale(); local sg = side == "R" and 1 or -1
  local to, armP = r.Torso, r[side == "R" and "Right Arm" or "Left Arm"]
  local W = (to.CFrame * CFrame.new(1.5 * sg * s, 0.5 * s, 0)).Position
  local dir = (target - W).Unit; local up = -dir; local fw = to.CFrame.LookVector; fw = fw - up * fw:Dot(up)
  if fw.Magnitude < 0.2 then fw = to.CFrame.UpVector; fw = fw - up * fw:Dot(up) end
  local right = fw.Unit:Cross(up)
  local want = CFrame.fromMatrix(W + dir * 0.5 * s, right, up, -fw.Unit)
  local m = joint(r, side == "R" and "Right Shoulder" or "Left Shoulder"); rest(m)
  local c0 = to.CFrame:Inverse() * want * m.C1
  m.C0 = m.C0:Lerp(c0, k); m.Transform = CFrame.identity
end
local function hand(r, side) solve(r); local a = r[side == "R" and "Right Arm" or "Left Arm"]; return (a.CFrame * CFrame.new(0, -1.0 * r:GetScale(), 0)).Position end

-- film-set flat (stage 3): the street wall with its window and door lifts out only while the lens stands outside it (s1)
local OFF = SS:FindFirstChild("MS_Flat") or Instance.new("Folder"); OFF.Name = "MS_Flat"; OFF.Parent = SS
local FLAT = {}
for _, par in { SHOP, OFF } do for _, n in { "Front", "Window", "Door", "ShopBell", "JarWindow" } do local m = par:FindFirstChild(n); if m then FLAT[#FLAT + 1] = { m, SHOP } end end end
for _, par in { SHOP.Shell, OFF } do for _, m in par:GetChildren() do if m.Name == "WallFront" or m.Name:find("^DoorPost") or m.Name == "DoorHead" then FLAT[#FLAT + 1] = { m, SHOP.Shell } end end end
for _, par in { SHOP.Life, OFF } do for _, m in par:GetChildren() do if m.Name:find("^Clock") or m.Name == "HandH" or m.Name == "HandM" or m.Name:find("^Brolly") then FLAT[#FLAT + 1] = { m, SHOP.Life } end end end
for _, m in workspace.TernBay.Layout:GetDescendants() do   -- plain street stand-ins between the lens and the shop
  if m:IsA("BasePart") and m.Size.Y > 3 and m.Size.X < 6 and m.Size.Z < 6 then local x, z = 60000 - m.Position.X, m.Position.Z; if x > -13 and x < 0 and z > 126 and z < 146 then FLAT[#FLAT + 1] = { m, m.Parent } end end
end
do
  for _, m in workspace.TernBay.Layout:GetDescendants() do if m:IsA("BasePart") and m.Name == "Pavement" and math.abs(60000 - m.Position.X + 9) < 2.5 and math.abs(m.Position.Z - 136) < m.Size.Z / 2 then FLAT[#FLAT + 1] = { m, m.Parent } end end
end
local function flat(out) for _, q in FLAT do local want = out and OFF or q[2]; if q[1].Parent ~= want then q[1].Parent = want end end end

---------------------------------------------------------------- the red bike (library/props/red_bike): wheels, crank and bars turn
local KB = SS.MS_Kit.Bike
local BIKE
local function bike(x, z, a, o)                          -- o = { f, r = wheel turns (rad), steer, lean (deg) }
  if not BIKE then
    local old = P:FindFirstChild("Bike"); if old then old:Destroy() end
    BIKE = Instance.new("Model"); BIKE.Name = "Bike"; BIKE.Parent = P
    for _, d in KB:GetChildren() do local c = d:Clone(); c.CastShadow = true; c.Parent = BIKE end
  end
  local base = CFrame.new(60000 - x, FL, z) * CFrame.Angles(0, math.atan2(-math.cos(rad(a)), math.sin(rad(a))), 0) * CFrame.Angles(0, 0, rad(o.lean or 0))
  local function turn(part, q) local at, ax = KB:GetAttribute(part .. "_at"), KB:GetAttribute(part .. "_axis").Unit; return CFrame.new(at) * CFrame.fromAxisAngle(ax, q) * CFrame.new(-at) end
  local st = turn("steer", rad(o.steer or 0))
  local T_ = { body = CFrame.identity, steer = st, wheelF = st * turn("wheelF", o.f or 0), wheelR = turn("wheelR", o.r or 0), crank = turn("crank", o.r or 0) }
  for _, d in BIKE:GetChildren() do d.CFrame = base * T_[d.Name:match("^(%w-)__")] * KB[d.Name].CFrame end
  return base, st
end
local GRIP = V(0.86, 3.10, 0.24)                         -- the grip on the bike's own +X side (its LEFT hand side when it rolls +Z)

---------------------------------------------------------------- the marble and Toby's jar
local JAR = SHOP.Acting.Jar_TOBY
local JP0 = JAR:GetAttribute("P0"); if not JP0 then JP0 = JAR.WorldPivot; JAR:SetAttribute("P0", JP0) end
local PILE = {}
for _, d in JAR.Marbles:GetChildren() do if d:IsA("BasePart") then PILE[#PILE + 1] = d end end
for _, q in PILE do if not q:GetAttribute("Rel") then q:SetAttribute("Rel", JP0:ToObjectSpace(q.CFrame)) end end   -- where each one rests in the jar
table.sort(PILE, function(a, b) return a:GetAttribute("Rel").Y > b:GetAttribute("Rel").Y end)
local function mk(name, size, light_)
  local q = P:FindFirstChild(name); if q then return q end
  q = Instance.new("Part"); q.Name = name; q.Shape = Enum.PartType.Ball; q.Size = V(size, size, size); q.Material = Enum.Material.Glass; q.Reflectance = 0.06; q.Color = Color3.fromRGB(56, 96, 235)
  q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CastShadow = false
  local l = Instance.new("PointLight"); l.Color = Color3.fromRGB(90, 134, 255); l.Range = light_; l.Brightness = 1.6; l.Parent = q; q.Parent = P; return q
end
local function jar(T)                                    -- s1: Dunn slides it under the marble
  local k = ease((T - 0.22) / 0.4); local cf = JP0 + V(0.85 * (1 - k), 0, 0)
  JAR:PivotTo(cf * CFrame.Angles(0, T >= CUTS[4] and T < CUTS[5] and rad(-42) or 0, 0))   -- s4: the label turned to the lens
  local h = T - T_LAND; local fl = h >= 0 and math.exp(-h * 5) or 0
  for i, q in PILE do                                      -- the top of the pile hops once as it lands (always from its rest place)
    local a = h * 14 - i * 0.35; local up = (i <= 7 and h >= 0 and a > 0 and a < math.pi) and 0.07 * math.sin(a) or 0
    q.CFrame = JAR.WorldPivot * q:GetAttribute("Rel") + V(0, up, 0)
  end
  local g = mk("JarFlash", 0.12, 7); g.Transparency = 1; g.Position = (cf * CFrame.new(0, 0.85, 0)).Position; g.PointLight.Range = 4; g.PointLight.Brightness = 0.3 + 1.0 * fl
  return cf
end

---------------------------------------------------------------- the boy
local BX, BZ = -25.0, 135.7
local SLOT = (JP0 * CFrame.new(0, 1.55, 0)).Position      -- the hole in the lid
local function boy(T)
  local s3 = (T >= CUTS[3] and 1 or 0) * ease((T - CUTS[3] + 0.17) / 0.32) * (1 - ease((T - CUTS[4] + 0.02) / 0.03))   -- s3: he swings round to the bike
  local rock = s3 * math.sin((T - CUTS[3]) * 9.5)
  local b = stand("Boy", BX, BZ, 165 - 80 * s3, STEP)
  clip(b, "breathing_idle", T)
  -- s1 lifts the marble high; s2 lowers it to the slot; fingers open at the start of s4
  local up = T < CUTS[2] and ease((T + 0.25) / 0.8) or 1 - ease((T - CUTS[2]) / 0.3)
  local shake = T >= CUTS[5] and math.sin(clamp((T - CUTS[5] - 1.4) / 0.42) * math.pi * 2) or 0
  local look = T >= CUTS[2] + 0.4 and T < CUTS[3] and ease((T - CUTS[2] - 0.4) / 0.18) or 0
  local HT, HU = 38, 2                                                      -- eyes on the marble
  if T < CUTS[2] then HT, HU = 34, 14 * up
  elseif T < CUTS[3] then HT, HU = lerp(40, 4, look), lerp(-3, -4, look)   -- s2: from the marble down to the bike
  elseif T < CUTS[4] then HT, HU = -34, -5
  elseif T >= CUTS[5] then
    local t = T - CUTS[5]; local drift = ease((t - 0.4) / 0.4) * (1 - ease((t - 1.75) / 0.2))
    HT, HU = lerp(-12, 9, drift) + 13 * shake + 2.5 * math.sin(t * 2.6), lerp(1, 4, drift)
  end
  pose(b, { BF = 4 + 4 * up - 5 * s3 * 0.5, BT = 4 * rock, HT = HT, HU = HU, RA = { 40, 20 }, LA = { 70, 30 } })
  -- right hand never leaves the red handlebar
  local pull = s3 * 0.32
  local bx, bz = -23.5, 138.36 - pull
  local base, st = bike(bx, bz, 205, { r = -1.6 * (1 - math.exp(-T * 1.6)) * 3.2, f = -(s3 * (T - CUTS[3]) * 7), steer = 10 * s3 + 5 * rock, lean = 5 * s3 + 3 * rock })
  local grip = (base * st * CFrame.new(-GRIP.X, GRIP.Y, GRIP.Z)).Position
  local grip2 = (base * st * CFrame.new(GRIP.X, GRIP.Y, GRIP.Z)).Position
  if (grip2 - b.Torso.Position).Magnitude < (grip - b.Torso.Position).Magnitude then grip = grip2 end
  reach(b, "R", grip, 1)
  local open = T >= CUTS[4] and ease((T - CUTS[4] - 0.02) / 0.2) or 0
  local aim = SLOT + V(0, 0.42, 0) + V(-0.8, 2.6, -0.2) * up
  if T >= CUTS[5] then aim = SLOT + V(-0.7, 0.1, 0.2) end
  reach(b, "L", aim + V(-0.25 * open, 0.2 * open, 0.1 * open), 1)
  local m = mk("Marble", 0.3, 3.4)
  if T < CUTS[4] + 0.05 then
    local a = b["Left Arm"]; hand(b, "L"); m.Position = (a.CFrame * CFrame.new(0, -1.19 * b:GetScale(), 0)).Position; m.PointLight.Brightness = 0.9 + 0.3 * math.sin(T * 9)
    m:SetAttribute("Last", m.Position)
  elseif T < T_LAND then
    local k = (T - CUTS[4] - 0.05) / (T_LAND - CUTS[4] - 0.05)
    local top = SLOT + V(0, 0.34, 0); m.Position = top:Lerp((JP0 * CFrame.new(0, 1.12, 0)).Position, k * k); m.PointLight.Brightness = 1.1
  else m.Position = (JP0 * CFrame.new(0.05, 1.12 + 0.12 * math.max(0, math.sin((T - T_LAND) * 16)) * math.exp(-(T - T_LAND) * 9), 0)).Position; m.PointLight.Brightness = 0.5 + 0.8 * math.exp(-(T - T_LAND) * 6) end
  local emo = "glad"
  if T >= CUTS[2] + 0.7 then emo = "grin" end
  if T >= CUTS[5] + 0.4 and T < CUTS[5] + 1.78 then emo = "flat" elseif T >= CUTS[5] then emo = "glad" end        -- s5: the eyes go blank, then the grin is back
  boyFace(b, emo)
  return b
end

---------------------------------------------------------------- Mr. Dunn and the people waiting
local function dunn(T, jcf)
  local side = T >= CUTS[5]                                   -- s5: out of the lens's way
  local d = stand("Dunn", -29.0, T < CUTS[2] and 132.9 or side and 131.9 or 136.1, T < CUTS[2] and 24 or side and 20 or -28, FL); clip(d, "breathing_idle", T)
  pose(d, { BF = 9 + 5 * ease((T - 0.2) / 0.4), HU = -6 + 8 * ease((T - 0.5) / 0.3), HT = -4, RA = { 60, 0 }, LA = { 60, 0 } })
  local c = jcf.Position
  if not side then reach(d, "R", c + V(0.55, 0.42, -0.3), 1); reach(d, "L", c + V(0.55, 0.42, 0.5), 1) end
  return d
end
local function queue(T)
  local L = stand("Lady", -19.6, 129.9, 150, FL); clip(L, "breathing_idle", T + 1); pose(L, { HT = 14 + 10 * math.sin(T * 1.3), HU = 2, RA = { 62, -18 }, LA = { 62, -18 } })
  local o = stand("QOldMan", -16.6, 129.9, 160, FL); clip(o, "breathing_idle", T + 2); pose(o, { HT = -20 + 16 * math.sin(T * 0.9 + 1), HU = 10, RA = { 20 + 90 * ease((T - 0.2) / 0.35), 6 }, LA = { 8, 4 } })
  if T >= CUTS[5] then                                     -- s5: behind him the old man crosses to the window
    local z = 132.0 + 2.6 * (T - CUTS[5]); o = stand("QOldMan", -15.4, z, 90, FL); gait(o, "walk", T)
  end
  local g = stand("QGirl", -14.0, 129.7, 160, FL); clip(g, "breathing_idle", T); pose(g, { HOP = 0.16 * math.abs(math.sin(T * 5)), HT = 24, HU = 12, RA = { 12, 10 }, LA = { 12, 10 } })
end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp) local k = OSCam.ease(u); return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp) end
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function scene(T) local j = jar(T); local b = boy(T); local d = dunn(T, j); queue(T); return b, d end
local function push(p0, l0, f, u, T, amp, l1) return shotCam(p0, p0 + (l0 - p0) * f, l0, l1 or l0, u, T, amp or 0.3) end

shot(1, "s1 sold", function(t, u, d, T)                  -- WIDE: low behind the bike, up at the counter and the wall of jars
  local fl = P:FindFirstChild("FlatFloor")                 -- the shop's boards run on under the lens where the street would show
  if not fl then fl = SHOP.Shell.Floor:Clone(); fl.Name = "FlatFloor"; fl.Parent = P end
  local F = SHOP.Shell.Floor; local th = math.atan(0.12)   -- up a slight ramp: the ground outside is 0.7 higher than the shop floor
  local up = CFrame.Angles(0, 0, -th)
  fl.CFrame = CFrame.new(60011.4, F.Position.Y + F.Size.Y / 2, F.Position.Z) * up * CFrame.new(-F.Size.X / 2, -F.Size.Y / 2, 0)
  scene(T); return push(Wp(-4.6, 136.2, FL + 2.4), Wp(-26.6, 135.6, FL + 5.0), 0.14, u, T), 60
end)
shot(2, "s2 worst day", function(t, u, d, T)             -- WAIST: across the counter, marble and jar lower right, bars lower left
  local b = scene(T); solve(b); local h = b.Head.Position
  return push(Wp(-30.6, 132.9, FL + 4.7), Vector3.new(h.X + 0.5, h.Y - 0.5, h.Z - 0.3), 0.18, u, T), 42
end)
shot(3, "s3 this bike", function(t, u, d, T)             -- FULL: from the door side, the whole red bike
  scene(T); return push(Wp(-15.4, 138.2, FL + 3.2), Wp(-24.0, 137.35, FL + 2.6), 0.12, u, T), 50
end)
shot(4, "s4 clink", function(t, u, d, T)                 -- INSERT: down into the jar, TOBY on the label
  scene(T); return push(Wp(-24.6, 131.7, FL + 6.5), Vector3.new(SLOT.X, SLOT.Y - 0.6, SLOT.Z), 0.25, u, T, 0.2), 34
end)
shot(5, "s5 don't remember", function(t, u, d, T)        -- CLOSE: near front
  local b = scene(T); solve(b); local h = Wp(BX, BZ, STEP + 4.5 * b:GetScale())
  local dir = V(-math.cos(rad(175)), 0.02, math.sin(rad(175)))
  return push(h + dir * 5.3, h + V(0, 0.28, 0), 0.12, u, T, 0.45), 32
end)

---------------------------------------------------------------- driver (recorder: count / frame / finish; overlap_check: ACTORS / PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4) + 0) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local KEY = 0.8                                          -- the face key's strength
function M.frame(i)
  if P:GetAttribute("MS_V") ~= VER then P:ClearAllChildren(); P:SetAttribute("MS_V", VER) end
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.prep = solve
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("shop")
  if not loaded then preFaces(); loaded = true end
  local T = i / FPS; local s = S[shotAt(T)]; local t = T - s.t0
  local ff = P:FindFirstChild("FlatFloor"); if ff then ff.Position = V(0, -900, 0) end
  table.clear(used); for _, r in A:GetChildren() do park(r) end
  flat(s.name:find("^s1 ") ~= nil)
  local cf, vf = s.fn(t, t / s.d, s.d, T)
  for r in used do if r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  do -- soft key at 3/4 from above on the boy's face in his close shots (s2, s5): his dark hair keeps its strands
    local k = P:FindFirstChild("FaceKey")
    if not k then k = mk("FaceKey", 0.1, 16); k.Transparency = 1; k.PointLight.Color = Color3.fromRGB(255, 238, 214); k.PointLight.Shadows = false end
    local on = s.name:find("^s[25] ") ~= nil
    k.Position = (cf * CFrame.new(-2.4, 2.6, -0.5)).Position; k.PointLight.Enabled = on; k.PointLight.Brightness = KEY
  end
  cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16)); M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=shop", i, s.name:match("^%S+"))
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed; JAR:PivotTo(JP0); flat(false)
  for _, r in A:GetChildren() do park(r) end; P:ClearAllChildren(); BIKE = nil
end
return M
