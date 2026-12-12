-- Name Bell: every shot as a pure function of time (same frame driver as projects/sky-drill/studio/Shots.lua).
-- frame(i) poses the world for global frame i (30 fps) and sets the camera; studio_vrec.py records it.
-- Built from Sky Drill's Shots.lua: rig helpers and camera maths copied unchanged; sets, cast and shots are name-bell's.
-- Shot starts are word starts (NBWords, from words.json), so cuts land on the words.
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.NBMoods:Clone())
local WT = require(SS.NBWords:Clone())
local Lighting = game:GetService("Lighting")
local FPS = 30
local M = {}
local cam = workspace.CurrentCamera
local A, P -- workspace.Actors, workspace.ShotProps
local used = {}

local function clamp(u) return math.clamp(u, 0, 1) end
local function ease(u) u = clamp(u); return 1 - (1 - u) ^ 3 end
local function ease5(u) u = clamp(u); return 1 - (1 - u) ^ 5 end
local function smooth(u) u = clamp(u); return u * u * (3 - 2 * u) end
local function lerp(a, b, u) return a + (b - a) * u end
local function hash(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end
local V = Vector3.new
local rad = math.rad

-- ground under (x, z), searching down from y0 (sets differ: caves need a start below the ceiling)
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
local CUR_Y0, CUR_FLOOR = 12, nil
local function ground(x, z, y0)
  if not y0 and CUR_FLOOR then return CUR_FLOOR end -- flat cave floors: no ray, so props and roofs can't lift anyone
  rp.FilterDescendantsInstances = { A, P }
  local r = workspace:Raycast(V(x, y0 or CUR_Y0, z), V(0, -80, 0), rp)
  return r and r.Position.Y or (y0 or CUR_Y0) - 10
end

---------------------------------------------------------------- rigs
local function rig(name) return A:FindFirstChild(name) end
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function rest(m)
  local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end; return c
end
local function resetJoints(r)
  for _, m in r:GetDescendants() do if m:IsA("Motor6D") and m:GetAttribute("RestC0") then m.C0 = m:GetAttribute("RestC0") end end
end
-- stand a rig with its feet on the ground at (x, z) looking at (tx, tz)
local function put(r, x, z, tx, tz, opt)
  opt = opt or {}
  local s = r:GetScale()
  local g = opt.y or ground(x, z, opt.y0)
  local p = V(x, g + 3 * s + (opt.dy or 0), z)
  local look = V(tx, p.Y, tz)
  if (look - p).Magnitude < 0.01 then look = p + V(0, 0, -1) end
  r:PivotTo(CFrame.lookAt(p, look) * (opt.tilt or CFrame.identity))
  used[r] = true
  return p
end
-- walk from a to b (Vector2 x,z) at speed (studs/s, scaled by rig size); returns position
local function walk(r, a, b, t, opt)
  opt = opt or {}
  local s = r:GetScale()
  local sp = (opt.speed or 3.6) * s
  local d = (b - a).Magnitude
  local k = math.min(sp * math.max(t, 0), d)
  local p = a + (b - a).Unit * k
  local at = opt.lookAt or (b + (b - a).Unit)
  put(r, p.X, p.Y, at.X, at.Y, opt)
  if k < d then R.clip(r, opt.clip or (opt.run and "run_in_place" or "walk_in_place"), t + hash(r.Name)) else R.clip(r, opt.after or "breathing_idle", t) end
  return p
end
local function clip(r, name, t, ph) R.clip(r, name, t + (ph or hash(r.Name) * 5)) end
-- arm: up = raise forward (deg, 0 hanging, 90 forward, 180 straight up); out = swing sideways (deg)
local function arm(r, side, up, out)
  local m = joint(r, side == "R" and "Right Shoulder" or "Left Shoulder")
  local sg = side == "R" and 1 or -1
  m.C0 = rest(m) * CFrame.Angles(0, 0, rad(up) * sg) * CFrame.Angles(-rad(out or 0) * sg, 0, 0)
  m.Transform = CFrame.identity
end
-- bend: lean the whole upper body forward (deg) / turn (deg); head: nod (deg, + = look up) / turn
local function bend(r, fwd, turn)
  local m = joint(r, "RootJoint"); m.C0 = rest(m) * CFrame.Angles(-rad(fwd or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity
end
local function head(r, up, turn)
  local m = joint(r, "Neck"); m.C0 = rest(m) * CFrame.Angles(-rad(up or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity
end
-- Edit mode never moves Part1 when a joint changes: place every part from its joint chain ourselves.
local jointCache = setmetatable({}, { __mode = "k" })
local function solve(r)
  local root = r:FindFirstChild("HumanoidRootPart"); if not root then return end
  -- every part anchored: in Edit, writing an unanchored part's CFrame drags its whole assembly, root included
  -- (Riko's unanchored drill pendant swung him backwards or tilted him 39 deg in v1)
  if not r:GetAttribute("AllAnchored") then
    for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
    r:SetAttribute("AllAnchored", true)
  end
  local js = nil -- no cache: SetRigs.clip swaps the joint instances between frames
  if not js then
    js = {}
    for _, j in r:GetDescendants() do
      if not (j:IsA("JointInstance") or j:IsA("WeldConstraint")) or not (j.Part0 and j.Part1) then continue end
      -- cloned accessories can keep welds to another rig's parts: only joints inside this rig
      if not (j.Part0:IsDescendantOf(r) and j.Part1:IsDescendantOf(r)) then continue end
      if j:IsA("JointInstance") then js[#js + 1] = j
      elseif j:IsA("WeldConstraint") and j.Part0 and j.Part1 then
        js[#js + 1] = j
      end
    end
    jointCache[r] = js
  end
  -- a WeldConstraint's offset is read fresh before anything moves: writing a part's CFrame drags its whole assembly
  -- in Edit, so a stale cached offset made the engine swing the (anchored) root around (Riko faced backwards in v1)
  local wo = {}
  for _, j in js do if j:IsA("WeldConstraint") then wo[j] = j.Part0.CFrame:ToObjectSpace(j.Part1.CFrame) end end
  local done = { [root] = true }
  local changed = true
  while changed do
    changed = false
    for _, j in js do
      local a, b = j.Part0, j.Part1
      local off
      if j:IsA("WeldConstraint") then off = wo[j]
      else off = j.C0 * (j:IsA("Motor6D") and j.Transform or CFrame.identity) * j.C1:Inverse() end
      if done[a] and not done[b] then b.CFrame = a.CFrame * off; done[b] = true; changed = true
      elseif done[b] and not done[a] then a.CFrame = b.CFrame * off:Inverse(); done[a] = true; changed = true end
    end
  end
end
local function H(r) solve(r); return r["Head"].Position end
local function DP(r) solve(r); local a = r:FindFirstChild("CoreDrill"); return a and a.Handle.Position or r.Torso.Position end

-- world CFrame of a limb, computed through the joints (parts may lag a frame in Edit)
local function limbCF(r, part)
  local hrp = r.HumanoidRootPart
  local rj = joint(r, "RootJoint")
  local torso = hrp.CFrame * rj.C0 * rj.Transform * rj.C1:Inverse()
  if part == "Torso" then return torso end
  local n = ({ ["Right Arm"] = "Right Shoulder", ["Left Arm"] = "Left Shoulder", Head = "Neck", ["Right Leg"] = "Right Hip", ["Left Leg"] = "Left Hip" })[part]
  local m = r.Torso[n]
  return torso * m.C0 * m.Transform * m.C1:Inverse()
end
local function hold(r, prop, side, off)
  local s = r:GetScale()
  local cf = limbCF(r, side == "L" and "Left Arm" or "Right Arm") * CFrame.new(0, -1.05 * s, 0) * (off or CFrame.Angles(rad(-90), 0, 0))
  prop:PivotTo(cf); used[prop] = true
end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end

-- QA hint: a rig that walks must change place and leg pose (QA.lua / qa_check.py)
local walk0 = walk
walk = function(r, a, b, t, opt)
  local p = walk0(r, a, b, t, opt)
  if (b - p).Magnitude > 0.05 and t > 0 then r:SetAttribute("QA_Walk", true) end
  return p
end
-- sit on the floor: legs straight forward (hips 90), seat on the floor, so the feet check is skipped on purpose
local function hips(r, a)
  for n, sg in { ["Right Hip"] = 1, ["Left Hip"] = -1 } do local m = joint(r, n); m.C0 = rest(m) * CFrame.Angles(0, 0, rad(a) * sg); m.Transform = CFrame.identity end
end
local bend0 = bend
bend = function(r, fwd, turn)
  bend0(r, fwd, turn)
  if not r:GetAttribute("QA_Air") then
    hips(r, -(fwd or 0))
    -- the hips rise as the torso tips round the root (measured: about 2 studs x (1 - cos)): drop the body to keep the feet down
    r:PivotTo(r:GetPivot() - V(0, 2 * (1 - math.cos(rad(fwd or 0))) * r:GetScale(), 0))
  end
end   -- legs turn back as the torso tips forward: they stay under the body
local function sitAt(r, x, z, tx, tz, t, k)
  k = k or 1   -- 1 sitting .. 0 standing (stand-up in between)
  local s = r:GetScale()
  put(r, x, z, tx, tz, { dy = -1.5 * s * k })
  clip(r, "breathing_idle", t); hips(r, 90 * k)
  if k > 0.02 then r:SetAttribute("QA_Air", true) end
end

-- talking mouths ------------------------------------------------------------
-- TALK: scripts/roblox/mouth_levels.py on the narration (0 shut, 1 mid, 2 wide per frame), one entry per quoted span
local TALK = {
  { 750, "002212212110100022000112211", "Me" },                    -- "Mum, you're flat."
  { 783, "00211022111021101101101101", "Mum" },                    -- "The bell doesn't mind."
  { 1023, "00000221110221211000", "Mum" },                          -- "For the birds,"
  { 1332, "00022112212212212110122111021101002110110110110110000", "Mum" }, -- "The bell only says..."
  { 1751, "110000000001221102211101101101101100001101101221101101101", "Pell" },
  { 2406, "00000000221101101101100110100", "Mayor" },               -- "You did the right thing,"
  { 2453, "00122111000", "Mayor" },                                 -- "Show me."
  { 2908, "000000021101122012212", "Mum" },                         -- "What did you do?"
  { 2960, "110221221122111000", "Mayor" },                          -- "Eleven years,"
  { 2996, "001221122110110221110110110110110110100", "Mayor" },     -- "So this is where my miners went."
  { 3120, "001221102212211022121101221101000122110221101221100000000001221211221211011011220011011011000011", "Mum" },
  { 3225, "00110110221001101101101122110100000", "Mum" },
  { 3265, "0011221221221211012211011011010011011011011011000110110110", "Mum" },
  { 3332, "011012211221102211221110112211101102212", "Mum" },
  { 3670, "011000012211011010012211022110102211022111221101101101101101", "Mayor" },
  { 3750, "01101221221110110221100", "Mayor" },                     -- "Starting with you."
}
-- original face decal id -> { mid, wide } (scripts/roblox/talk_faces.py; same faces as Sky Drill)
local TALKFACE = {
  ["106784400879270"] = { "rbxassetid://129376358356318", "rbxassetid://140648605843826" }, -- Me
  ["14030506"] = { "rbxassetid://114869716046151", "rbxassetid://120614817070680" },         -- Pell
  ["4635943840"] = { "rbxassetid://98421869484325", "rbxassetid://86442755543587" },         -- Tam
  ["629933140"] = { "rbxassetid://115331853188825", "rbxassetid://80732625145625" },         -- Mum
  ["150070305"] = { "rbxassetid://130571173963549", "rbxassetid://87570311728216" },         -- Mayor
  ["209715003"] = { "rbxassetid://124736181217212", "rbxassetid://71994962818726" },         -- guards
}
local EMOFACE = {
  ["629933140"] = { worried = { [1] = "rbxassetid://90865500692994", [2] = "rbxassetid://97185580807302" } },   -- Mum: talk_faces.py frown style
  ["106784400879270"] = {
    angry = { [0] = "rbxassetid://107000160899895", "rbxassetid://99268887600753", "rbxassetid://137618460317307" },
    scared = { [0] = "rbxassetid://114090384636853", "rbxassetid://114090384636853", "rbxassetid://106148593261634" },
  },
}
local SC, AN, WO = { Me = "scared" }, { Me = "angry" }, { Me = "scared", Mum = "worried" }
-- shot code -> rig -> emotion: the list, the betrayal, the confrontation (scared); taking the ropes (angry)
local EMO = { B17 = SC, D4 = SC, D5 = SC, D9 = SC, D10 = SC, D16 = SC, E1 = SC, E2 = SC, E3 = SC, E8 = SC, E9 = WO, E10 = WO, E11 = WO, E12 = WO, E13 = WO, E14 = WO, E15 = WO, F1 = WO, F2 = WO, F3 = WO, F4 = WO, F5 = WO, F6 = WO, F7 = WO, F8 = WO, G1 = WO, G2 = WO, G8 = AN, G9 = AN, G12 = AN, E14b = SC, E15b = WO, G4b = SC }
local CUR_EMO = {}
local talkers = {}
local function faceLevel(r, lv)
  local d = r.Head:FindFirstChildOfClass("Decal"); if not d then return end
  local base = d:GetAttribute("Face0"); if not base then base = d.Texture; d:SetAttribute("Face0", base) end
  local id = base:match("%d+")
  local e = CUR_EMO[r.Name]; local et = e and EMOFACE[id] and EMOFACE[id][e]
  if et then d.Texture = et[lv] or base; return end
  local t = TALKFACE[id]
  d.Texture = (lv > 0 and t) and t[lv] or base
end
local function mouth(r, lv) faceLevel(r, lv); talkers[r] = true; r:SetAttribute("QA_Talk", true) end
do -- preload so a swapped face shows on the frame it is set
  local ids = {}
  for _, t in TALKFACE do for _, x in t do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end end
  for _, f in EMOFACE do for _, t in f do for _, x in t do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end end end
  pcall(function() game:GetService("ContentProvider"):PreloadAsync(ids) end)
end
local function talkLevel(i, who)
  for _, s in TALK do
    if s[3] == who and i >= s[1] and i < s[1] + #s[2] then return tonumber(s[2]:sub(i - s[1] + 1, i - s[1] + 1)), true end
  end
  return 0, false
end
local function sing(r, T) mouth(r, (math.floor(T * 7.3) % 3 == 0) and 1 or 2) end  -- off-key singing: a loose open-shut
local function laugh(r, t)
  clip(r, "breathing_idle", t)
  local w = math.sin((t + hash(r.Name)) * 2 * math.pi * 4.5)
  bend(r, -12 + 6 * w); head(r, 14 + 6 * w); arm(r, "L", 25 + 6 * w, 10); arm(r, "R", 15, 20)
  mouth(r, w > -0.3 and 2 or 1)
end

---------------------------------------------------------------- props
local function mk(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true; p.CanCollide = false
  p.Color = color; p.Material = mat or Enum.Material.SmoothPlastic; if shape then p.Shape = shape end; p.Parent = parent; return p
end
local function ensureProps()
  P = workspace:FindFirstChild("ShotProps")
  local PROPS_V = 2 -- bump when the prop set changes: an older set is rebuilt
  if P and P:GetAttribute("NB") == PROPS_V then return end
  if P and P:GetAttribute("NB") then P:Destroy() elseif P then P.Name = "SD_ShotProps"; P.Parent = SS end -- Sky Drill's props: kept in ServerStorage
  P = Instance.new("Folder"); P.Name = "ShotProps"; P:SetAttribute("NB", PROPS_V)
  for _, n in { "Key", "List", "Mint" } do SS.NB_Props[n]:Clone().Parent = P end
  local b = Instance.new("Model"); b.Name = "Basket"
  mk(b, "Weave", V(1.0, 1.8, 1.8), CFrame.new(0, -1.3, 0) * CFrame.Angles(0, 0, rad(90)), Color3.fromRGB(170, 128, 70), Enum.Material.Fabric, Enum.PartType.Cylinder)
  mk(b, "Handle", V(0.15, 1.0, 1.5), CFrame.new(0, -0.45, 0), Color3.fromRGB(150, 110, 60), Enum.Material.Wood)
  mk(b, "Cloth", V(0.12, 1.5, 1.5), CFrame.new(0, -0.82, 0) * CFrame.Angles(0, 0, rad(90)), Color3.fromRGB(214, 200, 170), Enum.Material.Fabric, Enum.PartType.Cylinder)
  for k = 1, 3 do mk(b, "Loaf" .. k, V(0.9, 0.5, 0.5), CFrame.new(-0.35 + k * 0.2, -0.62, -0.3 + k * 0.15), Color3.fromRGB(196, 140, 72), nil, Enum.PartType.Ball) end
  b.WorldPivot = CFrame.new(); b.Parent = P
  local fill = mk(P, "Fill", V(0.2, 0.2, 0.2), CFrame.new(), Color3.new(1, 1, 1)); fill.Transparency = 1; fill.CastShadow = false
  local fl = Instance.new("PointLight"); fl.Color = Color3.fromRGB(255, 228, 196); fl.Range = 16; fl.Shadows = false; fl.Parent = fill
  for _, x in P.Key:GetDescendants() do if x:IsA("BasePart") then x.Color = Color3.fromRGB(206, 168, 84); x.Material = Enum.Material.SmoothPlastic end end
  P.Key:ScaleTo(1.5)
  for k = 1, 8 do mk(P, "Loaf" .. k, V(0.7, 0.42, 0.42), CFrame.new(), Color3.fromRGB(196, 140, 72), nil, Enum.PartType.Ball) end
  P.Parent = workspace
end

local KIDS = { "K1", "K2", "K3", "K4", "Tam", "K5", "K6", "K7", "K8", "K9", "K10", "K11" }
local function ensureActors()
  A = workspace:FindFirstChild("Actors")
  if A and A:GetAttribute("NB") then return end
  if A then A.Name = "SD_Actors"; A.Parent = SS end -- Sky Drill's cast: kept in ServerStorage
  A = Instance.new("Folder"); A.Name = "Actors"; A:SetAttribute("NB", true)
  for _, r in SS.NB_Cast:GetChildren() do r:Clone().Parent = A end
  -- town kids for the ringing-day front row (the hidden kids must not be seen in town): townsfolk at kid size
  for k, src in { "T7", "T8", "T9", "T10" } do
    local c = SS.NB_Cast[src]:Clone(); c.Name = "TK" .. k; c:ScaleTo(c:GetScale() * 0.74); c.Parent = A
  end
  for _, r in A:GetChildren() do
    for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end
    for _, m in r:GetDescendants() do if m:IsA("Motor6D") then rest(m) end end
  end
  A.Parent = workspace
end

---------------------------------------------------------------- camera
local CAMSTATE
local function look(p, l, roll) return CFrame.lookAt(p, l) * CFrame.Angles(0, 0, rad(roll or 0)) end
-- dolly: camera p0->p1, aim l0->l1, eased; returns CFrame
local function dolly(p0, p1, l0, l1, u, e, roll0, roll1)
  local k = (e or ease)(u)
  return look(lerp(p0, p1, k), lerp(l0, l1, k), lerp(roll0 or 0, roll1 or roll0 or 0, k))
end
-- orbit around a centre: angle a0->a1 (deg), radius r0->r1, height h0->h1
local function orbit(c, a0, a1, r0, r1, h0, h1, u, aimY, roll, e)
  local k = (e or ease)(u)
  local a = rad(lerp(a0, a1, k)); local r = lerp(r0, r1, k)
  local p = c + V(math.sin(a) * r, lerp(h0, h1, k), math.cos(a) * r)
  return look(p, c + V(0, aimY or 0, 0), roll)
end
-- camera placed from a subject's own facing: yaw (deg, + = to its left), distance, height over the aim point
local function sub(r, yaw, dist, dh, aimDy)
  local cf = r.HumanoidRootPart.CFrame
  local dir = (cf * CFrame.Angles(0, rad(yaw or 0), 0)).LookVector
  local tgt = cf.Position + V(0, (aimDy or 1.5) * r:GetScale(), 0)
  return tgt + dir * dist + V(0, dh or 0, 0), tgt
end
-- push from distance d0 to d1 around a subject, orbiting yaw0 -> yaw1
local function subPush(r, u, yaw0, yaw1, d0, d1, dh0, dh1, aimDy, roll0, roll1, e)
  local k = (e or ease)(u)
  local p, tg = sub(r, lerp(yaw0, yaw1, k), lerp(d0, d1, k), lerp(dh0, dh1, k), aimDy)
  return look(p, tg, lerp(roll0 or 0, roll1 or roll0 or 0, k)), lerp(d0, d1, k)
end
local function handheld(cf, T, amp)
  amp = amp or 0.18
  return cf * CFrame.Angles(rad(math.noise(T * 0.7, 11) * amp), rad(math.noise(T * 0.7, 23) * amp), rad(math.noise(T * 0.5, 37) * amp * 0.6))
end
local function shake(cf, T, amp)
  if amp <= 0 then return cf end
  return cf * CFrame.Angles(rad(math.noise(T * 18, 3) * amp), rad(math.noise(T * 18, 5) * amp), rad(math.noise(T * 18, 7) * amp * 0.5))
end

---------------------------------------------------------------- sets
-- mood: NBMoods; y0: ground ray start; floor: flat floor (no ray); clip=false: never move the camera out of walls
local SETS = {
  square = { mood = "morning", y0 = 12 }, dawn = { mood = "dawn", y0 = 12 }, night = { mood = "night", y0 = 12, exp = 0.6, fill = 0.7 },
  home = { mood = "home", y0 = 8, floor = 0, fill = 0.6, exp = 0.4 },
  stairs = { mood = "stairs", y0 = 60, clip = false, fill = 0.5, exp = 0.4 },
  belfry = { mood = "belfry", y0 = 52, clip = false, fill = 0.4, exp = 0.3 }, belfryDay = { mood = "morning", y0 = 52, clip = false },
  belfryDawn = { mood = "dawn", y0 = 52, clip = false },
}
local curSet
local function useSet(name)
  if curSet == name then return end
  curSet = name
  Moods.apply(SETS[name].mood)
  -- Sky Drill's richer light: less flat ambient so lamps and sun shape faces, soft shadows, bloom on lanterns, near-neutral colour
  local L = Lighting
  local function dim(c, k) return Color3.new(c.R * k, c.G * k, c.B * k) end
  L.Ambient = dim(L.Ambient, 0.55); L.OutdoorAmbient = dim(L.OutdoorAmbient, 0.7)
  L.EnvironmentDiffuseScale = 1; L.EnvironmentSpecularScale = 1; L.GlobalShadows = true; L.ShadowSoftness = 0.12
  local bl = L:FindFirstChildOfClass("BloomEffect"); if bl then bl.Enabled = true; bl.Intensity = 0.3; bl.Threshold = 1.6; bl.Size = 24 end
  local cc = L:FindFirstChildOfClass("ColorCorrectionEffect")
  if cc then cc.TintColor = cc.TintColor:Lerp(Color3.new(1, 1, 1), 0.7); cc.Saturation = math.min(cc.Saturation, 0) end
end

-- places (square origin x 6000; tower centre (6000, -36); belfry floor 48.7; home origin x 6300)
local SQ = workspace.NB_Square
local BEL, ROPES, DOOR = SQ.Belfry.BigBell, SQ.Belfry.Ropes, SQ.Tower.Door
local FY = 48.7
local function v2(x, z) return Vector2.new(x, z) end
local function sq(x, z) return Vector2.new(6000 + x, z) end
local function hm(x, z) return Vector2.new(6300 + x, z) end
local function pol(th, r) return Vector2.new(6000 + r * math.cos(rad(th)), -36 + r * math.sin(rad(th))) end
local function p3(v, y) return V(v.X, y, v.Y) end
local function at(r, v, tv, opt) return put(r, v.X, v.Y, tv.X, tv.Y, opt) end
local CEN = v2(6000, -36)
local function RT(k) return (k - 0.5) * 30 end -- rope k's angle (the ropes hang in a ring of 12 at radius 5.4)

-- the bell swings about its headstock; ropes slide down when pulled; the door turns on its hinge (all from base pivots)
local function bell(a) BEL:PivotTo(R.base(BEL) * CFrame.Angles(rad(a), 0, 0)) end
local function rope(k, d) local m = ROPES["Rope" .. k]; m:PivotTo(R.base(m) * CFrame.new(0, -d, 0)) end
local function door(k) DOOR:PivotTo(R.base(DOOR) * CFrame.Angles(0, rad(100 * clamp(k)), 0)) end
local function resetSet() bell(0); for k = 1, 12 do rope(k, 0) end; door(0) end
local PER = 1.4
local function pullD(t) return 0.7 * (0.5 - 0.5 * math.cos(2 * math.pi * t / PER)) end
local function swing(t, amp) bell((amp or 16) * math.sin(2 * math.pi * t / PER)) end
-- a ringer at rope k: stands facing the ring, both hands on the sally, arms follow the rope down
local function ringer(r, k, t, opt)
  opt = opt or {}
  local adult = r:GetScale() > 0.9
  local rr = opt.r or (adult and 7.3 or 6.0)
  at(r, pol(RT(k), rr), CEN)
  clip(r, "breathing_idle", t)
  local d = opt.still and 0 or pullD(t)
  local up = (adult and 98 or 148) - (adult and 30 or 40) * d / 0.7
  arm(r, "R", up, 6); arm(r, "L", up, 6); bend(r, 6 + 10 * d / 0.7); head(r, 12)
  if not opt.norope then rope(k, d) end
end
local function stand(r, v, tv, t, c, ph) at(r, v, tv); clip(r, c or "breathing_idle", t, ph) end

-- the spiral stair: step s at angle s/16 turns, radius 4.45, top at 0.75*(s+1); walkers climb anticlockwise from above
local function stairPt(s, rr)
  local a = s / 16 * 2 * math.pi
  return V(6000 + rr * math.cos(a), 0.75 * (math.floor(s) + 1), -36 + rr * math.sin(a)), a
end
local function climb(r, s, t, rate)
  local p, a = stairPt(s, 4.45)
  put(r, p.X, p.Z, p.X - math.sin(a), p.Z + math.cos(a), { y = p.Y + 0.2 })   -- walk_in_place swings the front foot into the next step: ride a little high
  R.clip(r, "walk_in_place", t * (rate or 1) + hash(r.Name)); r:SetAttribute("QA_Walk", true)
  return p
end
-- camera on the stair: a few steps ahead of s, near the outer wall, above the step
local function stairCam(s, ahead, rr, up) local p = stairPt(s + ahead, rr or 6.4); return p + V(0, up or 2.6, 0) end

-- the square on ringing day ---------------------------------------------------
local CROWD = { { "T1", -8, -9.6 }, { "T2", -4, -9.9 }, { "T3", 0, -9.4 }, { "T4", 4, -9.7 }, { "T5", 8.4, -9.5 },
  { "T6", -6, -6.2 }, { "T7", -2, -6 }, { "T8", 2, -6.3 }, { "T9", 6, -6.1 }, { "T10", 10.2, -6.4 } }
local FRONT = { { "Me", 1.5, -13.5 }, { "TK1", -1.6, -13.6 }, { "TK2", 4.6, -13.4 }, { "TK3", -4.6, -13.7 }, { "TK4", 7.6, -13.5 } }
local function crowd(t, o)
  o = o or {}; local skip = o.skip or {}
  for _, c in CROWD do
    local r = rig(c[1])
    if not skip[c[1]] then
      local j = hash(c[1])
      at(r, sq(c[2] + j * 0.8 - 0.4, c[3]), sq(c[2] * 0.4, -36))
      clip(r, o.clip or (j > 0.6 and "looking_around" or "breathing_idle"), t)
      if o.up then head(r, 20 + j * 8) end
      if o.clap then local w = math.abs(math.sin((t + j) * 2 * math.pi * 2.2)); arm(r, "R", 72, 10 + 14 * w); arm(r, "L", 72, 10 + 14 * w) end
      if o.away then head(r, -8, (j > 0.5 and 1 or -1) * 65) end
    end
  end
end
local function front(t, o)
  o = o or {}; local skip = o.skip or {}
  for _, c in FRONT do if not skip[c[1]] then
    local r = rig(c[1]); at(r, sq(c[2], c[3]), sq(c[2], -36)); clip(r, "breathing_idle", t)
    if o.up then head(r, 18) end
  end end
end
local function mayorStage(t, o)
  o = o or {}
  local m = rig("Mayor"); at(m, o.at or sq(3, -21.8), o.to or sq(3, 0)); clip(m, o.clip or "breathing_idle", t)
  if not o.noguards then
    stand(rig("Guard1"), sq(-9, -22.5), sq(-9, 0), t); stand(rig("Guard2"), sq(9.5, -22.5), sq(9.5, 0), t)
  end
  return m
end
local function pell(t, c) local r = rig("Pell"); at(r, sq(12, -9), sq(4, -36)); clip(r, c or "breathing_idle", t); return r end
local function ringDay(t, o)
  o = o or {}
  crowd(t, o); front(t, { skip = o.frontSkip, up = o.up })
  if not o.nomayor then mayorStage(t, o.mayor) end
  if not o.nopell then pell(t) end
  if o.ring then swing(t, 14) end
end

-- the belfry ------------------------------------------------------------------
local function kidsSit(t, skip)
  skip = skip or {}
  for j, n in KIDS do
    if not skip[n] then
      local r = rig(n); local p = pol(105 + (j - 1) * 14, 6.5)
      sitAt(r, p.X, p.Y, 6000, -36, t)
      if j % 3 ~= 0 then   -- eating: loaf to the mouth and down
        local w = 0.5 + 0.5 * math.sin((t + j * 0.37) * 2 * math.pi * 0.55)
        arm(r, "R", lerp(40, 125, w), 18); head(r, lerp(-8, 6, w))
        local loaf = P:FindFirstChild("Loaf" .. ((j % 8) + 1)); if loaf then hold(r, loaf, "R", CFrame.new(0, 0.1, 0)) end
      else head(r, -6) end
    end
  end
end
-- the confrontation marks (night): Mum and Tam by the bell, me at the stair head, the mayor behind me
local MUMP, TAMP, MEP, MAYP = pol(200, 4.8), pol(163, 5.3), pol(30, 4.4), pol(10, 7.0)
local KIDROPE = { K1 = 1, K2 = 2, K3 = 4, K4 = 5, Tam = 6, K5 = 7, K6 = 8, K7 = 9, K8 = 10, K9 = 11, K10 = 4, K11 = 9 }
local function kidsRing(t, o)
  o = o or {}
  for _, n in KIDS do
    local k = KIDROPE[n]; local second = (n == "K10" or n == "K11")
    if not (o.skip and o.skip[n]) then ringer(rig(n), k, t + (o.ph or 0), { r = second and 6.9 or 6.0, still = o.still, norope = second }) end
  end
end

---------------------------------------------------------------- shots
-- each: { start seconds, code + name, set, fn(t, u, d, T) -> camera CFrame, vertical fov, focus distance, opts }
local S = {}
local function shot(w, name, set, fn) S[#S + 1] = { t0 = w == 0 and 0 or WT[w + 1] - 0.12, name = name, set = set, fn = fn } end
-- subject shots: returns camera, fov, focus, and asks the driver to pull the lens out of any wall it lands in
-- v2 (zaiyh, 2026-12-12): Old Souls frames people waist-up with their hands in view, from about eye level; v1's
-- close-ups filled the frame with a face from under the chin. close() now frames a medium unless the shot is in TIGHT.
local CUR = ""
local TIGHT = { D9 = true, E8 = true, G13 = true, G15 = true, H8 = true }
-- clear line (v2): a face shot whose lens sees a rope, a wall or another head before the face swings round the
-- subject to the first angle where rays both ways (lens <-> face, lens <-> chest) are clear. Chosen once per shot.
local CLEAR = {}
local PICK = { A11 = 0, A2 = 0, A3 = 0, A8 = 0, A9 = 0, B1 = 0, B14 = 0, B15 = 0, B16 = 0, B19 = 45, B2 = 0, B20 = 45, B21 = 45, B3 = 0, B8 = -30, C11 = 0, C2 = -15, C3 = 0, C5 = 0, C7 = 15, C8 = 0, D1 = 45, D10 = -30, D11 = 0, D13 = 15, D14 = -15, D15 = 15, D16 = 45, D3 = 0, D4 = 15, D5 = 15, D9 = 0, E10 = 0, E12 = 0, E13 = 0, E14 = -15, E14b = 0, E15 = 0, E6 = 0, E7 = 0, E8 = 0, F1 = 0, F2 = 0, F3 = 0, F4 = 0, F5 = 0, F7 = 0, F8 = 0, G1 = -30, G10 = 0, G12 = 0, G14b = 0, G15 = -60, G16 = -30, G17 = -30, G18 = -45, G2 = -45, G3 = 0, G4 = 0, G4b = 0, G6 = -45, G7 = 0, G8 = 0, H3 = 15, H7 = -15, H8 = -45 }   -- filled by scripts/roblox/solve_angles.py
local function blocked(a, b, r, own)
  local ex = { workspace.CurrentCamera }
  if own then   -- the face check: the subject's own arms DO block (a hand on the rope over the face)
    table.insert(ex, r.Head); table.insert(ex, r.Torso)
    for _, x in r:GetChildren() do if x:IsA("Accessory") then table.insert(ex, x) end end
  else table.insert(ex, r) end
  for _ = 1, 8 do
    local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.FilterDescendantsInstances = ex
    local hit = workspace:Raycast(a, b - a, rp)
    if not hit then return false end
    if hit.Instance.Transparency < 0.6 then return true end
    table.insert(ex, hit.Instance)
  end
  return true
end
local function clearAt(r, yaw, d, dh, aim, fov)
  local p, tg = sub(r, yaw, d, dh, aim); local h = H(r); local c = r.Torso.Position
  -- the frame as the lens sees it (9:16): a 4x4 grid over the middle; anything nearer than the subject on more
  -- than one point (a kid's hair beside the lens, a rope) blocks the shot
  local look = CFrame.lookAt(p, tg); local ty = math.tan(rad((fov or 50) / 2)); local tx = ty * 9 / 16
  local near = (h - p).Magnitude - 1.2; local bad = 0
  for _, gx in { -0.55, -0.18, 0.18, 0.55 } do for _, gy in { -0.6, -0.2, 0.2, 0.6 } do
    local dir = look:VectorToWorldSpace(V(gx * tx, gy * ty, -1)).Unit
    local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.FilterDescendantsInstances = { r, workspace.CurrentCamera }
    local hit = workspace:Raycast(p, dir * near, rp)
    if hit and hit.Instance.Transparency < 0.6 then bad += 1 end
  end end
  if blocked(p, c, r) or blocked(c, p, r) then bad += 4 end
  if blocked(h, p, r, true) then bad += 6 end
  -- a ring round the face, about a head's width out: hair or a rope just beside the line still fills a close frame
  local cf = CFrame.lookAt(p, h); local s = r:GetScale()
  for _, o in { V(0, 0, 0), V(-0.9, 0, 0), V(0.9, 0, 0), V(0, 0.8, 0), V(0, -0.7, 0), V(-0.7, 0.6, 0), V(0.7, 0.6, 0) } do
    if blocked(p, h + cf:VectorToWorldSpace(o * s), r, true) then bad += 2 end
  end
  -- the face must point at the lens (the head's own facing, so a turned head counts): a back of a head is not a face shot
  local fd = r.Head.CFrame.LookVector; local to = (p - h).Unit
  local dot = fd.X * to.X + fd.Z * to.Z
  if dot < 0.3 then bad += 20 + (0.3 - dot) * 20 end
  return bad   -- 0 = clean; the search takes the lowest
end
local function close(r, u, y0, y1, d0, d1, dh, aim, e, roll, fov)
  if not TIGHT[CUR] then d0, d1 = d0 * 1.7, d1 * 1.7; aim = (aim or 1.5) - 0.7; dh = math.max(dh or 0, 0.1) end   -- eye level: a higher lens hid eyes under bangs
  local key = CUR .. r.Name
  local pick = (M.FORCE and M.FORCE[CUR]) or PICK[CUR]   -- PICK: angles the offline solver measured on the real camera
  if pick then CLEAR[key] = pick; CLEAR[key .. "k"] = 1 end
  if CLEAR[key] == nil then
    CLEAR[key] = 0
    for _, a in workspace.Actors:GetChildren() do if a:FindFirstChild("HumanoidRootPart") then solve(a) end end   -- limbs and hair sit where the last frame left them until solved
    local ym, dm = (y0 + y1) / 2, math.max(d0, d1)
    local best, bk = math.huge, 1
    for _, k in { 1 } do   -- distance as planned: a nearer lens is what made faces giant
      for _, off in { 0, 10, -10, 20, -20, 32, -32, 45, -45, 60, -60, 80, -80, 100, -100, 130, -130, 160, -160, 180 } do
        local b = clearAt(r, ym + off, dm * k, dh, aim or 1.5, fov) + math.abs(off) / 200 + (1 - k)
        if b < best then best, CLEAR[key], bk = b, off, k end
      end
      if best < 1 then break end
    end
    CLEAR[key .. "k"] = bk
  end
  y0, y1 = y0 + CLEAR[key], y1 + CLEAR[key]; d0, d1 = d0 * CLEAR[key .. "k"], d1 * CLEAR[key .. "k"]
  local cf, f = subPush(r, u, y0, y1, d0, d1, dh, dh, aim or 1.5, roll or 0, roll or 0, e); return cf, fov or 50, f, { clipfix = true } end
-- over a's shoulder at b (9:16 is narrow: two people go one behind the other, never side by side)
local function ots(a, b, u, side, fov)
  local h = H(a); local cf = a.HumanoidRootPart.CFrame; local sc = a:GetScale(); local tg = H(b)
  local p0 = h - cf.LookVector * 2.4 * sc + cf.RightVector * (side or 1) * 1.0 * sc + V(0, 0.35 * sc, 0)
  local p1 = h - cf.LookVector * 2.0 * sc + cf.RightVector * (side or 1) * 0.9 * sc + V(0, 0.3 * sc, 0)
  return dolly(p0, p1, tg, tg, u), fov or 52, (tg - h).Magnitude, { clipfix = true }
end

-- 1. HOOK: the bell names you ---------------------------------------------------------------
shot(0, "A1 the bell picks your name", "square", function(t, u, d, T)
  swing(T, 14); ringDay(t, { up = true })
  return dolly(V(6004.5, 57.4, -23.5), V(6006.5, 55.2, -15.5), V(6000, 59.6, -36), V(6000, 58.2, -36), u, ease, -3, 0), 52, 14
end)
shot(8, "A2 not the one your parents gave you", "square", function(t, u, d, T)
  swing(T, 10); crowd(t); mayorStage(t, { at = sq(5, -22), noguards = true })
  local k = rig("TK1"); stand(k, sq(-0.5, -19), sq(-0.5, 0), t)
  for _, p in { { "T1", -2, 1 }, { "T2", 1.2, -1 } } do
    local r = rig(p[1]); stand(r, sq(p[2], -21), sq(p[2], 0), t); arm(r, p[3] > 0 and "R" or "L", 58, 0)
  end
  return close(k, u, 22, 12, 7.2, 5.6, 0.4, 1.3)
end)
shot(15, "A3 your real one", "square", function(t, u, d, T)
  swing(T, 10); crowd(t)
  local k = rig("TK1"); stand(k, sq(-0.5, -19), sq(-0.5, 0), t); head(k, 24)
  for _, p in { { "T1", -2 }, { "T2", 1.2 } } do stand(rig(p[1]), sq(p[2], -21), sq(p[2], 0), t) end
  return close(k, u, -14, -6, 3.3, 2.6, -0.5, 1.6)
end)
shot(18, "A4 tenth birthday at dawn", "dawn", function(t, u, d, T)
  swing(T, 8)
  return dolly(V(6011, 1.6, 30), V(6008.5, 2.6, 21), V(6000, 30, -36), V(6000, 38, -36), u, ease, 2, 0), 62, 60
end)
shot(24, "A5 the big bell rings it out", "belfryDawn", function(t, u, d, T)
  swing(T, 18); ringer(rig("Mum"), 4, T)
  return dolly(V(6005.2, 52.4, -35), V(6004.4, 52.0, -34.5), V(6000, 58.6, -36), V(6000, 58.2, -36), u, ease, -5, -2), 62, 5
end)
shot(33, "A6 your job forever", "square", function(t, u, d, T)
  swing(T, 12); crowd(t, { clap = true }); front(t, { skip = { TK2 = true } })
  local k = rig("TK2"); stand(k, sq(-1.5, -19.5), sq(-1.5, 0), t); head(k, 8)
  local m = mayorStage(t, { at = sq(1.2, -20.2), to = sq(-1.5, -19.5) }); arm(m, "R", 70, -10)
  return dolly(V(5999, 3.8, -3.5), V(5999.3, 4.0, -6.5), V(6000, 5.4, -20), V(6000, 5.6, -20), u), 55, 14
end)
shot(38, "A7 nobody argues with the bell", "square", function(t, u, d, T)
  swing(T, 14); ringDay(t, { up = true })
  return dolly(V(6003, 2.0, 2), V(6002, 2.8, -2.5), V(6000, 50, -36), V(6000, 52, -36), u, ease, 4, 2), 58, 30
end)
shot(43, "A8 not even the mayor", "square", function(t, u, d, T)
  swing(T, 12); crowd(t, { clap = true }); front(t)
  local m = mayorStage(t); head(m, 12); local w = math.abs(math.sin(t * 2 * math.pi * 1.8)); arm(m, "R", 70, 8 + 14 * w); arm(m, "L", 70, 8 + 14 * w)
  return close(m, u, 26, 14, 6, 4.6, -1.3, 1.4)
end)
shot(47, "A9 sometimes it doesn't ring", "square", function(t, u, d, T)
  crowd(t); front(t, { skip = { TK3 = true } })
  local k = rig("TK3"); stand(k, sq(-0.5, -19.5), sq(-0.5, 0), t); head(k, 6, -10 * smooth(u))
  mayorStage(t, { at = sq(6, -21) })
  return close(k, u, 0, 6, 8, 6, 0.8, 1.2)
end)
shot(55, "A10 just silence", "square", function(t, u, d, T)
  crowd(t); front(t, { skip = { TK3 = true } }); mayorStage(t, { at = sq(6, -21) })
  local k = rig("TK3"); stand(k, sq(-0.5, -19.5), sq(-0.5, 0), t)
  return dolly(V(6000.4, 52.6, -26.0), V(6000.2, 52.2, -25.6), V(6000, 2, -17), V(6000, 1.6, -18), u, smooth), 48, 30
end)
shot(57, "A11 those kids are called Silent", "square", function(t, u, d, T)
  crowd(t); mayorStage(t, { at = sq(6, -21) })
  local k = rig("TK3"); stand(k, sq(-0.5, -19.5), sq(-0.5, 0), t, "disappointed"); head(k, -14)
  return close(k, u, -12, -20, 3.6, 3.0, 0, 1.5, nil, -4)
end)
shot(62, "A12 they walk up the tower stairs", "stairs", function(t, u, d, T)
  local s = 6 + 1.6 * t
  local k = rig("TK3"); climb(k, s, t); climb(rig("Guard1"), s - 3.2, t)
  return look(stairCam(s, 3.4, 6.6, 2.4), H(k) + V(0, -0.3, 0)), 62, 5, { noclip = true }
end)
shot(68, "A13 they never come down", "square", function(t, u, d, T)
  door(1 - smooth(u * 1.5)); stand(rig("Guard1"), sq(4.2, -24), sq(4.2, 0), t)
  return dolly(V(6003, 3.4, -12), V(6001.4, 4, -17), V(6000, 4, -27.3), V(6000, 4.2, -27.3), u), 52, 12
end)
shot(73, "A14 nobody knows why", "square", function(t, u, d, T)
  crowd(t, { clip = "nervously_look_around" }); front(t, { skip = { TK3 = true } }); mayorStage(t)
  return dolly(V(6020, 14, 16), V(6016, 12, 12), V(6000, 4, -10), V(6000, 4, -12), u), 60, 30
end)

-- 2. SETUP: Mum is the bell keeper -----------------------------------------------------------
shot(76, "B1 my ringing was on Friday", "square", function(t, u, d, T)
  local me = rig("Me"); stand(me, sq(2, 20.6), sq(2, 40), t)
  walk(rig("T5"), sq(-14, 30), sq(14, 30), t + 1, { speed = 3 }); walk(rig("T6"), sq(16, 34), sq(-16, 34), t, { speed = 3.2 })
  stand(rig("T9"), sq(-6, 24), sq(-4, 25), t, "talking_general"); stand(rig("T8"), sq(-4, 25), sq(-6, 24), t, "head_nod_yes")
  return close(me, u, 20, 8, 6, 4.4, 0, 1.2)
end)
shot(81, "B2 I wasn't scared", "square", function(t, u, d, T)
  local me = rig("Me"); stand(me, sq(2, 20.6), sq(2, 40), t); local s = smooth(t / 0.5) * (1 - smooth((t - 1.2) / 0.4))
  arm(me, "R", 20, 30 * s); arm(me, "L", 20, 30 * s); head(me, 6 * s)
  walk(rig("T5"), sq(-14, 30), sq(14, 30), t + 3, { speed = 3 })
  return close(me, u, -15, -5, 3.4, 2.8, -0.2, 1.5)
end)
shot(85, "B3 my mum is the bell keeper", "square", function(t, u, d, T)
  swing(T, 6)
  local m = rig("Mum"); stand(m, sq(1.5, -23.8), sq(1.5, 0), t); arm(m, "R", 30, 4); hold(m, P.Key, "R")
  return close(m, u, 30, 18, 7, 5, -1.6, 1.4)
end)
shot(92, "B4 she climbs 200 steps", "stairs", function(t, u, d, T)
  local s = 10 + 1.8 * t; local m = rig("Mum"); climb(m, s, t)
  return look(stairCam(s, 3.2, 6.5, 2.0), H(m) + V(0, -0.4, 0)), 62, 5, { noclip = true }
end)
shot(98, "B5 rings the whole town awake", "belfryDay", function(t, u, d, T)
  swing(T, 18); ringer(rig("Mum"), 4, T)
  return dolly(V(6007, 50.6, -20), V(6006, 51.2, -22.5), V(6000, 52, -34), V(6000, 52, -34), u), 56, 14
end)
shot(104, "B6 singing the whole way up, badly", "stairs", function(t, u, d, T)
  local s = 20 + 1.6 * t; local m = rig("Mum"); climb(m, s, t); head(m, 12); sing(m, T)
  climb(rig("Me"), s - 3.4, t)
  return look(stairCam(s, 2.6, 6.2, 1.6), H(m)), 58, 3.5, { noclip = true }
end)
shot(110, "B7 Mum you're flat", "stairs", function(t, u, d, T)
  local s = 26 + 1.2 * t; climb(rig("Mum"), s, t); local me = rig("Me"); climb(me, s - 3, t); head(me, 18)
  return look(stairCam(s - 3, 1.7, 6.6, 1.1), H(me)), 54, 2.6, { noclip = true }
end)
shot(113, "B8 the bell doesn't mind", "belfryDay", function(t, u, d, T)
  local me = rig("Me"); stand(me, pol(40, 6.6), pol(20, 7.4), t)
  local m = rig("Mum"); at(m, pol(20, 7.4), pol(40, 6.6)); clip(m, "talking_general", t)
  return close(m, u, -20, -12, 3.4, 3.0, 0.2, 1.3)
end)
shot(117, "B9 she taught me every rope", "belfryDay", function(t, u, d, T)
  local me = rig("Me"); ringer(me, 2, t, { r = 6.4, still = true }); arm(me, "L", 20, 0)
  local m = rig("Mum"); at(m, pol(20, 7.4), pol(30, 5.4)); clip(m, "talking_general", t); arm(m, "R", 105, 0)
  return close(m, u, -40, -32, 4.4, 3.8, 0.2, 1.3)
end)
for k, w in { 126, 130, 134 } do
  local nm = ({ "Baker", "Guard", "Keeper" })[k]
  shot(w, "B1" .. (k - 1) .. "b which one is " .. nm, "belfryDay", function(t, u, d, T)
    local me = rig("Me"); ringer(me, k, t, { r = 6.3, still = true })
    local m = rig("Mum"); at(m, pol(RT(k) + 22, 7.6), pol(RT(k), 5.4)); clip(m, "breathing_idle", t); arm(m, "R", 100, 0)
    local th = RT(k)
    return close(me, u, -25, -18, 3.4, 3.0, 0.2, 1.3)
  end)
end
shot(138, "B13 bread outside the tower door", "night", function(t, u, d, T)
  local m = rig("Mum"); stand(m, sq(1.8, -23.9), sq(0.4, -36), t); local b = smooth(t / 0.9)
  bend(m, 38 * b); arm(m, "R", 18 + 12 * b, 0)
  P.Basket:PivotTo(CFrame.new(6000.4, 1.4 + 1.8, -25.4)); used[P.Basket] = true
  return dolly(V(5995.0, 6.4, -17.5), V(5995.6, 6.0, -18.4), V(6000.8, 2.8, -25), V(6000.8, 2.6, -25), u), 56, 8
end)
shot(151, "B14 for the birds she says", "night", function(t, u, d, T)
  local m = rig("Mum"); stand(m, sq(1.2, -23.8), sq(1.6, -19.5), t, "talking_general")
  local me = rig("Me"); stand(me, sq(1.6, -19.5), sq(1.2, -23.8), t); head(me, 10)
  P.Basket:PivotTo(CFrame.new(6000.4, 3.2, -25.4)); used[P.Basket] = true
  return close(m, u, 34, 26, 4.8, 3.9, 0.2, 1.5)
end)
shot(156, "B15 only the keeper has a key", "night", function(t, u, d, T)
  local m = rig("Mum"); stand(m, sq(1.6, -25.6), sq(3.6, -20), t); arm(m, "R", 50, 0); hold(m, P.Key, "R")
  return close(m, u, 20, 12, 3.4, 2.9, 0.1, 1.2)
end)
shot(165, "B16 she keeps it in her coat", "home", function(t, u, d, T)
  local m = rig("Mum"); stand(m, hm(-10.3, -0.5), hm(-5, -0.5), t); local s = smooth(t / 0.8)
  arm(m, "R", lerp(70, 20, s), 0)
  if s < 0.95 then hold(m, P.Key, "R") end
  return close(m, u, 24, 16, 4, 3.3, -0.5, 1.2)
end)
shot(171, "B17 my dad was rung Miner", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(8.4, 2.6), hm(11.9, 1.2), t); head(me, 18)
  return dolly(V(6303.4, 4.4, 6.6), V(6304.1, 4.4, 6.0), V(6310.5, 5.2, 1.6), V(6310.5, 5.4, 1.6), u, ease5), 56, 6
end)
shot(176, "B18 down the mountain, never came back", "dawn", function(t, u, d, T)
  for k, n in { "T3", "T4", "T5" } do walk(rig(n), sq(24 + k * 3, -56 - k * 2), sq(8, -220), t + k * 0.3, { speed = 3, dy = -0.12 }) end
  return dolly(V(6040, 5, -44), V(6038, 5.6, -50), V(6006, 26, -250), V(6006, 30, -250), u), 60, 20
end)
shot(191, "B19 how the bell knows our names", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-3, -2.8), hm(-3, 4.4), t, "talking_question_one_hand")
  local m = rig("Mum"); stand(m, hm(-3, 4.4), hm(-3, -2.8), t)
  return close(m, u, 6, 0, 3.4, 3.0, 0.2, 1.3, smooth)
end)
shot(201, "B20 she just smiled", "home", function(t, u, d, T)
  stand(rig("Me"), hm(-3, -2.8), hm(-3, 4.4), t)
  local m = rig("Mum"); stand(m, hm(-3, 4.4), hm(-3, -2.8), t, "thoughtful_head_nod"); faceLevel(m, 1); talkers[m] = true   -- the smile face, held (not speech)
  return close(m, u, 10, 4, 3.4, 3.0, 0.2, 1.3)
end)
shot(204, "B21 the bell only says what the hand tells it", "home", function(t, u, d, T)
  stand(rig("Me"), hm(-3, -2.8), hm(-3, 4.4), t)
  local m = rig("Mum"); stand(m, hm(-3, 4.4), hm(-3, -2.8), t); bend(m, 8)
  return close(m, u, 6, 0, 3.4, 3.0, 0.2, 1.3, smooth)
end)

-- 3. RINGING DAY: the mayor counts -------------------------------------------------------------
shot(213, "C1 the mayor stands at the front", "square", function(t, u, d, T)
  ringDay(t, { mayor = { at = sq(1.5, -17.2) } })
  return dolly(V(6006, 2.6, -8), V(6004.5, 2.8, -10), V(6001.5, 5, -17), V(6001.5, 5, -17), u), 55, 8
end)
shot(222, "C2 slips me a mint", "square", function(t, u, d, T)
  ringDay(t, { mayor = { at = sq(1.5, -18.0) } })
  local m = rig("Mayor"); bend(m, 14); arm(m, "R", 64, 0); hold(m, P.Mint, "R")
  local me = rig("Me"); arm(me, "R", lerp(20, 110, smooth(t / 0.6)), 0); head(me, 16)
  return close(m, u, 62, 54, 5.0, 4.2, -0.9, 1.0)
end)
shot(227, "C3 he counts on his fingers", "square", function(t, u, d, T)
  ringDay(t, { ring = true }); local m = rig("Mayor"); arm(m, "R", 95 + 8 * math.sin(T * 5), 20); head(m, 10)
  return close(m, u, 20, 12, 4.2, 3.4, 0.6, 1.8)
end)
shot(238, "C4 it says nothing, he doesn't clap", "square", function(t, u, d, T)
  ringDay(t, { clap = true })
  return dolly(V(6007.4, 6.4, -24.6), V(6007.0, 6.3, -24.0), V(6002, 3.5, -8), V(6002, 3.5, -8), u), 58, 14
end)
shot(246, "C5 Old Pell doesn't clap either", "square", function(t, u, d, T)
  ringDay(t, { clap = true, skip = { T5 = true, T10 = true } }); local r = rig("Pell"); head(r, -6)
  return close(r, u, 15, 5, 5, 3.8, 0.2, 1.5)
end)
shot(251, "C6 his son Tam rung Silent", "square", function(t, u, d, T)
  ringDay(t, { skip = { T5 = true, T10 = true } }); local r = rig("Pell"); head(r, 26)
  local h = H(r); local back = -r.HumanoidRootPart.CFrame.LookVector
  return dolly(h + back * 3.2 + V(1.2, 0.6, 0), h + back * 2.6 + V(0.9, 0.9, 0), V(6000, 50, -36), V(6000, 52, -36), u), 54, 30
end)
shot(260, "C7 Pell shouts up at the tower", "square", function(t, u, d, T)
  ringDay(t, { skip = { T5 = true, T10 = true } }); local r = pell(t, "yelling"); head(r, 22)
  arm(r, "R", 160 + 14 * math.sin(T * 6), 10)
  return close(r, u, 25, 15, 7, 5.5, -1.5, 1.6)
end)
shot(269, "C8 my boy is up there", "square", function(t, u, d, T)
  ringDay(t, { skip = { T5 = true, T10 = true } }); local r = pell(t, "yelling"); head(r, 18)
  arm(r, "R", 160 + 16 * math.sin(T * 6), 10)
  return close(r, u, -10, -4, 3.2, 2.6, -0.4, 1.8, nil, 3)
end)
shot(278, "C9 the grown ups look away", "square", function(t, u, d, T)
  ringDay(t, { away = true, nomayor = true }); pell(t, "yelling")
  return dolly(V(6008, 6, 0), V(6006, 6, -2), V(6002, 4, -10), V(6002, 4, -10), u), 58, 10
end)
shot(283, "C10 the kids laugh", "square", function(t, u, d, T)
  ringDay(t, { nomayor = true, nopell = true, frontSkip = { TK1 = true, TK2 = true, TK3 = true, TK4 = true } })
  for _, c in FRONT do if c[1] ~= "Me" then local r = rig(c[1]); at(r, sq(c[2], c[3]), sq(10, -9)); laugh(r, t) end end
  return dolly(V(6001, 4, -18.5), V(6001, 3.8, -17.4), V(6000, 3, -13.5), V(6000, 3, -13.5), u), 58, 5
end)
shot(286, "C11 I laughed too", "square", function(t, u, d, T)
  ringDay(t, { nomayor = true, nopell = true }); local me = rig("Me"); at(me, sq(1.5, -13.5), sq(10, -9)); laugh(me, t)
  return close(me, u, 5, -5, 3.2, 2.6, 0, 1.4)
end)

-- 4. THE LIST -------------------------------------------------------------------------------
shot(289, "D1 Mum was out late", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-6, -6), hm(-6, -9), t); head(me, 5)
  return close(me, u, 20, 12, 3.4, 3.0, 0.2, 1.3)
end)
shot(298, "D2 looking for my present in her coat", "home", function(t, u, d, T)
  local me = rig("Me"); local p = walk(me, hm(-4, -4.2), hm(-10.6, -0.4), t, { speed = 3.6, lookAt = hm(-13, -0.4) })
  local h = H(me)
  return look(V(6296.5 - 1.6 * u, 5.4, 5.8 - 1.2 * u), h + V(0, -0.4, 0)), 56, 8
end)
shot(308, "D3 there wasn't a present", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-10.6, -0.4), hm(-6, -0.4), t, "disappointed"); arm(me, "R", 62, 0); arm(me, "L", 62, 0); head(me, -8)   -- facing the room: the empty coat in her hands
  return close(me, u, 20, 12, 3.2, 2.8, 0.2, 1.1)
end)
shot(312, "D4 there was the key", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-10.6, -0.4), hm(-5, -0.4), t); arm(me, "R", 112, -28); head(me, -4); hold(me, P.Key, "R")
  return close(me, u, 15, 8, 3.4, 2.9, 0, 1.0)
end)
shot(316, "D5 and a list", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-10.6, -0.4), hm(-5, -0.4), t); arm(me, "R", 105, -26); arm(me, "L", 108, -26); head(me, -6)
  hold(me, P.List, "L", CFrame.Angles(0, 0, math.pi))
  return close(me, u, -12, -6, 3.6, 3.0, 0, 1.0)
end)
-- the list close up, by the candle: read top to bottom
local LC = V(6294.6, 4.6, 4.2)
local LCAM = LC + V(1.6, 0.1, 1.6)
local function listAt() P.List:PivotTo(CFrame.lookAt(LC - V(0, 1.1, 0), LCAM - V(0, 1.1, 0))); used[P.List] = true end
shot(319, "D6 tomorrow's names in Mum's handwriting", "home", function(t, u, d, T)
  listAt(); return dolly(LCAM + V(0.4, 0.1, 0.4), LCAM, LC + V(0, 0.3, 0), LC + V(0, 0.4, 0), u), 46, 2.3, { exposure = 0.3 }
end)
shot(324, "D7 Miner Miner Miner", "home", function(t, u, d, T)
  listAt(); return dolly(LCAM - V(0.4, 0, 0.4), LCAM - V(0.6, 0.2, 0.6), LC + V(0, 0.45, 0), LC + V(0, -0.15, 0), u, smooth), 34, 1.5, { exposure = 0.3 }
end)
shot(327, "D8 at the very bottom my name", "home", function(t, u, d, T)
  listAt(); return dolly(LCAM - V(0.6, 0.2, 0.6), LCAM - V(0.9, 0.5, 0.9), LC + V(0, -0.8, 0), LC + V(0, -0.95, 0), u, smooth), 34, 1, { exposure = 0.3 }
end)
shot(334, "D9 Silent", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-10.6, -0.4), hm(-5, -0.4), t); arm(me, "L", 70, 0); hold(me, P.List, "L", CFrame.Angles(0, 0, math.pi))
  return close(me, u, 0, 0, 2.6, 1.8, 0, 1.6, ease5)
end)
shot(335, "D10 the bell wasn't picking anything", "home", function(t, u, d, T)
  local me = rig("Me"); stand(me, hm(-6, -5.6), hm(-6, -9), t); arm(me, "L", 40, 0); hold(me, P.List, "L", CFrame.Angles(0, 0, math.pi))
  return close(me, u, -20, -12, 3.4, 3.0, 0.2, 1.3)
end)
shot(340, "D11 Mum was", "night", function(t, u, d, T)
  local m = rig("Mum"); walk(m, sq(-6, 6), sq(-0.6, -14), t, { dy = -0.1 }); arm(m, "R", 14, 4); hold(m, P.Basket, "R")
  return close(m, u, 0, 0, 4.2, 3.6, 0.2, 1.4)
end)
shot(342, "D12 I ran to the one person", "night", function(t, u, d, T)
  local me = rig("Me"); local p = walk(me, sq(-16, 31), sq(9, 34), t, { run = true, speed = 9 })
  return look(V(p.X + 3.2, 3.0, 25.5), H(me) + V(0, -0.3, 0)), 56, 8
end)
local MAYD, MED = sq(13, 45.2), sq(12.4, 42.4)
shot(355, "D13 the mayor read the list twice", "night", function(t, u, d, T)
  local m = rig("Mayor"); stand(m, MAYD, MED, t); arm(m, "R", 72, 0); arm(m, "L", 72, 0); head(m, -16 + 6 * math.sin(t * 3)); hold(m, P.List, "R", CFrame.Angles(0, 0, math.pi))
  local me = rig("Me"); stand(me, MED, MAYD, t); head(me, 12)
  return close(m, u, 20, 12, 4.6, 3.8, 0.4, 1.6)
end)
shot(361, "D14 folded it into his pocket", "night", function(t, u, d, T)
  local m = rig("Mayor"); stand(m, MAYD, MED, t); local s = smooth(t / 0.9); arm(m, "R", lerp(72, 12, s), lerp(0, 18, s))
  if s < 0.9 then hold(m, P.List, "R", CFrame.Angles(0, 0, math.pi)) end
  stand(rig("Me"), MED, MAYD, t)
  return close(m, u, -20, -14, 3.6, 3.0, -0.4, 0.8)
end)
shot(368, "D15 you did the right thing, show me", "night", function(t, u, d, T)
  local m = rig("Mayor"); stand(m, MAYD, MED, t); bend(m, 10); arm(m, "R", 70, 0)
  local me = rig("Me"); stand(me, MED, MAYD, t); head(me, 14)
  return close(m, u, 28, 20, 5, 4.2, 0.3, 1.6)
end)
shot(377, "D16 so I did", "night", function(t, u, d, T)
  local me = rig("Me"); stand(me, MED, MAYD, t, "head_nod_yes"); stand(rig("Mayor"), MAYD, MED, t)
  return close(me, u, 20, 12, 3, 2.5, 0.1, 1.4)
end)

-- 5. THE TOWER --------------------------------------------------------------------------------
shot(380, "E1 I unlocked the tower door", "night", function(t, u, d, T)
  door(smooth((t - 0.6) / 1.4))
  local me = rig("Me"); stand(me, sq(1.4, -25.7), sq(1.4, -36), t); arm(me, "R", 34, 0); if t < 0.8 then hold(me, P.Key, "R") end
  stand(rig("Mayor"), sq(-1.6, -22.2), sq(1.4, -36), t)
  return dolly(V(6006.5, 5.0, -19.0), V(6006.0, 4.8, -19.8), V(6001.0, 3.6, -27.0), V(6001.0, 3.5, -27.2), u), 50, 9
end)
shot(388, "E2 we climbed all 200 steps", "stairs", function(t, u, d, T)
  local s = 30 + 1.6 * t; local me = rig("Me"); climb(me, s, t); climb(rig("Mayor"), s - 2.8, t)
  return look(stairCam(s, 3.0, 6.6, 2.8), (H(me) + H(rig("Mayor"))) / 2), 64, 5, { noclip = true }
end)
shot(394, "E3 at the top there were no birds", "belfry", function(t, u, d, T)
  kidsSit(t); stand(rig("Mum"), MUMP, MEP, t); stand(rig("Me"), MEP, MUMP, t)
  return dolly(p3(pol(42, 8.0), 53.2), p3(pol(44, 7.2), 52.8), V(6000, 58.4, -36), V(5998, 52.2, -36.5), u, smooth), 62, 8
end)
shot(401, "E4 there were kids", "belfry", function(t, u, d, T)
  kidsSit(t); for _, n in KIDS do head(rig(n), 10, 0) end
  stand(rig("Mum"), MUMP, MEP, t); stand(rig("Me"), MEP, MUMP, t)
  return dolly(p3(pol(34, 4.8), 51.3), p3(pol(34, 4.4), 51.2), p3(pol(185, 6.2), 50.2), p3(pol(185, 6.2), 50.2), u), 60, 9
end)
shot(404, "E5 twelve of them eating Mum's bread", "belfry", function(t, u, d, T)
  kidsSit(t); stand(rig("Mum"), MUMP, MEP, t)
  return dolly(V(6011, 52.6, -36), V(6010, 52.3, -35.4), V(5994, 50.0, -36), V(5994, 50.0, -36.4), u), 58, 15
end)
shot(414, "E6 a tall one stood up", "belfry", function(t, u, d, T)
  kidsSit(t, { Tam = true }); stand(rig("Mum"), MUMP, MEP, t); stand(rig("Me"), MEP, MUMP, t)
  local tam = rig("Tam"); local k = 1 - smooth(t / 0.9); local p = TAMP:Lerp(pol(161, 6.5), k)
  sitAt(tam, p.X, p.Y, MEP.X, MEP.Y, t, k); head(tam, 12)
  local cf, fv, fo, o = close(tam, u, 0, 8, 5, 4, -0.5, 1.4); o.exposure = -0.8; return cf, fv, fo, o
end)
shot(419, "E7 he had Pell's nose", "belfry", function(t, u, d, T)
  kidsSit(t, { Tam = true }); stand(rig("Mum"), MUMP, MEP, t); local tam = rig("Tam"); stand(tam, TAMP, MEP, t); head(tam, 12)
  local cf, fv, fo, o = close(tam, u, 30, 24, 3.0, 2.7, -0.3, 1.5); o.exposure = -0.8; return cf, fv, fo, o
end)
shot(423, "E8 Tam", "belfry", function(t, u, d, T)
  kidsSit(t, { Tam = true }); stand(rig("Tam"), TAMP, MEP, t); local me = rig("Me"); stand(me, MEP, TAMP, t, "surprised")
  return close(me, u, 0, 4, 2.6, 2.2, 0, 1.6)
end)
shot(424, "E9 holding the bread basket was Mum", "belfry", function(t, u, d, T)
  kidsSit(t, { Tam = true }); local tam = rig("Tam"); stand(tam, TAMP, MEP, t)
  local m = rig("Mum"); stand(m, MUMP, MEP, t); arm(m, "R", 18, 4); hold(m, P.Basket, "R")
  local k = smooth(clamp((t - 0.4) / 1.2))
  return look(p3(pol(28, 4.0), 51.3), H(tam):Lerp(H(m), k)), 52, 9
end)
shot(434, "E10 she looked at me", "belfry", function(t, u, d, T)
  kidsSit(t, { Tam = true }); stand(rig("Tam"), TAMP, MEP, t)
  local m = rig("Mum"); stand(m, MUMP, MEP, t, "surprised"); head(m, 10); arm(m, "R", 18, 4); hold(m, P.Basket, "R")
  return close(m, u, 8, 2, 3.4, 2.9, -0.4, 1.5)
end)
shot(438, "E11 then at the man behind me", "belfry", function(t, u, d, T)
  kidsSit(t, { Tam = true }); stand(rig("Tam"), TAMP, MEP, t)
  local m = rig("Mum"); stand(m, MUMP, MAYP, t); head(m, 4); hold(m, P.Basket, "R"); arm(m, "R", 18, 4)
  local me, ma = rig("Me"), rig("Mayor"); stand(me, MEP, MUMP, t); stand(ma, MAYP, MUMP, t)
  local h = H(m); local cf = m.HumanoidRootPart.CFrame
  return dolly(h - cf.LookVector * 2.4 + cf.RightVector * 1.5 + V(0, 0.6, 0), h - cf.LookVector * 2.2 + cf.RightVector * 1.4 + V(0, 0.6, 0), (H(me) + H(ma)) / 2, H(ma), u), 42, 9
end)
local function confront(t, o)
  o = o or {}
  kidsSit(t, o.kidSkip or { Tam = true })
  if not (o.skip and o.skip.Tam) then stand(rig("Tam"), TAMP, MEP, t) end
  local m, me, ma = rig("Mum"), rig("Me"), rig("Mayor")
  if not (o.skip and o.skip.Mum) then stand(m, MUMP, MEP, t, o.mumClip); head(m, 10) end   -- chin up: her bangs hid her eyes
  stand(me, MEP, MUMP, t); stand(ma, MAYP, MUMP, t, o.mayorClip)
  return m, me, ma
end
shot(444, "E12 what did you do", "belfry", function(t, u, d, T)
  local m = confront(t, { mumClip = "talking_question_two_hands" }); return close(m, u, -6, 0, 3.2, 2.7, -0.4, 1.5)
end)
shot(448, "E13 the mayor smiled", "belfry", function(t, u, d, T)
  local _, _, ma = confront(t, { mayorClip = "thoughtful_head_nod" }); return close(ma, u, 12, 6, 3.6, 3.0, -0.8, 1.7)
end)
shot(451, "E14 eleven years, where my miners went", "belfry", function(t, u, d, T)
  local _, _, ma = confront(t, { mayorClip = "talking_general" }); head(ma, 6, 35 * math.sin(t * 1.3))
  return close(ma, u, -20, -8, 5, 4, -0.3, 1.6)
end)
shot(455, "E14b so this is where my miners went", "belfry", function(t, u, d, T)
  local _, me = confront(t); stand(me, MEP, MUMP, t, "surprised"); head(me, 12, 20)
  return close(me, u, -30, -24, 2.8, 2.4, 0.2, 1.5, smooth)
end)
shot(462, "E15 she only looked at me", "belfry", function(t, u, d, T)
  local m = confront(t, { mumClip = "disappointed" }); return close(m, u, 15, 10, 3.2, 2.8, -0.4, 1.5, smooth)
end)

-- 6. THE TRUTH (the slow section) ----------------------------------------------------------
shot(467, "E15b she only looked at me", "belfry", function(t, u, d, T)
  local m, me = confront(t, { mumClip = "disappointed" })
  local h = H(me); local cf = me.HumanoidRootPart.CFrame
  return dolly(h - cf.LookVector * 3.0 - cf.RightVector * 1.7 + V(0, 0.5, 0), h - cf.LookVector * 2.7 - cf.RightVector * 1.6 + V(0, 0.5, 0), H(m), H(m), u), 46, 6
end)
shot(472, "F1 he sends me a list every year", "belfry", function(t, u, d, T)
  local m = confront(t, { mumClip = "talking_question_one_hand" }); return close(m, u, -4, 2, 3.4, 2.6, -0.4, 1.5, smooth)
end)
shot(479, "F2 I ring what he writes", "belfry", function(t, u, d, T)
  local _, me = confront(t); stand(me, MEP, MUMP, t, "nervously_look_around"); return close(me, u, 6, 6, 2.8, 2.4, 0, 1.6, smooth)
end)
shot(484, "F3 except when I can't", "belfry", function(t, u, d, T)
  local m = confront(t, { mumClip = "disappointed" }); head(m, 8, 40 * smooth(t / 0.8)); return close(m, u, 20, 14, 3.4, 3.0, -0.4, 1.5, smooth)
end)
shot(488, "F4 I already gave that mountain your father", "belfry", function(t, u, d, T)
  local m = confront(t, { mumClip = "telling_a_secret" }); return close(m, u, 2, -2, 2.9, 2.5, -0.4, 1.5, smooth)
end)
shot(495, "F5 I wasn't giving it you too", "belfry", function(t, u, d, T)
  local m = confront(t, { mumClip = "standing_arguing" }); bend(m, 6); return close(m, u, -10, -4, 2.8, 2.4, -0.4, 1.5, smooth)
end)
shot(501, "F6 she wasn't taking kids", "belfry", function(t, u, d, T)
  confront(t)
  return dolly(p3(pol(55, 8.4), 52.4), p3(pol(52, 7.8), 52.2), V(5996, 51, -36.5), V(5996, 50.8, -36.5), u, smooth), 62, 9
end)
shot(505, "F7 she was hiding them", "belfry", function(t, u, d, T)
  local m = confront(t); arm(m, "L", 30, 70); arm(m, "R", 30, -40)
  return close(m, u, 25, 20, 4.5, 4, -0.8, 1.3, smooth)
end)
shot(509, "F8 I'd just handed him the key", "belfry", function(t, u, d, T)
  local _, me, ma = confront(t); stand(me, MEP, MUMP, t, "disappointed"); head(me, -2); arm(ma, "R", 40, 0); hold(ma, P.Key, "R")
  return close(me, u, -25, -15, 2.6, 2.2, 0, 1.5, smooth, -5)
end)

-- 7. THE ROPES -----------------------------------------------------------------------------------
shot(516, "G1 his guards came up the stairs", "belfry", function(t, u, d, T)
  confront(t)
  local g1, g2 = rig("Guard1"), rig("Guard2")
  walk(g1, pol(352, 8.0), pol(330, 7.4), t, { lookAt = MUMP }); walk(g2, pol(5, 8.2), pol(345, 7.8), t - 0.3, { lookAt = MUMP })
  return close(g1, u, 30, 20, 6.5, 5.5, -1.2, 1.4)
end)
shot(522, "G2 dragged Mum away from the ropes", "belfry", function(t, u, d, T)
  confront(t, { skip = { Mum = true } })
  local k = smooth(t / 1.6); local m = rig("Mum"); local mp = MUMP:Lerp(pol(250, 7.4), k)
  at(m, mp, MEP); clip(m, "standing_arguing", t)
  for i, n in { "Guard1", "Guard2" } do
    local g = rig(n); local off = (i == 1 and -1 or 1)
    at(g, pol(lerp(200, 250, k) + off * 14, lerp(5.4, 7.6, k)), mp); clip(g, "breathing_idle", t); arm(g, i == 1 and "R" or "L", 62, 0)
  end
  return close(m, u, 20, 10, 6, 5, 0.2, 1.4)
end)
local function guardsHold(t)
  local m = rig("Mum"); local mp = pol(250, 7.4); at(m, mp, MEP); clip(m, "standing_arguing", t)
  for i, n in { "Guard1", "Guard2" } do local g = rig(n); at(g, pol(250 + (i == 1 and -14 or 14), 7.6), mp); clip(g, "breathing_idle", t); arm(g, i == 1 and "R" or "L", 62, 0) end
  return m
end
local MAYR = 12  -- the mayor's rope (the biggest)
shot(529, "G3 the mayor wrapped his hand round the biggest rope", "belfry", function(t, u, d, T)
  confront(t, { skip = { Mum = true } }); guardsHold(t)
  local ma = rig("Mayor"); ringer(ma, MAYR, t, { still = true }); arm(ma, "L", 10, 0)
  return close(ma, u, 74, 66, 4.2, 3.4, 0, 1.3, ease5)
end)
shot(538, "G4 at dawn I ring every one of them Miner", "belfry", function(t, u, d, T)
  confront(t, { skip = { Mum = true } }); guardsHold(t)
  local ma = rig("Mayor"); ringer(ma, MAYR, t, { still = true }); arm(ma, "L", 92, -30)
  return close(ma, u, 32, 24, 4.4, 3.4, -0.5, 1.7)
end)
shot(549, "G4b starting with you", "belfry", function(t, u, d, T)
  local _, me = confront(t, { skip = { Mum = true } }); guardsHold(t); ringer(rig("Mayor"), MAYR, t, { still = true })
  stand(me, MEP, MUMP, t, "surprised"); head(me, 12)
  return close(me, u, 10, 4, 2.8, 2.3, 0.2, 1.5, ease5)
end)
-- dawn: the same marks in the morning light
shot(552, "G5 the sun was coming up", "belfryDawn", function(t, u, d, T)
  confront(t, { skip = { Mum = true } }); guardsHold(t); ringer(rig("Mayor"), MAYR, t, { still = true })
  return dolly(V(6016, 52.4, -29), V(6014, 51.8, -31.5), V(6000, 52.5, -36), V(6000, 51.6, -36), u), 58, 15
end)
shot(557, "G6 and nobody argues with the bell", "belfryDawn", function(t, u, d, T)
  confront(t, { skip = { Mum = true } }); guardsHold(t)
  local ma = rig("Mayor"); ringer(ma, MAYR, t, { still = true }); bend(ma, 4)
  for _, n in KIDS do if n ~= "Tam" then head(rig(n), 14) end end
  return close(ma, u, 35, 25, 5.5, 4.8, -1.0, 1.6)
end)
shot(563, "G7 but he only knew one rope", "belfryDawn", function(t, u, d, T)
  confront(t, { skip = { Mum = true } }); guardsHold(t); ringer(rig("Mayor"), MAYR, t, { still = true }); arm(rig("Mayor"), "L", 15, 0)
  return close(rig("Mayor"), u, 62, 56, 4, 3.6, 0, 1.3, smooth)
end)
shot(569, "G8 I knew all of them", "belfryDawn", function(t, u, d, T)
  local _, me = confront(t, { skip = { Mum = true } }); guardsHold(t); ringer(rig("Mayor"), MAYR, t, { still = true })
  stand(me, MEP, MUMP, t, "head_nod_yes"); head(me, 6)
  return close(me, u, 0, 0, 2.4, 1.9, 0, 1.6, ease5)
end)
shot(574, "G9 I looked at Tam", "belfryDawn", function(t, u, d, T)
  local _, me = confront(t, { skip = { Mum = true } }); guardsHold(t); ringer(rig("Mayor"), MAYR, t, { still = true })
  local tam = rig("Tam"); head(me, 0, -25)
  local h = H(me); local cf = me.HumanoidRootPart.CFrame
  return dolly(h - cf.LookVector * 2.2 - cf.RightVector * 0.9 + V(0, 0.3, 0), h - cf.LookVector * 1.8 - cf.RightVector * 0.8 + V(0, 0.3, 0), H(tam), H(tam), u), 50, 6
end)
shot(578, "G10 Tam looked at the others", "belfryDawn", function(t, u, d, T)
  confront(t, { skip = { Mum = true }, kidSkip = {} }); guardsHold(t); ringer(rig("Mayor"), MAYR, t, { still = true })
  kidsRing(t, { still = true, skip = { Tam = true } })
  local tam = rig("Tam"); stand(tam, TAMP, MEP, t); head(tam, 8, 40 * smooth(t / 0.6))
  local cf, fv, fo, o = close(tam, u, -8, 4, 4.6, 4.0, -0.7, 1.4); o.exposure = -0.5; return cf, fv, fo, o
end)
-- the pattern: every kid on a rope, me calling it (all ropes pull in one rhythm)
local function ropesScene(t, o)
  o = o or {}
  kidsRing(t, { still = o.still })
  local me = rig("Me"); ringer(me, 3, t, { still = o.meStill })
  guardsHold(t)
  local ma = rig("Mayor"); ringer(ma, MAYR, t, { still = true }); if o.mayorDrop then arm(ma, "R", 20, 0); arm(ma, "L", 15, 0) end
  if not o.still then swing(t, o.amp or 18) end
  return me, ma
end
shot(583, "G11 twelve kids grabbed twelve ropes", "belfryDawn", function(t, u, d, T)
  ropesScene(t, { still = true, meStill = true })
  return dolly(V(6001, 60.5, -21.5), V(6001, 60, -22.5), V(6000, 50, -36), V(6000, 49.6, -36), u), 60, 16
end)
shot(588, "G12 I called the pattern", "belfryDawn", function(t, u, d, T)
  local me = rig("Me"); ropesScene(t, { still = true, meStill = true })
  at(me, MEP, MUMP); clip(me, "yelling", t); arm(me, "R", 120, 0); mouth(me, (math.floor(T * 6) % 2 == 0) and 2 or 1)
  return close(me, u, 10, 0, 4, 3, 0.2, 1.4)
end)
shot(598, "G13 Dong", "belfryDawn", function(t, u, d, T)
  ropesScene(t + 0.35, { amp = 26 })
  return shake(dolly(V(6004.4, 55.4, -30.4), V(6004.1, 55.1, -31.0), V(6000, 58, -36), V(6000, 57.5, -36), u), T, 1.6 * (1 - u)), 70, 7
end)
shot(599, "G14 the first name rang across the whole town", "dawn", function(t, u, d, T)
  swing(T, 22); crowd(t, { up = true }); pell(t)
  return dolly(V(6004, 2.4, 6), V(6003, 3.4, 2), V(6000, 44, -36), V(6000, 50, -36), u), 60, 40
end)
shot(603, "G14b across the whole town", "dawn", function(t, u, d, T)
  swing(T, 22); crowd(t, { up = true }); pell(t); local p = rig("Pell"); head(p, 30)
  return close(p, u, 20, 12, 3.4, 2.9, -0.2, 1.4, smooth)
end)
shot(607, "G15 Mine. Keeper.", "belfryDawn", function(t, u, d, T)
  local me = ropesScene(t); head(me, 16)
  return close(me, u, 52, 44, 3.2, 2.6, 0.1, 1.5)
end)
shot(609, "G16 then the mayor's name", "belfryDawn", function(t, u, d, T)
  local _, ma = ropesScene(t, { mayorDrop = true }); clip(ma, "surprised", t); head(ma, 20)
  return close(ma, u, 78, 72, 4.2, 3.6, 0.3, 1.4, ease5)
end)
shot(613, "G17 and after it, nothing at all", "belfryDawn", function(t, u, d, T)
  local _, ma = ropesScene(t, { still = true, mayorDrop = true }); bell(10 * math.exp(-t * 2) * math.sin(t * 4.5))
  return close(ma, u, 80, 74, 4.0, 3.6, 0.2, 1.4, smooth)
end)
shot(619, "G18 Silence", "belfryDawn", function(t, u, d, T)
  local _, ma = ropesScene(t, { still = true, mayorDrop = true }); head(ma, -6)
  return close(ma, u, 76, 76, 3.6, 2.8, 0, 1.7, ease5)
end)

-- 8. AFTER --------------------------------------------------------------------------------------------
shot(620, "H1 the whole town looked up at the tower", "dawn", function(t, u, d, T)
  crowd(t, { up = true }); front(t, { up = true, skip = { Me = true } }); pell(t); head(rig("Pell"), 26)
  return dolly(V(6000.4, 52.6, -26.0), V(6000.2, 52.2, -25.6), V(6000, 0, -4), V(6000, 0, -6), u, smooth), 55, 30
end)
shot(632, "H2 his guards let go of Mum", "belfryDawn", function(t, u, d, T)
  kidsRing(t, { still = true }); ringer(rig("Me"), 3, t, { still = true }); ringer(rig("Mayor"), MAYR, t, { still = true }); arm(rig("Mayor"), "R", 20, 0)
  local k = smooth(t / 1.2)
  stand(rig("Mum"), pol(250, 7.4), MEP, t)
  for i, n in { "Guard1", "Guard2" } do local g = rig(n); walk(g, pol(250 + (i == 1 and -14 or 14), 7.6), pol(i == 1 and 340 or 0, 7.8), t, { speed = 4, lookAt = CEN }) end
  local mp = p3(pol(250, 7.4), 51.2)
  return dolly(V(6008, 57.5, -27.6), V(6007.6, 57.2, -28.1), mp, mp + V(0, -0.2, 0), u), 60, 11
end)
shot(643, "H3 not even the mayor", "belfryDawn", function(t, u, d, T)
  kidsRing(t, { still = true }); ringer(rig("Me"), 3, t, { still = true }); stand(rig("Mum"), pol(250, 7.4), MEP, t)
  stand(rig("Guard1"), pol(340, 7.8), CEN, t); stand(rig("Guard2"), pol(0, 7.8), CEN, t)
  local ma = rig("Mayor"); at(ma, pol(RT(MAYR), 7.3), CEN); clip(ma, "disappointed", t); head(ma, 4)
  return close(ma, u, 30, 24, 4.0, 3.6, -0.5, 1.4)
end)
shot(652, "H4 I rang twelve more names", "belfryDawn", function(t, u, d, T)
  swing(t, 16); local me = rig("Me"); ringer(me, 3, t)
  local m = rig("Mum"); at(m, pol(122, 7.0), pol(75, 5.4)); clip(m, "breathing_idle", t); arm(m, "L", 100, 10)
  kidsRing(t, { still = true })
  return dolly(V(6010.5, 60.2, -31.0), V(6010.1, 59.9, -31.5), V(6000, 50.6, -36), V(6000, 50.4, -36.4), u), 66, 11
end)
shot(661, "H5 Pell was waiting when Tam walked out", "square", function(t, u, d, T)
  door(1); crowd(t, { skip = { T3 = true, T7 = true, T8 = true } })
  local tam = rig("Tam"); walk(tam, sq(0, -26.4), sq(0, -21.4), t, { speed = 3, dy = -0.12 })
  local p = rig("Pell"); stand(p, sq(0.4, -18.6), sq(0, -26), t); local o = smooth(t / 1.2); arm(p, "R", 60 * o, -30 * o); arm(p, "L", 60 * o, -30 * o)
  return dolly(V(6007.5, 6.4, -13.5), V(6007, 6.2, -14.3), V(6000, 4, -21.5), V(6000, 4, -21.8), u), 56, 9
end)
shot(671, "H6 the mayor is still up there", "belfryDay", function(t, u, d, T)
  local ma = rig("Mayor"); local p = pol(200, 6.4); sitAt(ma, p.X, p.Y, 6000, -36, t)
  local w = 0.5 + 0.5 * math.sin(t * 2 * math.pi * 0.5); arm(ma, "R", lerp(45, 120, w), 14); hold(ma, P.Loaf1, "R", CFrame.new(0, 0.1, 0))
  return dolly(V(5987.5, 51.6, -40), V(5984.5, 52.4, -42), H(ma), H(ma), u), 50, 8
end)
shot(677, "H7 Mum was right", "belfryDay", function(t, u, d, T)
  local me = rig("Me"); ringer(me, 3, t, { still = true }); swing(T, 12)
  local m = rig("Mum"); at(m, pol(122, 7.0), pol(75, 5.4)); clip(m, "thoughtful_head_nod", t); arm(m, "L", 30, 0); head(m, 10)
  return close(m, u, -24, -16, 3.4, 3.0, 0.2, 1.5, smooth)
end)
shot(680, "H7b the bell only says what the hand tells it", "belfryDay", function(t, u, d, T)
  local me = rig("Me"); ringer(me, 3, t, { still = true })
  local m = rig("Mum"); at(m, pol(122, 7.0), pol(75, 5.4)); clip(m, "breathing_idle", t); arm(m, "L", 30, 0); head(m, -6)
  swing(T, 12); return dolly(V(6005.6, 52.6, -29.4), V(6005.2, 52.4, -29.9), V(6000, 56.8, -36), V(6000, 56.6, -36), u, smooth), 58, 9
end)
shot(689, "H8 now it's my hand", "belfryDay", function(t, u, d, T)
  local me = rig("Me"); local k = smooth((t - 0.5) / 1.0)
  at(me, pol(RT(3), 6.0), CEN); clip(me, "breathing_idle", t)
  local dd = 0.7 * k * (0.5 - 0.5 * math.cos(2 * math.pi * t / PER)); arm(me, "R", 148 - 40 * dd / 0.7, 6); arm(me, "L", 148 - 40 * dd / 0.7, 6); rope(3, dd)
  bell(14 * k * math.sin(2 * math.pi * t / PER)); head(me, 4)
  local m = rig("Mum"); at(m, pol(122, 7.0), pol(75, 5.4)); clip(m, "breathing_idle", t)
  -- from behind her shoulder: her hands on the rope, the bell swinging above
  return close(me, u, 20, 12, 3.0, 2.6, 0.3, 1.6, smooth, 0, 56)
end)
M.END = 159.0

---------------------------------------------------------------- frame driver
M.shots = S; M.CLEAR = CLEAR
M.FPS = FPS
function M.count() return math.floor(M.END * FPS + 0.5) end
function M.mids(f)
  local o = {}
  for k, s in S do local t1 = (S[k + 1] and S[k + 1].t0) or M.END; o[#o + 1] = math.floor((s.t0 + (t1 - s.t0) * (f or 0.6)) * FPS) end
  return table.concat(o, ",")
end
M.solve = function(r) jointCache[r] = nil; solve(r) end
function M.shotAt(T)
  local k = 1
  for i, s in S do if s.t0 <= T + 1e-6 then k = i end end
  return k
end
local LEADS = { Me = true, Mum = true, Mayor = true, Tam = true, Pell = true }
function M.frame(i)
  ensureActors(); ensureProps()
  local T = i / FPS
  local k = M.shotAt(T); local s = S[k]
  local t1 = (S[k + 1] and S[k + 1].t0) or M.END
  local d = t1 - s.t0; local t = T - s.t0; local u = t / d
  CUR_Y0 = SETS[s.set].y0; CUR_FLOOR = SETS[s.set].floor
  useSet(s.set)
  table.clear(used)
  for _, r in A:GetChildren() do resetJoints(r); for _, h in { "QA_Walk", "QA_Talk", "QA_Air" } do r:SetAttribute(h, nil) end end
  CUR_EMO = {}; for r in talkers do faceLevel(r, 0) end; table.clear(talkers)
  CUR_EMO = EMO[s.name:match("^%S+")] or {}
  resetSet()
  CUR = s.name:match("^(%S+)"); local cf, vfov, focus, o = s.fn(t, u, d, T)
  o = o or {}
  for _, who in { "Me", "Mum", "Mayor", "Pell" } do
    local r = rig(who); local lv, on = talkLevel(i, who)
    if on and used[r] then if lv > 0 then mouth(r, lv) else talkers[r] = true; r:SetAttribute("QA_Talk", true) end end
  end
  for name in CUR_EMO do local r = A:FindFirstChild(name); if r and used[r] and not talkers[r] then faceLevel(r, 0); talkers[r] = true end end
  -- extras that wander into the near half of the lens get sent home (the subject sits at the focus distance)
  local fz = focus or 10
  for _, r in A:GetChildren() do
    local hrp = used[r] and not LEADS[r.Name] and r:FindFirstChild("HumanoidRootPart")
    if hrp then
      local rel = hrp.Position - cf.Position; local along = rel:Dot(cf.LookVector)
      if along > -1 and along < fz * 0.6 and (rel - cf.LookVector * along).Magnitude < 2.2 * r:GetScale() then used[r] = nil end
    end
  end
  for _, r in A:GetChildren() do if not used[r] then park(r) else solve(r) end end
  if SETS[s.set].fill then used[P.Fill] = true end
  for _, p in P:GetChildren() do if not used[p] then park(p) end end
  -- never film from inside a wall or stall: if something solid sits between the subject and the lens, move in front of it
  if o.clipfix and SETS[s.set].clip ~= false then
    local aim = cf.Position + cf.LookVector * (focus or 10)
    rp.FilterDescendantsInstances = { A, P }
    local back = cf.Position - aim
    local hit = workspace:Raycast(aim, back, rp)
    if hit and not (hit.Instance:IsA("BasePart") and hit.Instance.Transparency > 0.6) then
      local hc = workspace:Raycast(cf.Position, -back, rp)
      if not hc or hc.Instance ~= hit.Instance then cf = cf - cf.Position + (hit.Position - back.Unit * 0.4) end
    end
  end
  -- rope lines are thin and many: any rope standing in the near half of the lens is hidden for that frame
  local lv = Vector3.new(cf.LookVector.X, 0, cf.LookVector.Z)
  for _, m in ROPES:GetChildren() do
    local hide = false
    if s.set:sub(1, 6) == "belfry" and lv.Magnitude > 0.05 then
      local p = m:GetPivot().Position; local rel = Vector3.new(p.X - cf.X, 0, p.Z - cf.Z); local along = rel:Dot(lv.Unit)
      hide = along > -0.5 and along < fz * 0.6 and (rel - lv.Unit * along).Magnitude < 1.0
    end
    for _, x in m:GetDescendants() do
      if x:IsA("BasePart") then local t0 = x:GetAttribute("T0"); if t0 == nil then t0 = x.Transparency; x:SetAttribute("T0", t0) end; x.Transparency = hide and 1 or t0 end
    end
  end
  if SETS[s.set].fill then P.Fill.CFrame = CFrame.new(cf.Position + cf.LookVector * 2.5 + cf.UpVector * 3.2 + cf.RightVector * 4.0); P.Fill.PointLight.Brightness = SETS[s.set].fill * 0.8; used[P.Fill] = true end   -- a 3/4 key from above the side: a fill at the lens lit faces flat white
  cf = handheld(cf, T)
  -- 9:16 frame on the viewport's long side: roll the camera 90 deg, set the viewport-vertical FOV to the frame's horizontal FOV
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, math.rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(math.rad(vfov) / 2) * 9 / 16))
  for _, e in Lighting:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  M.view = { cf = cf, vfov = vfov }
  Lighting.ExposureCompensation = Moods.moods[SETS[s.set].mood].Exposure + (SETS[s.set].exp or 0) + (o.exposure or 0) + 0.3   -- v2: Old Souls is ~1.35x brighter
  return string.format("%d %s %.2f", i, s.name, t)
end
function M.tile(p, fov)
  cam.CFrame = M.view.cf * CFrame.Angles(math.rad(p), 0, 0); cam.FieldOfView = fov
  return string.format("%.4f", M.view.vfov)
end
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed
  settings().Rendering.EditQualityLevel = Enum.QualityLevel.Automatic
end
return M
