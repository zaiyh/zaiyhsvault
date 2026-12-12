-- Sky Drill: every shot as a pure function of time (lab/roblox-studio-know-how.md "frame by frame").
-- frame(i) poses the world for global frame i (30 fps) and sets the camera; the recorder then captures.
-- Camera is rolled 90 deg so the 9:16 frame uses the viewport's long side (post rotates it back).
-- Old Souls grammar (lab/camera-old-souls.md): every shot moves, ease-out pushes with a pan, low/high angles,
-- foreground objects, Dutch roll on tense beats, shake only on impacts, walkers lead the camera.
local SS = game:GetService("ServerStorage")
-- a CLONE: Studio caches require() per ModuleScript for the whole session, so edits to SetRigs' Source never reached the
-- recordings (zaiyh's spiral eyes did not spin; walkers kept walking through rocks) while checks that cloned it passed
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.SetMoods)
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

-- talking mouths ------------------------------------------------------------
-- a card on the face (know-how "Faces"): a skin patch hides the drawn mouth, an open mouth sits on it.
-- Only quoted lines move a mouth (narration is Riko's inner voice); shouts and laughs hold one shape.
-- TALK: scripts/roblox/mouth_levels.py on the narration (0 shut, 1 mid, 2 wide per frame, from the voice's loudness)
local TALK = {
  { 889, "022110110110001100011221110110110122110110112211", "BigBro" },
  { 1476, "1221000", "BigBro" },
  { 1498, "2201101101100", "BigBro" },
  { 2082, "0011221221", "BigBro" },
  { 2112, "12211101102212110110200122110", "BigBro" },
  { 2199, "00011011011011011010001221221221101101101", "King" },
  { 2244, "002211101122110011012211011010211011", "BigBro" },
  { 2386, "0011011011011012211001221112211101101101101021102211000", "King" },
}
-- Talking = swapping the whole face for a version of the same face with its mouth redrawn open (Old Souls swaps face
-- decals). No overlay card: a card over the face always showed a ring (zaiyh, 2026-12-12). Made by scripts/roblox/talk_faces.py.
-- original face decal id -> { mid, wide }
local TALKFACE = {
  ["106784400879270"] = { "rbxassetid://129376358356318", "rbxassetid://140648605843826" }, -- Big Bro, Kid1
  ["14030506"] = { "rbxassetid://114869716046151", "rbxassetid://120614817070680" },         -- Chief, Farmer3
  ["4635943840"] = { "rbxassetid://98421869484325", "rbxassetid://86442755543587" },         -- Kid2, Digger4
  ["629933140"] = { "rbxassetid://115331853188825", "rbxassetid://80732625145625" },         -- Kid3
  ["150070305"] = { "rbxassetid://130571173963549", "rbxassetid://87570311728216" },         -- Kid4, Digger3
  ["209715003"] = { "rbxassetid://124736181217212", "rbxassetid://71994962818726" },         -- Digger2
}
-- Emotions: the same face redrawn angry / scared (scripts/roblox/emotion_faces.py). zaiyh, 2026-12-12: "they're getting
-- captured ... angry, not happy" - the beat sets the face, never the avatar's default grin. id -> emo -> { [0] rest, mid, wide }
local EMOFACE = {
  ["106784400879270"] = {
    angry = { [0] = "rbxassetid://107000160899895", "rbxassetid://99268887600753", "rbxassetid://137618460317307" },
    scared = { [0] = "rbxassetid://114090384636853", "rbxassetid://114090384636853", "rbxassetid://106148593261634" },
    -- the face in the sky: a higher-dimensional thing scrambles the mind (zaiyh) - pinprick pupils, mismatched brows
    dread = { [0] = "rbxassetid://140246532705010", "rbxassetid://140246532705010", "rbxassetid://140246532705010" },
  },
}
-- shot code -> { rig name -> emotion }; shots not listed keep each face as it is
local A_ = { Riko = "angry", BigBro = "angry" }
local S_ = { Riko = "scared", BigBro = "scared" }
local D_ = { Riko = "dread", BigBro = "dread" }
local EMO = {
  C1 = S_, C2 = S_, C3 = S_, C4 = S_, C5 = S_, C10 = S_,               -- the quake, the face in the rock
  E3 = A_, E4a = A_, E4b = A_, E5 = A_,                                -- soldiers, dragged to the king
  F1a = A_, F1b = A_, F1c = A_, F2 = A_, F3a = A_, F3b = A_, F4 = A_, F6 = A_, -- buried on purpose: the confrontation
  F8 = S_, F9 = S_,                                                    -- "something worse than me"
  G0 = A_, G1a = A_,                                                   -- still captive
  G1b = D_, G2a = D_, G2r = D_, G2b = D_, G2c = D_,                    -- the face appears: minds scramble
}
local CUR_EMO = {}
-- the King's face is painted into his head accessory's texture
local KING_TEX = { [0] = "rbxassetid://122050998753020", "rbxassetid://130493246757921", "rbxassetid://97021643724955" }
local talkers = {}
local function faceLevel(r, lv)
  if r.Name == "King" then
    local m = r:FindFirstChild("Accessory (Lordgenome)", true); m = m and m.Handle:FindFirstChildOfClass("SpecialMesh")
    if m then m.TextureId = KING_TEX[lv] end
    return
  end
  local d = r.Head:FindFirstChildOfClass("Decal"); if not d then return end
  local base = d:GetAttribute("Face0"); if not base then base = d.Texture; d:SetAttribute("Face0", base) end
  local id = base:match("%d+")
  local e = CUR_EMO[r.Name]; local et = e and EMOFACE[id] and EMOFACE[id][e]
  if et then d.Texture = et[lv]; return end
  local t = TALKFACE[id]
  d.Texture = (lv > 0 and t) and t[lv] or base
end
local function mouth(r, lv) faceLevel(r, lv); talkers[r] = true end
do -- preload so a swapped face shows on the frame it is set, not one capture late
  local ids = {}
  for _, t in TALKFACE do for _, x in t do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end end
  for _, x in KING_TEX do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end
  for _, f in EMOFACE do for _, t in f do for _, x in t do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end end end
  pcall(function() game:GetService("ContentProvider"):PreloadAsync(ids) end)
end
local function talkLevel(i, who)
  for _, s in TALK do
    if s[3] == who and i >= s[1] and i < s[1] + #s[2] then return tonumber(s[2]:sub(i - s[1] + 1, i - s[1] + 1)) end
  end
  return 0
end

-- canned motions on top of a clip -----------------------------------------
local function dig(r, t, prop)
  local s = r:GetScale()
  clip(r, "breathing_idle", t)
  local c = (t * 1.25 + hash(r.Name)) % 1
  local a, b
  if c < 0.55 then local u = smooth(c / 0.55); a = lerp(35, 150, u); b = lerp(25, -8, u)
  elseif c < 0.7 then local u = ease((c - 0.55) / 0.15); a = lerp(150, 25, u); b = lerp(-8, 32, u)
  else a = 25; b = 32 end
  arm(r, "R", a, 8); arm(r, "L", a - 10, 8); bend(r, b); head(r, -b * 0.4)
  if prop then hold(r, prop, "R", CFrame.Angles(rad(-90), 0, 0) * CFrame.new(0, 0.6 * s, 0)) end
  return c
end
local function laugh(r, t)
  clip(r, "breathing_idle", t)
  local w = math.sin((t + hash(r.Name)) * 2 * math.pi * 4.5)
  bend(r, -12 + 6 * w); head(r, 14 + 6 * w); arm(r, "L", 25 + 6 * w, 10); arm(r, "R", 15, 20)
  mouth(r, w > -0.3 and 2 or 1)
end
local function pointAt(r, t, upDeg)
  clip(r, "breathing_idle", t); arm(r, "R", upDeg or 90, 0); head(r, (upDeg or 90) > 120 and 20 or 0)
end

---------------------------------------------------------------- props
local function mk(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true; p.CanCollide = false
  p.Color = color; p.Material = mat or Enum.Material.Wood; if shape then p.Shape = shape end; p.Parent = parent; return p
end
local function pail(name)
  local m = Instance.new("Model"); m.Name = name
  local body = mk(m, "body", V(1.1, 1.3, 1.1), CFrame.new(0, -0.65, 0) * CFrame.Angles(0, 0, rad(90)), Color3.fromRGB(110, 78, 50), Enum.Material.WoodPlanks, Enum.PartType.Cylinder)
  mk(m, "dirt", V(0.15, 1.0, 1.0), CFrame.new(0, -0.02, 0) * CFrame.Angles(0, 0, rad(90)), Color3.fromRGB(70, 52, 38), Enum.Material.Ground, Enum.PartType.Cylinder)
  mk(m, "band", V(0.12, 1.16, 1.16), CFrame.new(0, -0.3, 0) * CFrame.Angles(0, 0, rad(90)), Color3.fromRGB(70, 70, 74), Enum.Material.Metal, Enum.PartType.Cylinder)
  mk(m, "handle", V(0.08, 0.6, 1.1), CFrame.new(0, 0.25, 0), Color3.fromRGB(80, 80, 84), Enum.Material.Metal)
  m.PrimaryPart = body; m.WorldPivot = CFrame.new(0, 0.5, 0); return m
end
local function shovel(name)
  local m = Instance.new("Model"); m.Name = name
  local h = mk(m, "shaft", V(0.22, 4.2, 0.22), CFrame.new(0, 0, 0), Color3.fromRGB(120, 84, 52), Enum.Material.Wood)
  mk(m, "grip", V(0.9, 0.2, 0.22), CFrame.new(0, 2.1, 0), Color3.fromRGB(100, 70, 44), Enum.Material.Wood)
  mk(m, "blade", V(0.9, 1.1, 0.1), CFrame.new(0, -2.55, 0), Color3.fromRGB(96, 98, 104), Enum.Material.DiamondPlate)
  mk(m, "dirt", V(0.7, 0.4, 0.14), CFrame.new(0, -2.8, -0.02), Color3.fromRGB(78, 58, 40), Enum.Material.Ground)
  m.PrimaryPart = h; m.WorldPivot = CFrame.new(0, 0.8, 0); return m
end
local function rock(name, sz, seed)
  local p = mk(nil, name, sz, CFrame.new(), Color3.fromRGB(110 + seed % 30, 92 + seed % 20, 70), Enum.Material.Slate)
  return p
end

local function ensureProps()
  P = workspace:FindFirstChild("ShotProps")
  if P and P:FindFirstChild("DrillCord") and P.DrillBit:FindFirstChild("mark") and P.DrillBit.collar.Material == Enum.Material.SmoothPlastic then return end
  if P then P:Destroy() end -- an older prop set: rebuild it
  P = Instance.new("Folder"); P.Name = "ShotProps"
  for i = 1, 6 do shovel("Shovel" .. i).Parent = P end
  for i = 1, 4 do pail("Pail" .. i).Parent = P end
  -- the painted rule sign
  local sign = Instance.new("Model"); sign.Name = "RuleSign"
  local board = mk(sign, "board", V(6.5, 3.2, 0.35), CFrame.new(0, 6.2, 0), Color3.fromRGB(104, 74, 46), Enum.Material.WoodPlanks)
  mk(sign, "postL", V(0.4, 7.5, 0.4), CFrame.new(-2.6, 3.75, 0.3), Color3.fromRGB(80, 56, 36), Enum.Material.Wood)
  mk(sign, "postR", V(0.4, 7.5, 0.4), CFrame.new(2.6, 3.75, 0.3), Color3.fromRGB(80, 56, 36), Enum.Material.Wood)
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.PixelsPerStud = 80; g.LightInfluence = 1; g.Parent = board
  local tl = Instance.new("TextLabel"); tl.Size = UDim2.fromScale(1, 1); tl.BackgroundTransparency = 1; tl.Text = "NO DIGGING\nUP"
  tl.Font = Enum.Font.Fantasy; tl.TextScaled = true; tl.TextColor3 = Color3.fromRGB(190, 40, 30); tl.Parent = g
  sign.PrimaryPart = board; sign.WorldPivot = CFrame.new(0, 0, 0); sign.Parent = P
  -- ceiling crack with a thread of light (village)
  local crack = Instance.new("Model"); crack.Name = "Crack"
  -- one connected zigzag: a dark split in the rock with a hair-thin line of light inside it
  local pts = {}
  for i = 0, 8 do pts[i] = V(((i % 2 == 0) and -1 or 1) * (0.5 + (i * 37 % 7) / 10), 0, i * 1.6) end
  for i = 0, 7 do
    local a, b = pts[i], pts[i + 1]; local mid = (a + b) / 2; local len = (b - a).Magnitude + 0.15
    mk(crack, "c" .. i, V(0.32 - i * 0.025, 0.12, len), CFrame.lookAt(mid, b), Color3.fromRGB(22, 16, 11), Enum.Material.Slate)
    mk(crack, "g" .. i, V(0.07, 0.14, len), CFrame.lookAt(mid, b) * CFrame.new(0, -0.02, 0), Color3.fromRGB(255, 226, 160), Enum.Material.Neon)
  end
  crack.PrimaryPart = crack.c0; crack.WorldPivot = CFrame.new(0, 0, 6.4); crack.Parent = P
  -- dust specks that drift down from the crack
  local dust = Instance.new("Model"); dust.Name = "Dust"
  for i = 1, 24 do local p = mk(dust, "d" .. i, V(0.12, 0.12, 0.12), CFrame.new(), Color3.fromRGB(200, 180, 150), Enum.Material.SmoothPlastic); p.Transparency = 0.2 end
  dust.WorldPivot = CFrame.new(); dust.Parent = P
  -- falling rocks (quake)
  local rocks = Instance.new("Model"); rocks.Name = "Rocks"
  for i = 1, 18 do local s = 0.8 + (i * 7 % 10) / 4; rock("r" .. i, V(s, s * 0.8, s * 1.1), i).Parent = rocks end
  rocks.WorldPivot = CFrame.new(); rocks.Parent = P
  -- the drill bit that spins in C11: a gold and teal taper, tip down, with helical ridges so the turn reads on camera
  -- (the pendant is one mesh with its cord, so it can't turn on its own). Pivot = top of the collar, axis = pivot Y.
  local bit = Instance.new("Model"); bit.Name = "DrillBit"
  local gold, teal = Color3.fromRGB(214, 172, 74), Color3.fromRGB(60, 170, 160)
  -- SmoothPlastic, not Metal: Metal's reflections came out dark green in Video Record (studio_vrec.py) and read as not gold
  local cyl = function(n, d, h, y, c) return mk(bit, n, V(h, d, d), CFrame.new(0, y, 0) * CFrame.Angles(0, 0, rad(90)), c, Enum.Material.SmoothPlastic, Enum.PartType.Cylinder) end
  cyl("collar", 0.4, 0.1, -0.05, gold)
  for i = 1, 6 do cyl("t" .. i, 0.36 - i * 0.05, 0.1, -0.1 - i * 0.09, i % 2 == 0 and gold or teal) end
  for s = 0, 2 do for i = 1, 6 do
    local a = rad(s * 120 + i * 55); local rr = (0.36 - i * 0.05) / 2
    -- one spiral is bright red so the eye can follow it round (three identical ones strobed into a jitter)
    local c = s == 0 and Color3.fromRGB(230, 40, 40) or Color3.fromRGB(245, 230, 170)
    mk(bit, "ridge" .. s .. i, V(0.07, 0.05, 0.11), CFrame.Angles(0, a, 0) * CFrame.new(rr, -0.1 - i * 0.09, 0) * CFrame.Angles(0, 0, rad(30)), c, s == 0 and Enum.Material.Neon or Enum.Material.SmoothPlastic)
  end end
  mk(bit, "mark", V(0.06, 0.02, 0.16), CFrame.new(0.1, 0.005, 0), Color3.fromRGB(230, 40, 40), Enum.Material.Neon) -- a notch on the collar top
  bit.WorldPivot = CFrame.new(); bit.Parent = P -- no PrimaryPart: the collar cylinder is turned 90 deg and made it tumble
  -- the cord it hangs from (zaiyh: it floated in his chest on nothing): two strands from the collar up round his neck
  local cord = Instance.new("Model"); cord.Name = "DrillCord"
  for _, n in { "L", "R" } do mk(cord, n, V(1, 0.03, 0.03), CFrame.new(), Color3.fromRGB(40, 28, 22), Enum.Material.Fabric) end
  cord.Parent = P
  -- spin glow on the drill
  local glow = mk(P, "DrillGlow", V(0.5, 0.5, 0.5), CFrame.new(), Color3.fromRGB(120, 230, 255), Enum.Material.Neon, Enum.PartType.Ball)
  glow.Transparency = 0.35; local pl = Instance.new("PointLight"); pl.Color = glow.Color; pl.Range = 10; pl.Brightness = 3; pl.Parent = glow
  P.Parent = workspace
end

local function ensureActors()
  A = workspace:FindFirstChild("Actors")
  if A then return end
  A = Instance.new("Folder"); A.Name = "Actors"; A.Parent = workspace
  for _, n in { "Riko", "BigBro" } do local r = workspace:FindFirstChild(n); if r then r.Parent = A end end
  local vf = workspace:FindFirstChild("Villagers")
  if vf then for _, r in vf:GetChildren() do r.Parent = A end; vf:Destroy() end
  for i = 1, 6 do local r = SS.RobotCitizens["Robot" .. i]:Clone(); r.Name = "Soldier" .. i; r.Parent = A end
  for _, r in A:GetChildren() do
    for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end
    for _, m in r:GetDescendants() do if m:IsA("Motor6D") then rest(m) end end
  end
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
local SETS = {
  village = { mood = "cave", y0 = 12, floor = 2.04, exp = -1.15 }, quake = { mood = "quake", y0 = 10, floor = 2.0, exp = -0.3 }, shaft = { mood = "shaft", y0 = 10, exp = -0.2 },
  surface = { mood = "surface", y0 = 80, exp = -0.5 }, throne = { mood = "throne", y0 = 20, exp = 0.85 }, ending = { mood = "ending", y0 = 80 },
}
local curSet
local function useSet(name)
  if curSet == name then return end
  curSet = name
  Moods.apply(SETS[name].mood)
  -- richer light than the moods alone (zaiyh: "graphics weak next to Old Souls"): less flat ambient so lamps and sun shape
  -- the faces, full environment light and reflections, soft real shadows, bloom that catches lanterns and glows
  local L = Lighting
  local function dim(c, k) return Color3.new(c.R * k, c.G * k, c.B * k) end
  L.Ambient = dim(L.Ambient, 0.55); L.OutdoorAmbient = dim(L.OutdoorAmbient, 0.7)
  L.EnvironmentDiffuseScale = 1; L.EnvironmentSpecularScale = 1; L.GlobalShadows = true; L.ShadowSoftness = 0.12
  local bl = L:FindFirstChildOfClass("BloomEffect"); if bl then bl.Enabled = true; bl.Intensity = 0.3; bl.Threshold = 1.6; bl.Size = 24 end
  -- zaiyh's side-by-side vs Old Souls: ours was drenched orange and blown out; Old Souls keeps colours near neutral
  local cc = L:FindFirstChildOfClass("ColorCorrectionEffect")
  if cc then cc.TintColor = cc.TintColor:Lerp(Color3.new(1, 1, 1), 0.7); cc.Saturation = math.min(cc.Saturation, 0) end
  local e = SS.HiddenSets:FindFirstChild("Set_Ending") or workspace:FindFirstChild("Set_Ending")
  if e then e.Parent = (name == "ending") and workspace or SS.HiddenSets end
end

-- landmarks
local QF = function() return workspace.Set_QuakeSite.MetalFace end
local DF = function() return workspace.Set_DrillShaft.MetalFace end
local SF = function() return workspace.Set_Surface.MetalFace end
local function v2(x, z) return Vector2.new(x, z) end
local function bp(m, x, y, z) return (R.base(m) * CFrame.new(x, y, z)).Position end
local function bdir(m, x, y, z) return R.base(m):VectorToWorldSpace(V(x, y, z)) end
local CRACK = V(200, 27.4, 1993)

-- village crowd going about its day (extras keep their own loops, never in sync)
local function villageLife(t, skip)
  skip = skip or {}
  local function go(n, f) if not skip[n] and rig(n) then f(rig(n)) end end
  go("Digger1", function(r) put(r, 204, 1992.4, 204, 1996); dig(r, t, P.Shovel1) end)
  go("Digger2", function(r) put(r, 208, 2012.6, 208, 2016); dig(r, t + 0.4, P.Shovel2) end)
  go("Farmer1", function(r) put(r, 196, 2019.4, 196, 2016); clip(r, "looking_around", t); bend(r, 28) end)
  go("Farmer2", function(r) walk(r, v2(197, 2032), v2(197, 1975), t + 3, { speed = 3.2 }) end)
  go("Kid1", function(r) walk(r, v2(202.6, 1975), v2(202.6, 2035), t + 1, { speed = 4 }); arm(r, "R", 12, 4); hold(r, P.Pail1, "R", CFrame.new(0, 0.2, 0)) end)
  go("Kid2", function(r) walk(r, v2(201, 1972), v2(201, 2035), t + 0.5, { speed = 4 }); arm(r, "R", 12, 4); hold(r, P.Pail2, "R", CFrame.new(0, 0.2, 0)) end)
  go("Digger3", function(r) walk(r, v2(194.5, 2032), v2(194.5, 1972), t + 2, { speed = 3.4 }) end)
  go("Farmer3", function(r) put(r, 193, 2013, 195.5, 2011.5); clip(r, "talking_general", t) end)
  go("Digger4", function(r) put(r, 195.5, 2011.5, 193, 2013); clip(r, "head_nod_yes", t) end)
end

local function signAt()
  P.RuleSign:PivotTo(CFrame.lookAt(V(191.2, 8.24, 1993), V(200, 8.24, 1993))); used[P.RuleSign] = true -- pivot is the board's centre
end
local function crackAt(T, fall)
  P.Crack:PivotTo(CFrame.new(CRACK) * CFrame.Angles(0, rad(30), 0)); used[P.Crack] = true
  for i, p in P.Dust:GetChildren() do
    local life = ((T * (fall or 0.25)) + (i * 0.137) % 1) % 1
    p.CFrame = CFrame.new(CRACK.X + math.sin(i * 2.3) * 2.2 + math.sin(T + i) * 0.3, CRACK.Y - 1 - life * 24, CRACK.Z + math.cos(i * 1.7) * 3)
  end
  used[P.Dust] = true
end
local function rocksFall(c, t, spread, h, delay)
  for i, p in P.Rocks:GetChildren() do
    local tt = math.max(t - (delay or 0) - (i % 6) * 0.07, 0)
    local x = c.X + math.sin(i * 2.1) * spread; local z = c.Z + math.cos(i * 1.3) * spread
    local y = math.max(c.Y + h - 0.5 * 90 * tt * tt, c.Y + p.Size.Y / 2)
    p.CFrame = CFrame.new(x, y, z) * CFrame.Angles(i, tt * 6 + i, i * 2)
  end
  used[P.Rocks] = true
end
-- the bit on Riko's chest turns about its own axis, placed after the rig is solved (frame()); 14 rad/s = 0.47 rad a
-- frame: much faster aliases to standing still (v1 spun at 40 rad/s and read as a still drill with a rolling camera)
local SPIN
local function spinDrill(t) SPIN = t * 5; used[P.DrillBit] = true end -- ~0.8 turns a second: slow enough to follow the red spiral round
local function unspin() SPIN = nil end
local function bitCF(r)
  local s = r:GetScale()
  -- hangs clear of the chest (torso front is z -0.5) with a slight swing, then turns about its own axis
  return limbCF(r, "Torso") * CFrame.new(0, 0.1 * s, -0.82 * s) * CFrame.Angles(0.07 * math.sin((SPIN or 0) * 0.3), 0, 0) * CFrame.Angles(0, SPIN or 0, 0)
end
-- the cord strands: from the bit's collar over the top of the chest to either side of the neck
local function hangBit(r)
  local s = r:GetScale(); local tc = limbCF(r, "Torso")
  local top = bitCF(r).Position
  for k, n in { L = -1, R = 1 } do
    local nk = (tc * CFrame.new(n * 0.28 * s, 1.0 * s, -0.52 * s)).Position
    local a = top + (tc.RightVector * n * 0.03) + V(0, 0.03, 0)
    local p = P.DrillCord[k]; p.Size = V((nk - a).Magnitude, 0.03, 0.03)
    p.CFrame = CFrame.lookAt((a + nk) / 2, nk) * CFrame.Angles(0, math.rad(90), 0)
  end
  used[P.DrillCord] = true
  local cd = r:FindFirstChild("CoreDrill"); if cd then cd.Handle.Transparency = 1 end -- the pendant mesh can't turn: the bit replaces it
end
-- the bit on show, not turning; returns its middle (camera target)
local function showBit(r) SPIN = SPIN or 0; used[P.DrillBit] = true; return bitCF(r).Position + V(0, -0.3, 0) end
local function drillGlow(on, T)
  if on > 0 then
    P.DrillGlow.CFrame = bitCF(rig("Riko")) * CFrame.new(0, -0.3, 0); P.DrillGlow.Size = V(1, 1, 1) * (0.7 + 0.05 * math.sin(T * 6)) * on -- a slow breathe: a 30 rad/s pulse flashed the collar brown/green
    P.DrillGlow.Transparency = 0.88; P.DrillGlow.PointLight.Brightness = 4 * on; used[P.DrillGlow] = true -- mostly light: a solid ball hid the spin
  end
end

-- the throne room cast
local function throneGuards(t)
  local spots = { { 1991, 1008 }, { 2009, 1008 }, { 1991, 984 }, { 2009, 984 } }
  for i, s in spots do local r = rig("Soldier" .. i); put(r, s[1], s[2], 2000, s[2], { y0 = 20 }); clip(r, "breathing_idle", t) end
end
local function king(t, mode, nod)
  local k = workspace.King
  -- pin the root every frame: it creeps a little per frame in Edit and ends up lying back on the throne
  -- zaiyh: his legs came up at his head and sank into the throne. The Mixamo sitting clip folds R6's one-piece legs up
  -- (rolled ~180 deg), so the clip only drives arms and head here: torso upright, both legs 30 deg below level (this
  -- rig's legs rest pointing forward, so Angles(0,0,-a) on Right Hip swings them down), thighs resting on the cushion
  -- (y 8.25) at its front edge. Checked by raycasting the leg corners against the throne: nothing passes through.
  k.HumanoidRootPart.CFrame = CFrame.lookAt(V(2000, 11.25, 952.8), V(2000, 11.25, 953.8))
  R.clip(k, mode or "sitting_idle", t)
  k.HumanoidRootPart.RootJoint.Transform = CFrame.identity
  k.Torso["Right Hip"].Transform = CFrame.Angles(0, 0, -rad(30)); k.Torso["Left Hip"].Transform = CFrame.Angles(0, 0, rad(30))
  local n = k.Torso:FindFirstChild("Neck"); local rc = n:GetAttribute("RestC0") or n.C0; n:SetAttribute("RestC0", rc)
  n.C0 = rc * CFrame.Angles(-rad(nod or 0), 0, 0); n.Transform = CFrame.identity
end
local KH = function() return H(workspace.King) end -- King HRP must stay upright at (2000, 12.7, 951.2) facing +Z

---------------------------------------------------------------- shots
-- each: { start seconds, name, set, fn(t, u, d, T) -> camera CFrame, vertical fov, focus distance, opts }
local S = {}
local function shot(t0, name, set, fn) S[#S + 1] = { t0 = t0, name = name, set = set, fn = fn } end
local function hideQuakeFace(t) R.metalFace(QF(), { eyes = 0, rise = 300, t = t }) end

-- 1. HOOK ------------------------------------------------------------------
shot(0.00, "A1 never seen the sky", "village", function(t, u, d, T)
  -- zaiyh: the old opening was a bare ceiling ("looking at nothing"). Open on Riko staring up as dust falls on him,
  -- hold his face ~0.9 s, then tilt up past him to the ceiling he's looking at.
  villageLife(t); crackAt(T)
  local r = rig("Riko"); put(r, 199.5, 1999.5, 199.5, 1993); clip(r, "breathing_idle", t); head(r, 28)
  local h = H(r); local k = smooth(clamp((t - 0.9) / 1.3))
  local pos = (h + V(0.7, -0.5, -4.6) + V(0, 0.15, 0.4) * t):Lerp(h + V(0.8, -0.2, -2.2), k)   -- slow push while he stares
  local look = (h + V(0, -0.35, 0)):Lerp(V(199.8, 22, 1994), k)
  -- zaiyh: "super lighted" on his face (a village lamp right on him); darker on the face, normal once on the ceiling
  return CFrame.lookAt(pos, look), lerp(46, 62, k), lerp(4.4, 18, k), { noclip = true, exposure = lerp(-1.1, 0, k) }
end)
shot(2.20, "A2 everyone underground", "village", function(t, u, d, T)
  villageLife(t + 2)
  return dolly(V(201.5, 8.6, 2029), V(201, 7.6, 2022.5), V(200, 4, 1996), V(200, 3.6, 1996), u, ease, 3, 1), 60, 22
end)
shot(3.21, "A3 down here", "village", function(t, u, d, T)
  villageLife(t + 3)
  local cf, f = subPush(rig("Digger1"), u, 75, 60, 5.5, 4.2, -0.6, -0.8, 0.6, -3, -6, ease5); return cf, 54, f
end)
shot(4.08, "A3b everybody digs", "village", function(t, u, d, T)
  villageLife(t + 4)
  local cf, f = subPush(rig("Digger2"), u, -55, -40, 7.6, 6.2, 0.4, 0, 1.4, 4, 2); return cf, 52, f
end)
shot(4.76, "A4a grown-ups dig tunnels", "quake", function(t, u, d, T)
  hideQuakeFace(t)
  local a, b = rig("Digger3"), rig("Digger4")
  put(a, 433, 2025.6, 433, 2032); dig(a, t, P.Shovel3)
  put(b, 437.4, 2025.8, 437.4, 2032); dig(b, t + 0.45, P.Shovel4)
  local cf, f = subPush(a, u, 160, 172, 8.5, 6.8, 1.2, 0.8, 1.2, -4, -2); return cf, 56, f
end)
shot(5.99, "A4b farmers mushrooms", "village", function(t, u, d, T)
  villageLife(t + 6, { Farmer1 = true })
  local f = rig("Farmer1"); put(f, 196, 2019.3, 196, 2016); clip(f, "breathing_idle", t)
  local pull = smooth((t - 0.2) / 0.6)
  bend(f, lerp(38, 12, pull)); arm(f, "R", lerp(62, 115, pull), 0); arm(f, "L", lerp(55, 100, pull), 0); head(f, lerp(-12, 6, pull))
  local cf, fd = subPush(f, u, 50, 38, 7, 5.8, 0.6, 0.3, 1.0, 5, 2); return cf, 54, fd
end)
shot(6.96, "A4c kids carry dirt", "village", function(t, u, d, T)
  villageLife(t + 7, { Kid1 = true, Kid2 = true })
  local k1, k2 = rig("Kid1"), rig("Kid2")
  local p1 = walk(k1, v2(196.4, 2005.5), v2(196.4, 1980), t, { speed = 4.2 }); arm(k1, "R", 14, 6); hold(k1, P.Pail1, "R", CFrame.new(0, 0.25, 0))
  walk(k2, v2(198.3, 2007), v2(198.3, 1980), t, { speed = 4.2 }); arm(k2, "L", 14, 6); hold(k2, P.Pail2, "L", CFrame.new(0, 0.25, 0))
  local cf, f = subPush(k1, u, 70, 62, 6.5, 5.6, -0.4, -0.5, 1.2, 3, 2); return cf, 56, f
end)
shot(7.91, "A5a only one rule", "village", function(t, u, d, T)
  villageLife(t + 8, { Kid1 = true, Kid2 = true }); signAt()
  return dolly(V(199, 7.4, 1998), V(196.4, 7.8, 1995.6), V(191.2, 8.2, 1993), V(191.2, 8.2, 1993), u, ease, 2, 0), 50, 6
end)
shot(8.89, "A5b nobody digs up", "village", function(t, u, d, T)
  villageLife(t + 9, { Kid1 = true, Kid2 = true }); signAt()
  return dolly(V(195.4, 8.6, 1994), V(194.2, 8.4, 1993.4), V(191.2, 8.6, 1993), V(191.2, 8.1, 1993), u, ease5, 0, -3), 50, 2.6
end)
shot(9.74, "A5c not even a little", "village", function(t, u, d, T)
  villageLife(t + 10)
  local k, c = rig("Kid3"), rig("Chief")
  put(k, 199, 2001, 199, 1996); clip(k, "breathing_idle", t)
  local push = smooth((t - 0.2) / 0.3)
  arm(k, "R", lerp(170, 50, push), 0); arm(k, "L", lerp(165, 45, push), 0); head(k, lerp(25, -18, push))
  hold(k, P.Shovel5, "R", CFrame.new(0, 0.6, 0))
  put(c, 201.2, 1999.2, 199, 2001); clip(c, "breathing_idle", t); arm(c, "R", lerp(140, 75, push), 10); head(c, -12)
  local cf, f = subPush(k, u, 35, 25, 6, 5, 0.8, 0.6, 1.4, -5, -2); return cf, 56, f
end)
shot(10.39, "A6 the weird part", "village", function(t, u, d, T)
  villageLife(t + 10.4); crackAt(T, 0.4)
  return dolly(V(200.5, 7, 2004), V(200.2, 20, 1995.6), CRACK + V(0, -2, 1), CRACK, u, ease5, 0, 8), 60, 5, { noclip = true }
end)
local LOUD = { { "Digger4", 196.5, 2002 }, { "Farmer3", 193.8, 2004.4 }, { "Kid4", 198.8, 2004.2 } }
shot(11.29, "A7a someone too loud", "village", function(t, u, d, T)
  villageLife(t + 11.3, { Digger4 = true, Farmer3 = true })
  local r = rig("Digger4"); put(r, 196.5, 2002, 199.5, 1998); laugh(r, t); arm(r, "R", 30, 40)
  put(rig("Farmer3"), 193.8, 2004.4, 196.5, 2002); laugh(rig("Farmer3"), t + 0.3)
  put(rig("Kid4"), 198.8, 2004.2, 196.5, 2002); laugh(rig("Kid4"), t + 0.15)
  local cf, f = subPush(r, u, 20, 10, 6.5, 5.2, 0.4, 0.2, 1.6, 3, 6); return cf, 52, f
end)
shot(12.41, "A7b ceiling shakes", "village", function(t, u, d, T)
  villageLife(t + 12.4, { Digger4 = true, Farmer3 = true })
  for i, s in LOUD do local r = rig(s[1]); put(r, s[2], s[3], 199.5, 1998); clip(r, "breathing_idle", t)
    local k = smooth((t - 0.2 - i * 0.06) / 0.18); head(r, 34 * k); arm(r, "R", 14 * k, 16 * k) end
  crackAt(T, 0.7)
  local cf = subPush(rig("Digger4"), u, -30, -36, 6, 5.5, -2.2, -2.4, 2.4, -8, -12)
  return shake(cf, T, 2.4 * math.max(0, 1 - u * 0.7)), 60, 6
end)
shot(13.16, "A8 chief goes pale", "village", function(t, u, d, T)
  villageLife(t + 13.2)
  local c = rig("Chief"); put(c, 200, 2001, 200, 1990); clip(c, "nervously_look_around", t)
  head(c, lerp(4, 26, smooth(t / 0.9)))
  local k = smooth((t - 0.5) / 0.3)
  c:FindFirstChildOfClass("BodyColors").HeadColor3 = Color3.fromRGB(196, 150, 112):Lerp(Color3.fromRGB(228, 228, 216), k)
  local cf, f = subPush(c, u, 8, 4, 4.8, 3.6, -0.6, -0.4, 1.4, -4, -7); return cf, 48, f
end)
shot(14.16, "A9 nobody asks", "village", function(t, u, d, T)
  rig("Chief"):FindFirstChildOfClass("BodyColors").HeadColor3 = Color3.fromRGB(196, 150, 112)
  villageLife(t + 14.2)
  return dolly(V(200, 5, 1996), V(201, 10.5, 1985), V(200, 3, 2006), V(200, 3, 2008), u, smooth, 0, 2), 58, 14
end)

-- 2. RIKO AND BIG BRO -------------------------------------------------------
shot(16.11, "B1 my name is Riko", "village", function(t, u, d, T)
  villageLife(t + 16)
  local r = rig("Riko"); local p = walk(r, v2(199.5, 1990.5), v2(199.5, 2006), t, { speed = 4 })
  local cf, f = subPush(r, u, 0, 6, 7.5, 6.4, -0.6, -0.4, 0.9, 3, 1); return cf, 54, f
end)
shot(17.44, "B2 smallest digger", "village", function(t, u, d, T)
  villageLife(t + 17, { Digger1 = true, Digger4 = true })
  local a, b, r = rig("Digger1"), rig("Digger4"), rig("Riko")
  put(a, 196.3, 1999.6, 196.3, 1994); dig(a, t, P.Shovel1)
  put(b, 202.7, 1999.6, 202.7, 1994); dig(b, t + 0.5, P.Shovel2)
  put(r, 199.5, 1999.8, 199.5, 1994); dig(r, t * 0.8 + 0.2, P.Shovel3); bend(r, 12)
  return dolly(V(199.6, 1.9, 1993.2), V(199.6, 2.2, 1994.6), V(199.5, 6, 1999.8), V(199.5, 5.6, 1999.8), u, ease, 0, -2), 64, 6
end)
shot(18.72, "B3a tiny drill", "village", function(t, u, d, T)
  villageLife(t + 18.7)
  local r = rig("Riko"); put(r, 199.5, 2000, 199.5, 1990); clip(r, "breathing_idle", t); head(r, -8)
  local c = showBit(r)
  return dolly(c + V(1.6, 0.8, -5.6), c + V(0.6, 0.4, -3.4), c + V(0, 0.4, 0), c, u, ease), 42, 2.6
end)
shot(20.13, "B3b found it in the dirt", "village", function(t, u, d, T)
  villageLife(t + 20)
  local r = rig("Riko"); put(r, 196, 1991, 194.5, 1987); clip(r, "breathing_idle", t)
  local k = smooth(t / 0.5); arm(r, "R", lerp(10, 145, k), 8); head(r, lerp(0, 22, k), 6)
  local hand = limbCF(r, "Right Arm") * CFrame.new(0, -1.1, 0)
  return dolly(V(200.2, 3.6, 1995.8), V(199.6, 3.8, 1995), hand.Position + V(0, -1, 0), hand.Position + V(0, -0.4, 0), u, ease, 4, 1), 52, 4
end)
shot(21.45, "B4 doesn't spin", "village", function(t, u, d, T)
  villageLife(t + 21.4)
  local r = rig("Riko"); put(r, 199.5, 2000, 199.5, 1990); clip(r, "disappointed", t, 0.2)
  return dolly(V(201.6, 4.4, 1994.6), V(200.9, 4.5, 1995.8), V(199.5, 4.5, 2000), V(199.5, 4.3, 2000), u, ease, -3, -1), 50, 4.5
end)
local KIDS = { { "Kid1", 197.6, 1996 }, { "Kid2", 201.8, 1995.6 }, { "Kid4", 199.7, 1994.4 } }
local function kidsLaugh(t)
  for i, s in KIDS do local r = rig(s[1]); put(r, s[2], s[3], 199.6, 2001); laugh(r, t + i * 0.21) end
  arm(rig("Kid1"), "R", 88, 0); arm(rig("Kid4"), "R", 84, -5)
  local r = rig("Riko"); put(r, 199.6, 2001.5, 199.6, 1995); clip(r, "disappointed", t + 1)
end
shot(22.92, "B5a everyone calls me", "village", function(t, u, d, T)
  villageLife(t + 23, { Kid1 = true, Kid2 = true, Kid4 = true })
  kidsLaugh(t)
  -- from beside Riko onto the laughing kids (v1's orbit passed through Riko and filmed his shirt)
  return orbit(V(199.7, 4.4, 1995.4), 28, 48, 4.8, 4.2, 0.4, 0, u, 0, 4), 54, 4.5
end)
shot(24.28, "B5b mole boy", "village", function(t, u, d, T)
  villageLife(t + 24.3, { Kid1 = true, Kid2 = true, Kid4 = true })
  kidsLaugh(t + 1.4)
  local h = H(rig("Kid1"))
  local cf, f = subPush(rig("Kid1"), u, 15, 8, 3.8, 2.9, 0, 0, 1.5, -9, -5, ease5); return cf, 46, f
end)
shot(24.89, "B6 except Big Bro", "village", function(t, u, d, T)
  villageLife(t + 25)
  local r, b = rig("Riko"), rig("BigBro")
  put(r, 199.5, 2001, 199.5, 1994); clip(r, "disappointed", t + 1.2)
  local k = ease(t / 0.55)
  local x = lerp(205.5, 201.6, k)
  put(b, x, 2001.4, x, 1994)
  if k < 0.98 then clip(b, "walk_in_place", t) else clip(b, "breathing_idle", t) end
  local a = smooth((t - 0.5) / 0.3); arm(b, "R", 95 * a, -55 * a); head(b, -4)
  return dolly(V(200.8, 4.6, 1994.4), V(200.7, 4.7, 1995.6), V(200.7, 4.9, 2001), V(200.6, 5, 2001), u, ease, 2, 0), 56, 6
end)
shot(25.89, "B7a not my real brother", "village", function(t, u, d, T)
  villageLife(t + 26, { Digger1 = true })
  local b = rig("BigBro"); put(b, 204, 1996, 200, 2004, { y0 = 12 }); clip(b, "talking_general", t)
  local h = H(b)
  return dolly(h + V(-2.4, -4.2, 6.6), h + V(-1.8, -4, 5.2), h + V(0, -1.6, 0), h + V(0, -1.4, 0), u, ease, -7, -10), 56, 6
end)
shot(27.00, "B7b loudest guy", "village", function(t, u, d, T)
  villageLife(t + 27, { Digger1 = true })
  local b = rig("BigBro"); put(b, 204, 1996, 200, 2004, { y0 = 12 }); clip(b, "yelling", t, 0.3); mouth(b, 2)
  local h = H(b)
  return dolly(h + V(-2.2, -2.6, 6.6), h + V(-1.5, -1.8, 4.6), h + V(0, -0.3, 0), h, u, ease5, 14, 9), 50, 4.6
end)
shot(28.33, "B8a he always tells me", "village", function(t, u, d, T)
  villageLife(t + 28.3, { Kid1 = true, Kid2 = true })
  local r, b = rig("Riko"), rig("BigBro")
  local p = walk(r, v2(196.8, 2006), v2(196.8, 1985), t, { speed = 3.4 })
  walk(b, v2(199.4, 2006.4), v2(199.4, 1985), t, { speed = 3.4 })
  return look(V(198.2, 4.4, p.Y - 7.2 + u * 0.8), V(198.1, 4.6, p.Y + 0.2), -2), 54, 7
end)
shot(29.64, "B8b break the sky", "village", function(t, u, d, T)
  villageLife(t + 29.6)
  local b, r = rig("BigBro"), rig("Riko")
  put(b, 199.4, 2001, 197.4, 1998.6); put(r, 197.4, 1998.6, 199.4, 2001); clip(r, "breathing_idle", t)
  local pt = smooth((t - 1.0) / 0.25)
  if pt <= 0 then clip(b, "talking_question_one_hand", t) else clip(b, "breathing_idle", t); arm(b, "R", lerp(60, 172, pt), 0); head(b, 24 * pt) end
  local hp = H(b)
  local tilt = smooth((t - 1.1) / 0.6)
  local p = sub(b, lerp(-35, -28, ease(u)), lerp(5.2, 4.2, ease(u)), -0.8 - tilt * 1.4, 1.5)
  return look(p, lerp(hp, CRACK, tilt), lerp(3, -6, tilt)), 54, 4
end)
local LAUGH = { { "Digger2", 194.5, 1996 }, { "Farmer3", 192.6, 1999 }, { "Digger3", 196.8, 1994.2 }, { "Kid3", 195.4, 1993.2 } }
shot(31.43, "B9 everyone laughs", "village", function(t, u, d, T)
  villageLife(t + 31.4, { Digger2 = true, Farmer3 = true, Digger3 = true })
  for i, s in LAUGH do local r = rig(s[1]); put(r, s[2], s[3], 199.4, 2001); laugh(r, t + i * 0.17) end
  arm(rig("Digger2"), "R", 86, -4)
  local cf, f = subPush(rig("Digger2"), u, 20, 10, 7, 6, 0.4, 0.2, 1.2, 5, 3); return cf, 56, f
end)

-- 3. THE QUAKE AND THE FACE ---------------------------------------------------
shot(32.65, "C1 then came the quake", "village", function(t, u, d, T)
  villageLife(t + 32.6, { Farmer2 = true, Kid1 = true, Kid2 = true, Digger3 = true })
  local list = { { "Farmer2", 197, 2010 }, { "Kid1", 202.5, 2003 }, { "Kid2", 198, 2001.5 }, { "Digger3", 203, 2010 } }
  for i, s in list do local r = rig(s[1]); put(r, s[2] + math.noise(T * 3, i) * 0.6, s[3], 200, 1990); clip(r, "nervously_look_around", t + i); head(r, 20) end
  crackAt(T, 1)
  local cf = dolly(V(201.5, 8.6, 2027), V(201, 8, 2022), V(200, 4, 1998), V(200, 5, 1998), u, ease, 0, -6)
  return shake(cf, T, 0.6 + 3 * u), 60, 18
end)
local function qk() return bp(QF(), 0, 18.6, 7.2) end         -- the keyhole on the forehead
local function qn() return bdir(QF(), 0, 0, 1) end             -- out of the face
local function qfront() return bp(QF(), 0, 9, 8) end            -- middle of the face
shot(33.67, "C2 crack", "quake", function(t, u, d, T)
  hideQuakeFace(t); rocksFall(V(420, 2, 2002), t, 6, 26, 0.05)
  local cf = dolly(V(428, 3.2, 2021), V(427.2, 3.6, 2019.6), V(420, 24, 2002), V(420, 24.5, 2002), u, ease5)
  return shake(cf, T, 4), 66, 18, { exposure = (t < 0.1) and 3 or 0, noclip = true }
end)
shot(34.10, "C3 something fell through", "quake", function(t, u, d, T)
  local land = 0.95; local k = clamp(t / land)
  R.metalFace(QF(), { eyes = 0, rise = 46 * (1 - k * k), shake = (t > land and t < land + 0.4) and 1.2 or 0, t = t })
  rocksFall(V(420, 2, 2002), t + 0.43, 9, 26, 0.05)
  local hit = t > land and math.max(0, 1 - (t - land) / 0.6) or 0
  local cf = dolly(V(428, 4, 2020), V(429, 6.5, 2024.5), V(420, 12, 2001), V(420, 8, 2001), u, ease)
  return shake(cf, T, 0.8 + 5 * hit), 66, 18, { exposure = hit > 0.85 and 1.5 or 0, noclip = true }
end)
local function quakeHeroes(t)
  local r, b = rig("Riko"), rig("BigBro")
  put(r, 416.5, 2016, 418, 2004); clip(r, "breathing_idle", t); head(r, 26)
  put(b, 421.5, 2017, 420, 2004); clip(b, "breathing_idle", t + 0.7); head(b, 22)
end
shot(35.95, "C4 a giant metal face", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  quakeHeroes(t)
  return dolly(V(411.5, 3, 2026), V(414, 3.6, 2023), qfront() + V(0, 2, 0), qfront() + V(0, 1, 0), u, smooth, -3, 2), 60, 9
end)
shot(38.58, "C5 the grown-ups ran", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  local list = { { "Digger1", 412.5, 0 }, { "Digger2", 427, 0.15 }, { "Farmer1", 416.5, 0.3 }, { "Digger3", 431, 0.08 } }
  for _, s in list do walk(rig(s[1]), v2(s[2], 2007), v2(s[2] + 1.5, 2036), t - s[3] + 0.2, { run = true, speed = 7.5 }) end
  return dolly(V(421, 2.6, 2024.5), V(420.5, 2.9, 2023.5), V(421, 5.5, 2008), V(421, 5, 2010), u, ease, 6, 9), 62, 9
end)
shot(39.46, "C6a pull it out", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  local b = rig("BigBro"); local f = qfront()
  put(b, f.X + 2.5, f.Z + 3.4, f.X + 2.5, f.Z - 5)
  clip(b, "breathing_idle", t)
  local s = math.sin(t * 40) * 1.5
  arm(b, "R", 96 + s, -8); arm(b, "L", 96 - s, -8); bend(b, -16 + s); head(b, 6)
  b:PivotTo(b:GetPivot() * CFrame.new(math.noise(T * 20, 1) * 0.08, 0, 0.25 + math.sin(t * 9) * 0.1))
  put(rig("Riko"), f.X - 3, f.Z + 7.5, f.X + 1, f.Z + 3); clip(rig("Riko"), "breathing_idle", t)
  local h = H(b)
  return dolly(h + V(6, -1.6, 5), h + V(5, -1.2, 3.8), h + V(-1, -1, -1.5), h + V(-1, -0.9, -1.5), u, ease, -6, -9), 56, 7
end)
shot(40.48, "C6b it didn't move", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  local b = rig("BigBro"); local f = qfront(); local fall = ease(t / 0.35)
  put(b, f.X + 2.5, f.Z + 3.4 + fall * 1.2, f.X + 2.5, f.Z - 5); clip(b, "disappointed", t + 0.4)
  local h = H(b)
  local cf, f = subPush(b, u, 30, 20, 4.4, 3.4, -0.3, -0.2, 1.5); return cf, 46, f
end)
shot(41.10, "C7a a tiny hole", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  quakeHeroes(t)
  local k, n = qk(), qn()
  return dolly(k + n * 10 + V(-2, 3, 0), k + n * 3.4 + V(-0.6, 1, 0), k, k, u, ease5, 0, -4), 50, 4, { noclip = true }
end)
shot(42.41, "C7b the size of my drill", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  local r = rig("Riko"); put(r, 416.6, 2012, 416.6, 2004); clip(r, "breathing_idle", t); head(r, -12)
  local c = showBit(r)
  return dolly(c + V(-1.6, 0.8, -3.2), c + V(-0.5, 0.3, -2), c, c, u, ease, 6, 2), 42, 2.4
end)
shot(43.99, "C8 I pushed it in", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  local k, n = qk(), qn()
  local stand = k + n * 1.9
  local r = rig("Riko"); put(r, stand.X, stand.Z, k.X, k.Z, { y = k.Y - 4.4 })
  clip(r, "breathing_idle", t); local reach = smooth(t / 0.55); arm(r, "R", lerp(40, 120, reach), 4); bend(r, 10 * reach); head(r, -18)
  local side = R.base(QF()).RightVector
  return dolly(k + n * 5 + side * 2.6 + V(0, 0.6, 0), k + n * 3.8 + side * 1.8 + V(0, 0.4, 0), k + n * 0.8, k + n * 0.5, u, ease, -5, -8), 50, 3.5, { noclip = true }
end)
shot(44.75, "C9 click", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 0, rise = 0, t = t })
  local k, n = qk(), qn()
  return dolly(k + n * 2.4 + V(0.5, 0.6, 0), k + n * 1.9 + V(0.4, 0.5, 0), k, k, u, ease5), 46, 2, { exposure = (t < 0.13) and 3 or 0, noclip = true }
end)
shot(45.04, "C10 opened its eyes", "quake", function(t, u, d, T)
  local e = clamp((t - 0.25) / 0.6)
  R.metalFace(QF(), { eyes = e, rise = 0, t = t })
  local r, b = rig("Riko"), rig("BigBro")
  local jump = smooth((t - 0.55) / 0.2)
  put(r, 416.5, 2016 + jump * 1.5, 418, 2004); clip(r, "surprised", t, 0); put(b, 421.5, 2017 + jump * 1.5, 420, 2004); clip(b, "surprised", t, 0.08)
  return dolly(V(418.6, 3, 2027), V(418.8, 4, 2024), qfront() + V(0, 2, 0), qfront() + V(0, 2.5, 0), u, ease, 0, 2), 58, 12
end)
shot(46.20, "C11 my drill spun", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 1, rise = 0, t = t })
  local r = rig("Riko"); put(r, 416.5, 2016, 418, 2004); clip(r, "surprised", t + 0.6)
  spinDrill(t); drillGlow(1, T)
  workspace.Set_QuakeSite.Rubble.rock.Transparency = 1 -- the big rubble lump sat between the lens and the bit (a cheat, never seen in this close-up)
  -- close on the drill itself, level camera: the drill turns, not the lens (v1 rolled the camera instead)
  local c = bitCF(r).Position + V(0, -0.3, 0)
  -- wide enough to see the cord run up to his neck, so it reads as a pendant, not a thing floating in his chest
  return dolly(c + V(-2.0, 2.0, -4.4), c + V(-1.2, 1.5, -3.0), c + V(0, 0.4, 0), c + V(0, 0.3, 0), u, ease), 44, 3.4, { exposure = -1.0 } -- drill glow blew the frame white
end)

-- 4. GOING UP --------------------------------------------------------------
shot(48.09, "D1 grabbed my shoulder", "quake", function(t, u, d, T)
  unspin(); R.metalFace(QF(), { eyes = 1, rise = 0, t = t })
  local r, b = rig("Riko"), rig("BigBro")
  put(r, 416.5, 2015, 418, 2004); clip(r, "breathing_idle", t); head(r, 10)
  put(b, 419.4, 2016.4, 417, 2012); clip(b, "breathing_idle", t)
  local g = smooth(t / 0.3); arm(b, "R", 100 * g, -40 * g)
  local bh, rh = H(b), H(r)
  local w = smooth((t - 0.6) / 0.25)
  return look(lerp(V(415.5, 4.2, 2009.5), V(416.5, 4.6, 2010.5), ease(u)), lerp(rh + V(0, -1, 0), bh, w), lerp(-3, 6, w)), 50, 6, { exposure = -1.0 } -- faces were blown white
end)
shot(49.22, "D2 we're going up", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 1, rise = 0, t = t })
  local b = rig("BigBro"); put(b, 419.4, 2016.4, 418, 2010); clip(b, "breathing_idle", t)
  local pt = smooth((t - 0.25) / 0.25); arm(b, "R", lerp(30, 172, pt), 0); head(b, 12 * pt)
  local h = H(b)
  return dolly(h + V(-1.2, -2.6, -5.6), h + V(-0.8, -1.8, -3.9), h + V(0, 0.4, 0), h + V(0, 1.6, 0), u, ease, -12, -8), 54, 4.5, { exposure = -1.0 } -- face was blown white
end)
shot(50.49, "D3 the chief screamed", "quake", function(t, u, d, T)
  R.metalFace(QF(), { eyes = 1, rise = 1.2 * t, shake = 0.4, t = t })
  local c = rig("Chief"); local p = walk(c, v2(421, 2030), v2(420, 2017), t, { run = true, speed = 6 })
  if (p - v2(420, 2017)).Magnitude < 0.1 then clip(c, "yelling", t) end
  arm(c, "R", 120, 30); arm(c, "L", 115, 30); mouth(c, 2)
  local cf = look(V(419.6, 3.4, p.Y - 6.2 + u * 0.4), V(420.6, 6.2, p.Y), 4)
  return shake(cf, T, 0.8), 58, 6, { exposure = -0.7 } -- a lamp just behind him burnt his face white
end)
-- drill shaft: the head lies face-up and climbs; the camera rides above it
local function dRise(T) return math.max(0, (T - 52.41)) * 26 end
local function dFace(T) return bp(DF(), 0, 9, 8) + V(0, dRise(T), 0) end
shot(52.41, "D4 we drilled", "shaft", function(t, u, d, T)
  R.metalFace(DF(), { eyes = 1, rise = dRise(T), shake = 0.8, t = t })
  local f = dFace(T)
  return shake(dolly(f + V(10, 30, 14), f + V(8, 24, 11), f, f, u, ease), T, 3), 66, 28
end)
local function upCut(t0, n)
  shot(t0, "D5 up " .. n, "shaft", function(t, u, d, T)
    R.metalFace(DF(), { eyes = 1, rise = dRise(T), shake = 0.6, t = t })
    local f = dFace(T)
    local off = ({ V(9, 16, 8), V(-7, 13, 9), V(4, 10, -8) })[n]
    local cf = dolly(f + off * 1.3, f + off, f, f, u, ease5, n * 6 - 12, n * 6 - 8)
    return shake(cf, T, 2), 66, off.Magnitude, { exposure = n * 0.25 }
  end)
end
upCut(52.74, 1); upCut(53.45, 2); upCut(53.83, 3)
shot(54.05, "D6 through rock", "shaft", function(t, u, d, T)
  R.metalFace(DF(), { eyes = 1, rise = dRise(T), shake = 0.6, t = t })
  -- a fixed lens high in the shaft, the head climbing up at it (v1 aimed at a bare, blown-out rock wall)
  local f = dFace(T); local f0 = dFace(54.05)
  local cf = look(f0 + V(7, 48, 7), f, lerp(-6, 6, u))
  return shake(cf, T, 1.2 + 2 * u), 66, (f0 + V(7, 48, 7) - f).Magnitude, { exposure = -0.4, noclip = true }
end)
-- surface: the head bursts out of the crater pit
local function surfaceWorld(T) R.airships(workspace.Set_Airships, T); R.robots(workspace.Town_Robots, T) end
local function headTop() return bp(SF(), 0, 21.2, -0.2) end
shot(55.69, "D7 the ceiling broke", "surface", function(t, u, d, T)
  surfaceWorld(T)
  local k = ease5(t / 0.45)
  R.metalFace(SF(), { eyes = 1, rise = -26 * (1 - k), shake = t < 0.8 and 0.8 or 0, t = t })
  for i, p in P.Rocks:GetChildren() do
    local tt = math.max(t - 0.1, 0); local a = i * 0.9
    p.CFrame = CFrame.new(2004 + math.cos(a) * (6 + 14 * tt), math.max(6 + 30 * tt - 45 * tt * tt, 2), math.sin(a) * (6 + 14 * tt)) * CFrame.Angles(i, tt * 8, i)
  end
  used[P.Rocks] = true
  local cf = dolly(V(2036, 16, -14), V(2044, 20, -20), V(2004, 8, 0), V(2004, 12, 0), u, ease5, -6, -3)
  return shake(cf, T, t < 0.5 and 5 or 1), 62, 40, { exposure = t < 0.12 and 3 or 0 }
end)
local function onHead()
  -- each stands on the head's real surface under his feet (zaiyh: Big Bro stood on thin air: the top is round, and
  -- both had the height of its peak). Feet still off the head are pulled toward the middle.
  local h = headTop(); local r, b = rig("Riko"), rig("BigBro")
  local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { SF() }
  local function stand(x, z)
    for _ = 1, 6 do
      -- under each foot (they face -Z, so feet sit at x +-0.56): the top is round, and the middle stands higher than either foot
      local a = workspace:Raycast(V(x - 0.56, h.Y + 15, z), V(0, -30, 0), rp)
      local c = workspace:Raycast(V(x + 0.56, h.Y + 15, z), V(0, -30, 0), rp)
      if a and c then return x, z, math.max(a.Position.Y, c.Position.Y) end   -- headTop() sits 3.2 studs above the real steel: never trust its Y
      x, z = h.X + (x - h.X) * 0.7, h.Z + (z - h.Z) * 0.7
    end
    return h.X, h.Z, h.Y
  end
  local rx, rz, ry = stand(h.X - 1.5, h.Z + 0.8); local bx, bz, by = stand(h.X + 1.8, h.Z + 0.3)
  put(r, rx, rz, rx, h.Z - 20, { y = ry }); put(b, bx, bz, bx, h.Z - 20, { y = by })
  h = V(h.X, (ry + by) / 2, h.Z)   -- cameras were framed off their feet: follow the feet down so framings hold
  return h, r, b
end
shot(56.64, "D8 there it was the sky", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, rise = 0, t = t })
  local h, r, b = onHead()
  clip(r, "breathing_idle", t); head(r, 30 * smooth(t / 0.8)); clip(b, "breathing_idle", t + 0.5); head(b, 34 * smooth((t - 0.1) / 0.8))
  local hp = H(r); local k = smooth(u)
  -- low in front of them, looking up at their faces with the open sky behind (v1 turned away to empty blue)
  local mid = (hp + H(b)) / 2
  return look(mid + V(-1.2 + 0.6 * k, -3.2 - 0.6 * k, -6 + 1.4 * k), mid + V(0, 0.6 + 1.2 * k, 0), lerp(3, -3, k)), lerp(56, 50, k), 6
end)

-- 5. THE SURFACE -------------------------------------------------------------
shot(58.20, "E1a wind", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t })
  local h, r, b = onHead(); clip(r, "breathing_idle", t); clip(b, "breathing_idle", t); head(r, 10, -20)
  local hp = H(r)
  -- from Riko's open side: Big Bro stands 3.3 studs to his +X, where v1's camera sat inside him
  return dolly(hp + V(-3.2, -0.6, -3.4), hp + V(-2.5, -0.3, -2.6), hp, hp + V(-0.2, 0, 0), u, ease, -6, -3), 48, 3.5
end)
shot(58.65, "E1b light", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t })
  local h, r, b = onHead(); clip(r, "breathing_idle", t); clip(b, "breathing_idle", t)
  arm(r, "R", 160, 30); head(r, 18)
  local hp = H(r)
  return dolly(hp + V(-1, 0, -3.6), hp + V(-0.6, 0.1, -2.8), hp + V(0, 0.4, 0), hp + V(0, 0.2, 0), u, ease, -6, -3), 48, 3, { exposure = 0.5 * (1 - u) }
end)
shot(59.02, "E1c grass forever", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t })
  local h, r, b = onHead(); clip(r, "breathing_idle", t); clip(b, "breathing_idle", t + 1)
  -- over their shoulders, rising: the two of them small against the open land (v1 filmed from below the head's top)
  return dolly(h + V(-0.5, 4.5, 6.5), h + V(-1.5, 7.5, 9.5), h + V(4, 1, -60), h + V(6, 0, -80), u, ease, 0, 2), 62, 9
end)
shot(60.07, "E2 yelled so loud", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t })
  local h, r, b = onHead(); clip(r, "breathing_idle", t)
  clip(b, "yelling", t, 0.2); arm(b, "R", 150, 60); arm(b, "L", 150, 60); head(b, 18); mouth(b, 2)
  local k = ease(u); local hp = H(b)
  return look(lerp(hp + V(-2, -1.5, -6), hp + V(-60, 40, -120), k), lerp(hp, hp + V(0, -4, 0), k), lerp(-10, 0, k)), lerp(52, 64, k), lerp(6, 120, k)
end)
local function soldiersMarch(t, from, to, sp, w)
  local dir = (to - from).Unit; local side = Vector2.new(-dir.Y, dir.X)
  for i = 1, 6 do
    local row, col = math.floor((i - 1) / 2), (i - 1) % 2
    local o = side * (col - 0.5) * (w or 3) - dir * (row * 3.2)
    walk(rig("Soldier" .. i), from + o, to + o, t, { speed = sp or 3.8, y0 = 80 })
  end
end
shot(61.94, "E3 the soldiers came", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t })
  onHead(); clip(rig("Riko"), "surprised", t); clip(rig("BigBro"), "surprised", t + 0.1)
  -- on the flat grass (ground y 12 all over x 2035-2068, z -60..-35): the old line crossed a terrain rock bump and
  -- they seemed to walk out of the rock (zaiyh)
  soldiersMarch(t, v2(2066, -60), v2(2048, -40))
  local l = rig("Soldier1").HumanoidRootPart.Position
  return look(V(l.X - 9, l.Y + 4, l.Z + 7), l + V(2, 1, -2), -4), 60, 12
end)
shot(62.92, "E4a they dragged us", "surface", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t })
  local from, to = v2(2052, 12), v2(2100, -8)
  soldiersMarch(t, from + Vector2.new(-3.6, 1.5), to + Vector2.new(-3.6, 1.5), 4, 4.5) -- right behind the two: never through them, never between them and the lens
  local r, b = rig("Riko"), rig("BigBro")
  local p = walk(r, from + Vector2.new(-1, 1.5), to + Vector2.new(-1, 1.5), t, { speed = 4, y0 = 80 })
  walk(b, from + Vector2.new(0.5, -1.5), to + Vector2.new(0.5, -1.5), t, { speed = 4, y0 = 80 })
  local y = r.HumanoidRootPart.Position.Y
  return look(V(p.X + 9, y + 3.2, p.Y + 6), V(p.X - 0.5, y + 0.8, p.Y - 0.5), 3), 60, 10 -- above the grass tufts
end)
shot(64.22, "E4b king of the world", "surface", function(t, u, d, T)
  surfaceWorld(T)
  return dolly(V(2230, 75, -30), V(2236, 76, -34), V(2322, 120, -59), V(2322, 190, -59), u, smooth, 0, 4), 62, 90
end)
shot(65.14, "E5 the king who buried us", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -6)
  return dolly(V(2000, 6, 990), V(2000, 7.5, 974), V(2000, 13, 951), V(2000, 15, 951), u, smooth, 0, 0), 50, 24
end)

-- 6. THE KING ----------------------------------------------------------------
shot(66.16, "F1a every village", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -6)
  local h = KH() -- high 3/4 looking down on him (v1 filmed the banner above the throne)
  return dolly(h + V(4, 3, 8), h + V(3, 2.2, 6.2), h + V(0, -0.6, 0), h + V(0, -0.4, 0), u, ease, 4, 2), 46, 7.5
end)
shot(66.76, "F1b every tunnel", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -6)
  local h = KH()
  return dolly(h + V(1.8, 0.1, 7), h + V(1.3, 0, 5.4), h + V(0, -0.3, 0), h + V(0, -0.3, 0), u, ease5, -4, -2), 44, 5.6
end)
shot(67.40, "F1c on purpose", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -4)
  local h = KH()
  return dolly(h + V(-5, -3, 11), h + V(-3.6, -2.4, 8.5), h + V(0, -1.2, 0), h + V(0, -1, 0), u, ease, 6, 3), 48, 9
end)
shot(67.97, "F2 marched right up", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -4)
  local b, r = rig("BigBro"), rig("Riko")
  local p = walk(b, v2(2000.8, 1002), v2(2000.8, 970), t, { speed = 4.2, y0 = 20 })
  walk(r, v2(1998.2, 1006), v2(1998.2, 973), t, { speed = 4, y0 = 20 })
  local y = b.HumanoidRootPart.Position.Y
  return look(V(2004.5, y - 1.2, p.Y - 7), V(2000.4, y + 1.6, p.Y + 0.5), -3), 56, 7
end)
local BB_T = v2(2000.8, 966)
shot(69.43, "F3a why", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -4)
  local b = rig("BigBro"); put(b, BB_T.X, BB_T.Y, 2000, 951, { y0 = 20 }); clip(b, "yelling", t, 0.4)
  local hp = H(b)
  return dolly(hp + V(2.5, -2.8, -5.2), hp + V(1.8, -2.2, -4), hp, hp, u, ease5, 10, 14), 54, 5
end)
shot(70.43, "F3b why keep everyone in the dirt", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", -4)
  local b = rig("BigBro"); put(b, BB_T.X, BB_T.Y, 2000, 951, { y0 = 20 }); clip(b, "standing_arguing", t, 0.6)
  local hp = H(b)
  return dolly(hp + V(-3.4, -1.4, -5.6), hp + V(-2.8, -1.2, -4.8), hp, hp, u, ease, -9, -12), 52, 5.5
end)
shot(71.48, "F4 he just looked tired", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", lerp(-6, 2, smooth(t / 1.4)))
  local h = KH()
  return dolly(h + V(0.6, 0.1, 6.4), h + V(0.4, 0.05, 5.2), h, h, u, smooth, 0, -1), 44, 6
end)
shot(73.30, "F5 trust me boy", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_talking", -2)
  local h = KH()
  return dolly(h + V(-3, -1.2, 7.4), h + V(-2.2, -0.8, 5.6), h + V(0, -0.6, 0), h + V(0, -0.5, 0), u, ease, 3, 5), 48, 6.5, { exposure = 0.25 } -- his face sat in shadow
end)
shot(74.81, "F6 then make me understand", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", 0)
  local b = rig("BigBro"); put(b, BB_T.X, BB_T.Y, 2000, 951, { y0 = 20 }); clip(b, "yelling", t, 0.1)
  local f = smooth(t / 0.25); arm(b, "R", lerp(30, 160, f), -10)
  local hp = H(b)
  return dolly(hp + V(-1.5, -3.5, -9.5), hp + V(-1, -2.4, -5), hp + V(0, 0.4, 0), hp, u, ease5, -14, -6), 54, 5.5
end)
shot(76.85, "F7a the king looked up", "throne", function(t, u, d, T)
  throneGuards(t); local k = smooth((t - 0.2) / 1.0); king(t, "sitting_idle", lerp(0, 32, k))
  local h = KH()
  return look(h + V(1.8, -1.2 + 2.5 * k, 6.4 - k), lerp(h, h + V(0, 3, -1), smooth((t - 0.5) / 1.1)), lerp(2, -4, k)), 48, 6.5
end)
local function hideWatcher()
  local sw = workspace.Set_Ending:FindFirstChild("SkyWatcher"); if sw then sw:PivotTo(sw:GetPivot() + V(0, 5000, 0)) end
end
shot(78.52, "F7b past the clouds", "ending", function(t, u, d, T)
  -- only the clouds: the watcher stays hidden until the ending (zaiyh, 2026-12-12)
  R.ending(workspace.Set_Ending, { reveal = 0, fold = 0, t = t }); hideWatcher()
  return dolly(V(2040, 40, 80), V(2040, 46, 70), V(2147, 460, -649), V(2147, 470, -649), u, smooth, 0, 3), 60, 400
end)
shot(79.54, "F8 something worse than me", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", 4)
  local h = KH()
  return dolly(h + V(-0.4, -0.3, 5.2), h + V(-0.25, -0.2, 4.3), h, h, u, smooth, -2, -3), 40, 4.6, { exposure = 0.25 }
end)
shot(81.71, "F9 the palace went silent", "throne", function(t, u, d, T)
  throneGuards(t); king(t, "sitting_idle", 4)
  local b, r = rig("BigBro"), rig("Riko"); put(b, BB_T.X, BB_T.Y, 2000, 951, { y0 = 20 }); clip(b, "breathing_idle", t)
  put(r, 1997.6, 969.5, 2000, 951, { y0 = 20 }); clip(r, "breathing_idle", t + 1)
  return dolly(V(2000, 16, 1012), V(2000, 18, 1018), V(2000, 9, 960), V(2000, 9, 958), u, smooth), 56, 50
end)

-- 7. ENDING ------------------------------------------------------------------
local function endSet() return workspace:FindFirstChild("Set_Ending") end
local function watcher() local sw = endSet() and endSet():FindFirstChild("SkyWatcher"); return sw and R.base(sw).Position or V(2147, 506, -649) end
local function endingHeroes(t)
  local h, r, b = onHead()
  clip(r, "breathing_idle", t); clip(b, "breathing_idle", t + 0.6)
  local w = watcher()
  for _, x in { r, b } do local p = x:GetPivot().Position; x:PivotTo(CFrame.lookAt(p, V(w.X, p.Y, w.Z))); head(x, 40) end
  return h, r, b, w
end
-- zaiyh (2026-12-12): show the city, then slowly rise above the clouds, where he pulls the clouds open and shows himself.
-- WF = the watcher's face centre when revealed; WN = the way the face looks (down at the crater where the heroes stand).
local WF, WN = V(2147, 506, -649), V(-0.183, -0.582, 0.792)
-- space: shots that look up at him clear the haze, so the space behind him is black, not navy "sky" (zaiyh); the
-- ground shots keep the mood's own haze (read once, kept as attributes)
local function sky(T, fold, reveal, space)
  R.ending(endSet(), { reveal = reveal or 0, fold = fold, t = T - 83.5 }); if not reveal then hideWatcher() end
  local a = Lighting:FindFirstChildOfClass("Atmosphere")
  if a then
    if not a:GetAttribute("D0") then a:SetAttribute("D0", a.Density); a:SetAttribute("H0", a.Haze) end
    a.Density = space and 0.02 or a:GetAttribute("D0"); a.Haze = space and 0 or a:GetAttribute("H0")
  end
end
shot(83.50, "G0 outside", "ending", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t }); sky(T, 0)
  endingHeroes(t)
  -- low behind the crater: the city skyline under a heavy cloud ceiling
  return dolly(V(1985, 9, 45), V(1988, 13, 38), V(2080, 90, -300), V(2085, 120, -300), u, smooth, 0, 2), 62, 300
end)
shot(84.20, "G1a moving the wrong way", "ending", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t }); sky(T, 0.2 * smooth(t / d))
  endingHeroes(t)
  -- one slow crane out of the city up toward the cloud layer, the clouds sliding against the wind
  local k = smooth(u)
  return look(lerp(V(1995, 30, 20), WF + WN * 560, k), lerp(V(2080, 140, -320), WF, k), lerp(0, 4, k)), 60, 500, { noclip = true }
end)
shot(86.06, "G1b folding open", "ending", function(t, u, d, T)
  surfaceWorld(T)
  -- the clouds fold apart; from "pulling them open" (87.2) he slides down into the gap
  local rv = nil -- (not `cond and nil or x`: that is always x)
  -- zaiyh: he popped in half-way down. Now he starts just above the frame (reveal -0.15 = 368 studs up) and eases down
  -- into the gap over the last 1.8 s of the shot, slowing as he settles (from far above, all the motion fell in 0.3 s)
  if T >= 86.44 then local u2 = clamp((T - 86.44) / 1.8); rv = lerp(-0.15, 0.85, 1 - (1 - u2) ^ 2.2) end
  sky(T, 0.2 + 0.8 * smooth(t / d), rv, true)
  local k = smooth(u)
  return look(WF + WN * lerp(700, 620, k) + V(12, 0, 0), WF + V(0, 40 * (1 - k), 0), lerp(4, -3, k)), 60, 620, { noclip = true }
end)
shot(88.24, "G2a behind the sky", "ending", function(t, u, d, T)
  surfaceWorld(T); sky(T, 1, 0.85 + 0.15 * smooth(t / 0.8), true)
  return look(WF + WN * lerp(600, 500, ease(u)) + V(-10, 0, 0), WF, lerp(-3, 2, u)), 58, 500, { noclip = true }
end)
shot(89.50, "G2r their faces", "ending", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t }); sky(T, 1, 1)
  local h, r, b, w = endingHeroes(t)
  -- the reaction: both faces staring up past the lens as their minds scramble (zaiyh). Slow push in, a faint tremble.
  local mid = (H(r) + H(b)) / 2
  -- from where it hangs: down along their upturned gaze, so both faces fill the frame (raised arms sit below them)
  -- frozen: arms hang a little out from the body, nothing raised across the faces
  for _, x in { r, b } do arm(x, "L", 8, 14); arm(x, "R", 8, -14) end
  local hl = (r.Head.CFrame.LookVector + b.Head.CFrame.LookVector).Unit
  local c = lerp(H(r), H(b), 0.62) + V(0, -0.1, 0)
  local cf = dolly(c + hl * 8.5, c + hl * 7, c, c, u, smooth, 0, 0)
  return shake(cf, T, 0.15), 44, 7.5
end)
shot(90.30, "G2b looking down", "ending", function(t, u, d, T)
  surfaceWorld(T); R.metalFace(SF(), { eyes = 1, t = t }); sky(T, 1, 1)
  local h, r, b, w = endingHeroes(t)
  local mid = (H(r) + H(b)) / 2
  local dir = (WF - mid).Unit
  -- low behind the two of them: tiny on the head, the face filling the sky above
  -- lower and a little aside, so their heads sit under the face instead of in front of it
  local side = dir:Cross(V(0, 1, 0)).Unit
  -- the lens never goes under the floor: v2 put it 5 below their heads, under the crater, so they hung in the air (zaiyh)
  local function low(p) return V(p.X, math.max(p.Y, ground(p.X, p.Z, mid.Y + 6) + 1.3), p.Z) end
  -- over their shoulders, just above the heads: a lens near their feet tilted up at the sky made them hang in the air
  return dolly(low(mid - dir * 6.5 + side * 1.8 + V(0, 0.8, 0)), low(mid - dir * 5.5 + side * 1.4 + V(0, 1.1, 0)), lerp(mid, WF, 0.9), WF, u, smooth, -4, -2), 66, 600, { noclip = true }
end)
shot(91.00, "G2c at us", "ending", function(t, u, d, T)
  surfaceWorld(T); sky(T, 1, 1, true)
  return look(WF + WN * lerp(520, 400, smooth(u)), WF, 0), 54, 450, { noclip = true }
end)
M.END = 93.4
-- thumbnail still only (after END, never in the video): behind both heroes, a little above, the face filling the sky (zaiyh)
shot(93.5, "THUMB behind them", "ending", function(t, u, d, T)
  surfaceWorld(90.6); R.metalFace(SF(), { eyes = 1, t = 0.7 }); sky(90.6, 1, 1)
  local h, r, b, w = endingHeroes(0.7)
  local mid = (H(r) + H(b)) / 2
  local dir = (WF - mid).Unit; local flat = V(dir.X, 0, dir.Z).Unit
  local pos = mid - flat * 10 + flat:Cross(V(0, 1, 0)) * 1.6 + V(0, 2.5, 0)   -- the face sits 6-36 deg up: aim 12 deg up, wide, heroes in the bottom third
  return look(pos, pos + (flat * math.cos(math.rad(13)) + V(0, math.sin(math.rad(13)), 0)) * 10, 0), 88, 600, { noclip = true }
end)

---------------------------------------------------------------- frame driver
M.shots = S
M.FPS = FPS
function M.count() return math.floor(M.END * FPS + 0.5) end
-- one frame per shot at fraction f of it (for review sheets)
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
function M.frame(i)
  ensureActors(); ensureProps()
  local T = i / FPS
  local k = M.shotAt(T); local s = S[k]
  local t1 = (S[k + 1] and S[k + 1].t0) or M.END
  local d = t1 - s.t0; local t = T - s.t0; local u = t / d
  CUR_Y0 = SETS[s.set].y0; CUR_FLOOR = SETS[s.set].floor
  useSet(s.set)
  table.clear(used)
  for _, r in A:GetChildren() do resetJoints(r) end
  CUR_EMO = {}; for r in talkers do faceLevel(r, 0) end; table.clear(talkers)
  CUR_EMO = EMO[s.name:match("^%S+")] or {}
  SPIN = nil; workspace.Set_QuakeSite.Rubble.rock.Transparency = 0
  local cf, vfov, focus, o = s.fn(t, u, d, T)
  o = o or {}
  for _, who in { "BigBro", "King" } do
    local lv = talkLevel(i, who)
    if lv > 0 then mouth(who == "King" and workspace.King or rig(who), lv) end
  end
  for name in CUR_EMO do local r = A:FindFirstChild(name); if r and used[r] and not talkers[r] then mouth(r, 0) end end
  -- extras that wander into the near half of the lens get sent home (the subject sits at the focus distance)
  local fz = focus or 10
  for _, r in A:GetChildren() do
    local hrp = used[r] and r.Name ~= "Riko" and r.Name ~= "BigBro" and r:FindFirstChild("HumanoidRootPart")
    if hrp then
      local rel = hrp.Position - cf.Position; local along = rel:Dot(cf.LookVector)
      if along > -1 and along < fz * 0.6 and (rel - cf.LookVector * along).Magnitude < 2.2 * r:GetScale() then used[r] = nil end
    end
  end
  for _, r in A:GetChildren() do if not used[r] then park(r) else solve(r) end end
  if s.set == "throne" then solve(workspace.King) end
  if s.set == "surface" or s.set == "ending" then for _, r in workspace.Town_Robots:GetChildren() do solve(r) end end
  -- the corded bit in every shot with Riko (zaiyh: the worn pendant sat half inside his chest in B3a); it only turns in C11
  local rk = rig("Riko")
  if used[rk] or SPIN then used[P.DrillBit] = true; P.DrillBit:PivotTo(bitCF(rk)); hangBit(rk) end
  for _, p in P:GetChildren() do if not used[p] then park(p) end end
  -- never film from inside a wall or crate: if something solid sits between the subject and the lens, move in front of it
  if not o.noclip and s.set ~= "throne" then
    local aim = cf.Position + cf.LookVector * (focus or 10)
    rp.FilterDescendantsInstances = { A, P }
    local back = cf.Position - aim
    -- a ray never hits the part it starts in: if aim->camera hits something camera->aim does not, the camera is inside it
    local hit = workspace:Raycast(aim, back, rp)
    if hit and not (hit.Instance:IsA("BasePart") and hit.Instance.Transparency > 0.6) then
      local hc = workspace:Raycast(cf.Position, -back, rp)
      if not hc or hc.Instance ~= hit.Instance then
        cf = cf - cf.Position + (hit.Position - back.Unit * 0.4)
      end
    end
  end
  cf = handheld(cf, T)
  -- 9:16 frame on the viewport's long side: roll the camera 90 deg, set the viewport-vertical FOV to the frame's horizontal FOV
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, math.rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(math.rad(vfov) / 2) * 9 / 16))
  -- no DepthOfField or Blur in Studio: they blur near characters and kill anti-aliasing (know-how "Light")
  for _, e in Lighting:GetChildren() do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  M.view = { cf = cf, vfov = vfov }
  local base = require(SS.SetMoods).moods[SETS[s.set].mood].Exposure
  Lighting.ExposureCompensation = base + (SETS[s.set].exp or 0) + (o.exposure or 0)
  return string.format("%d %s %.2f", i, s.name, t)
end
-- tiled capture: the frame's own camera, unrolled, tilted up by p degrees, vertical FOV fov (studio_rec.py --tiles)
function M.tile(p, fov)
  cam.CFrame = M.view.cf * CFrame.Angles(math.rad(p), 0, 0); cam.FieldOfView = fov
  return string.format("%.4f", M.view.vfov)
end
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed
  settings().Rendering.EditQualityLevel = Enum.QualityLevel.Automatic
end
return M
