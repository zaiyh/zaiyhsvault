-- Shield Summon look-gate stills for studio_rec.py (portrait 1080x1920, camera rolled 90 like the real shots):
-- 6 per set WITH the cast posed in it (stage 3 gate). workspace attribute GateSet picks the set:
-- throne, street, guestroom, stairs, gate, cell, void.
-- usage: REC_POLISH=0 python scripts/roblox/studio_rec.py projects/shield-summon/studio/GateStills.lua <out> --frames 0,1,2,3,4,5
-- Not the shot plan: these frames only measure each set's look (tune_check / look_check) with people in it.
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.SSMoods:Clone())
local CAST, WEP = SS.SS_Cast, SS.SS_Weapons
local V, rad = Vector3.new, math.rad
local cam = workspace.CurrentCamera
local FACES = { King_happy = "rbxassetid://72414394496528", King_sad2 = "rbxassetid://111297124569783", King_shocked2 = "rbxassetid://136016335244842", King_talk_0 = "rbxassetid://89137065470208", King_talk_1 = "rbxassetid://85250304840905", King_talk_2 = "rbxassetid://133976214209939", King_worried2 = "rbxassetid://73628968765289", Theo_happy = "rbxassetid://93813668614939", Theo_sad2 = "rbxassetid://130410899318712", Theo_sad2_talk_0 = "rbxassetid://113225709504167", Theo_sad2_talk_1 = "rbxassetid://109477035518420", Theo_sad2_talk_2 = "rbxassetid://127132600384600", Theo_shocked2 = "rbxassetid://135667305999507", Theo_talk_0 = "rbxassetid://72886675139994", Theo_talk_1 = "rbxassetid://137971435274110", Theo_talk_2 = "rbxassetid://126228515817983", Theo_worried2 = "rbxassetid://113985378691347", Theo_worried2_talk_0 = "rbxassetid://83214473946481", Theo_worried2_talk_1 = "rbxassetid://121017832152670", Theo_worried2_talk_2 = "rbxassetid://101815430298059", Vera_happy = "rbxassetid://94766165860950", Vera_sad2 = "rbxassetid://102314066046511", Vera_sad2_talk_0 = "rbxassetid://83142940982570", Vera_sad2_talk_1 = "rbxassetid://74837925232451", Vera_sad2_talk_2 = "rbxassetid://80376262589756", Vera_shocked2 = "rbxassetid://104276095772362", Vera_shocked2_talk_0 = "rbxassetid://116616222440556", Vera_shocked2_talk_1 = "rbxassetid://70704548406276", Vera_shocked2_talk_2 = "rbxassetid://73764991712440", Vera_talk_0 = "rbxassetid://130274096201348", Vera_talk_1 = "rbxassetid://101479946474333", Vera_talk_2 = "rbxassetid://98779866371205", Vera_worried2 = "rbxassetid://71957549807194" }

---------------------------------------------------------------- rigs (same helpers as library/test/ActionTest.lua)
local A = workspace:FindFirstChild("SSActors") or Instance.new("Folder"); A.Name = "SSActors"; A.Parent = workspace
local used = {}
local function hash(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function rest(m) local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end; return c end
local function resetJoints(r) for _, m in r:GetDescendants() do if m:IsA("Motor6D") and m:GetAttribute("RestC0") then m.C0 = m:GetAttribute("RestC0") end end end
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
local function ground(x, z, y0)
  rp.FilterDescendantsInstances = { A }
  local r = workspace:Raycast(V(x, y0, z), V(0, -40, 0), rp)
  return r and r.Position.Y or y0 - 10
end
-- an actor: a clone of a cast member, one per key (k), reused between frames
local function actor(who, k)
  local key = k or who
  local r = A:FindFirstChild(key)
  if not r then r = CAST[who]:Clone(); r.Name = key; r.Parent = A end
  used[r] = true; resetJoints(r)
  return r
end
local function put(r, x, y0, z, tx, tz, opt)
  opt = opt or {}
  local s = r:GetScale()
  local g = opt.y or ground(x, z, y0)
  local p = V(x, g + 3 * s + (opt.dy or 0), z)
  r:PivotTo(CFrame.lookAt(p, V(tx, p.Y, tz)))
  return p
end
local function clip(r, name, t) R.clip(r, name, (t or 0) + hash(r.Name) * 5) end
local function arm(r, side, up, out)
  local m = joint(r, side == "R" and "Right Shoulder" or "Left Shoulder"); local sg = side == "R" and 1 or -1
  m.C0 = rest(m) * CFrame.Angles(0, 0, rad(up) * sg) * CFrame.Angles(-rad(out or 0) * sg, 0, 0); m.Transform = CFrame.identity
end
local function bend(r, fwd, turn) local m = joint(r, "RootJoint"); m.C0 = rest(m) * CFrame.Angles(-rad(fwd or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity end
local function head(r, up, turn) local m = joint(r, "Neck"); m.C0 = rest(m) * CFrame.Angles(-rad(up or 0), 0, rad(turn or 0)); m.Transform = CFrame.identity end
local function hips(r, a)
  for n, sg in { ["Right Hip"] = 1, ["Left Hip"] = -1 } do local m = joint(r, n); m.C0 = rest(m) * CFrame.Angles(0, 0, rad(a) * sg); m.Transform = CFrame.identity end
end
local function solve(r)
  local root = r:FindFirstChild("HumanoidRootPart"); if not root then return end
  if not r:GetAttribute("AllAnchored") then
    for _, p in r:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true end end
    r:SetAttribute("AllAnchored", true)
  end
  local js = {}
  for _, j in r:GetDescendants() do
    if (j:IsA("JointInstance") or j:IsA("WeldConstraint")) and j.Part0 and j.Part1 and j.Part0:IsDescendantOf(r) and j.Part1:IsDescendantOf(r) then js[#js + 1] = j end
  end
  local wo = {}
  -- weld offsets are taken ONCE (fresh clone = rest pose) and kept: re-reading them every frame let one bad frame
  -- stick, and shoes drifted off the legs (zaiyh V2: "models coming off the characters")
  for _, j in js do if j:IsA("WeldConstraint") then
    local o = j:GetAttribute("Off"); if not o then o = j.Part0.CFrame:ToObjectSpace(j.Part1.CFrame); j:SetAttribute("Off", o) end
    wo[j] = o end end
  local done, changed = { [root] = true }, true
  while changed do
    changed = false
    for _, j in js do
      local a, b = j.Part0, j.Part1
      local off = j:IsA("WeldConstraint") and wo[j] or (j.C0 * (j:IsA("Motor6D") and j.Transform or CFrame.identity) * j.C1:Inverse())
      if done[a] and not done[b] then b.CFrame = a.CFrame * off; done[b] = true; changed = true
      elseif done[b] and not done[a] then a.CFrame = b.CFrame * off:Inverse(); done[a] = true; changed = true end
    end
  end
end
local function limbCF(r, part)
  local hrp = r.HumanoidRootPart; local rj = joint(r, "RootJoint")
  local torso = hrp.CFrame * rj.C0 * rj.Transform * rj.C1:Inverse()
  if part == "Torso" then return torso end
  local n = ({ ["Right Arm"] = "Right Shoulder", ["Left Arm"] = "Left Shoulder" })[part]
  local m = r.Torso[n]
  return torso * m.C0 * m.Transform * m.C1:Inverse()
end
-- a weapon in a hand: pivot (the grip) at the fist; off turns it (default: +Y out of the fist along the forearm's front)
local P = workspace:FindFirstChild("SSProps") or Instance.new("Folder"); P.Name = "SSProps"; P.Parent = workspace
local function prop(name, k)
  local key = name .. (k or "")
  local m = P:FindFirstChild(key)
  if not m then m = WEP[name]:Clone(); m.Name = key; m.Parent = P end
  used[m] = true; return m
end
local function hold(r, name, side, off, k)
  local s = r:GetScale()
  local m = prop(name, k)
  m:PivotTo(limbCF(r, side == "L" and "Left Arm" or "Right Arm") * CFrame.new(0, -0.95 * s, 0) * (off or CFrame.Angles(rad(-90), 0, 0)))
  return m
end
local function onBack(r, name, off, k) local m = prop(name, k); m:PivotTo(limbCF(r, "Torso") * (off or CFrame.new(0, 0.9, 0.6))); return m end
-- faces: the face accessory's texture (Vera's is "Accessory (Blue Girl)")
local function face(r, who, emo)
  local id = FACES[who .. "_" .. emo]; if not id then return end
  for _, a in r:GetChildren() do
    if a:IsA("Accessory") and (a.Name == "Accessory (Face)" or a.Name == "Accessory (Blue Girl)") then
      local h = a:FindFirstChild("Handle")
      local mesh = h and (h:FindFirstChildOfClass("SpecialMesh"))
      if h and h:IsA("MeshPart") then h.TextureID = id elseif mesh then mesh.TextureId = id end
    end
  end
end

---------------------------------------------------------------- weapon poses
local function swordUp(r, k) arm(r, "R", 25, 6); hold(r, "Sword", "R", CFrame.Angles(rad(-30), 0, 0), k) end   -- held low, blade up and a little forward (-90 about X = blade straight forward)
local function spearUp(r, k) arm(r, "R", 18, 8); hold(r, "Spear", "R", CFrame.identity, k) end   -- upright beside him
local function bowHeld(r, k) arm(r, "L", 20, 8); hold(r, "Bow", "L", CFrame.Angles(0, rad(90), 0), k); onBack(r, "Quiver", CFrame.new(0.55, 1.2, 0.85) * CFrame.Angles(0, 0, rad(-28)), k) end   -- quiver off the shoulder, clear of the long hair
local function shieldArm(r, k, glow)   -- forearm raised in front, shield face and gem toward the lens (side-on it read as a plank)
  arm(r, "L", 60, -6)   -- forearm a little below level so the rim stays under his chin; face tilted back up to the lens
  local m = hold(r, "Shield", "L", CFrame.new(0, 0.45, 0) * CFrame.Angles(rad(-60), 0, 0), k)
  m.GemCore.GemLight.Brightness = glow or 0
  m.GemCore.Color = (glow or 0) > 0 and Color3.fromRGB(60, 255, 120) or Color3.fromRGB(25, 140, 60)   -- a deep green glint until it hums (clue 1)
end

---------------------------------------------------------------- sets
local VF = 44   -- vertical fov of the portrait frame (story wides 38-50); tighter cams pass f
local SETS = {}
-- THRONE (20000,0,0): heroes on the circle (z -30), King on the throne, Vera on the dais, knights line the carpet
SETS.throne = { mood = "throne", stage = function()
  local O = V(20000, 0, 0)
  local H = { { "Sword", -4.5 }, { "Spear", -1.5 }, { "Theo", 1.5 }, { "Bow", 4.5 } }
  for _, h in H do local r = actor(h[1]); put(r, O.X + h[2], 6, -30, O.X + h[2] * 0.6, -69); clip(r, h[1] == "Theo" and "nervously_look_around" or "breathing_idle", 1) end
  swordUp(A.Sword); spearUp(A.Spear); bowHeld(A.Bow); shieldArm(A.Theo)
  face(A.Theo, "Theo", "worried2")
  local king = actor("King"); put(king, O.X, 10, -69.3, O.X, 0, { y = 6.5, dy = -1.5 }); clip(king, "breathing_idle", 2); hips(king, 90)   -- upright seat (the Mixamo sitting clips slump forward onto tables)
  face(king, "King", "talk_1")
  local vera = actor("Vera"); put(vera, O.X + 4.5, 10, -66, O.X + 1, -30); clip(vera, "breathing_idle", 0); face(vera, "Vera", "happy")
  for i, z in { -12, -2, 8, 18, 28, 38 } do
    for _, s in { -1, 1 } do local r = actor("Knight", "Knight" .. i .. s); put(r, O.X + s * 6.5, 6, z, O.X, z); clip(r, "breathing_idle", i)
      arm(r, "R", 15, 6); hold(r, "Spear", "R", CFrame.identity, "K" .. i .. s) end
  end
  for i, x in { -11, 11 } do local r = actor("Maid" .. i); put(r, O.X + x, 6, -48, O.X, -30); clip(r, "breathing_idle", i) end
end, cams = {
  { V = { -9, 4.6, -44 }, L = { 1, 4.4, -30 }, f = 48 },  -- frame 0: the four heroes lined up, weapons in hand, hall behind
  { V = { 0, 7, 60 }, L = { 0, 7, -40 } },             -- the whole hall from the entrance, knights lining the carpet
  { V = { 3, 5.2, -38 }, L = { 0, 7, -68 } },          -- over the heroes to the King on the throne, burning villages
  { V = { -13, 4.6, -20 }, L = { 1, 4, -31 } },        -- three-quarter on the line from the left aisle
  { V = { 2.5, 4.4, 16 }, L = { -5, 4, -14 }, f = 38 },  -- knights down the carpet
  { V = { 4, 4.7, -37.5 }, L = { 1.5, 4.8, -30 }, f = 34 }, -- Theo medium, shield on his arm
} }
-- STREET (22000,0,0): Theo walking home along the north pavement (z 9.5) toward +X
SETS.street = { mood = "street", stage = function()
  local r = actor("Theo"); put(r, 22000 + 4, 5, 9.5, 22000 + 40, 9.5); clip(r, "walk_in_place", 0.3); face(r, "Theo", "talk_0")
end, cams = {
  { V = { 0, 4.4, 0 }, L = { 6, 4, 9.5 } },
  { V = { -12, 4.6, 9.5 }, L = { 6, 4.2, 9.5 } },
  { V = { 18, 4.4, 4 }, L = { 4, 4, 9.5 }, f = 38 },
  { V = { -20, 6, -4 }, L = { 10, 5, 12 } },
  { V = { 10, 4.6, 7 }, L = { 4, 4.4, 9.5 }, f = 34 },
  { V = { 40, 6, -2 }, L = { 0, 6, 10 } },
} }
-- GUESTROOM (23000,40,0): Theo and Vera at the table (chairs at x -7.7 / -1.3, z -5), Vera sewing his torn sleeve
SETS.guestroom = { mood = "guestroom", stage = function()
  local O = V(23000, 40, 0)
  local t = actor("Theo"); put(t, O.X - 7.7, 46, -5, O.X, -5, { y = O.Y + 2.05, dy = -1.5 }); clip(t, "breathing_idle", 1); hips(t, 90); face(t, "Theo", "happy")
  local v = actor("Vera"); put(v, O.X - 1.3, 46, -5, O.X - 9, -5, { y = O.Y + 2.05, dy = -1.5 }); clip(v, "breathing_idle", 0.5); hips(v, 90); arm(v, "R", 55, -12); arm(v, "L", 50, -14); head(v, -10, 0); face(v, "Vera", "talk_1")   -- sewing in her lap
  -- his shield leans on the wall by his chair, the gem faintly lit (clue 1)
  local sh = prop("Shield", "Lean"); sh:PivotTo(CFrame.new(O + V(-11.6, 1.9, -7.5)) * CFrame.Angles(0, rad(-90), 0) * CFrame.Angles(rad(-12), 0, 0)); sh.GemCore.GemLight.Brightness = 0.35
end, cams = {
  { V = { -4.5, 6, 8 }, L = { -4.5, 3.6, -5 } },
  { V = { 8, 6, 6 }, L = { -6, 3.5, -5 } },
  { V = { 2, 5.2, -2 }, L = { -7.7, 4.2, -5 }, f = 34 },
  { V = { -9, 4.4, 1 }, L = { -1.3, 4, -5 }, f = 36 },
  { V = { 10, 7, -8 }, L = { -10, 4, 0 } },
  { V = { -11, 5, 6 }, L = { 2, 4, -8 } },
} }
-- STAIRS (24000,30,0): Vera leads Theo down the long hall toward the tower
SETS.stairs = { mood = "stairs", stage = function()
  local O = V(24000, 30, 0)
  local v = actor("Vera"); put(v, O.X - 1, 36, -6, O.X - 1, -40); clip(v, "walk_in_place", 0.2); face(v, "Vera", "talk_0")
  local t = actor("Theo"); put(t, O.X + 1.6, 36, -1, O.X + 1, -40); clip(t, "walk_in_place", 0.6); face(t, "Theo", "worried2")
end, cams = {
  { V = { 3, 4.6 + 30, -22 }, L = { 0, 4 + 30, -2 } },
  { V = { 4, 4.8 + 30, 36 }, L = { -1, 4 + 30, -20 } },
  { V = { -2.6, 4.9 + 30, -14 }, L = { -1, 4.8 + 30, -6 }, f = 38 },
  { V = { 5, 6 + 30, 14 }, L = { -2, 4 + 30, -6 } },
  { V = { 0, 4 + 30, -34 }, L = { 0, 4 + 30, 0 }, f = 38 },
  { V = { -5, 4.6 + 30, 4 }, L = { 2, 4 + 30, -14 } },
} }
-- GATE (26000,0,0): two guards drag Theo out under the portcullis toward the town; townsfolk watch
SETS.gate = { mood = "gate", stage = function()
  local O = V(26000, 0, 0)
  local t = actor("Theo"); put(t, O.X, 5, 16, O.X, 60); clip(t, "walk_in_place", 0.4); bend(t, 12, 0); head(t, -20, 0); face(t, "Theo", "sad2")
  for _, s in { -1, 1 } do local g = actor("Knight", "Guard" .. s); put(g, O.X + s * 1.9, 5, 15.6, O.X + s * 1.9, 60); clip(g, "walk_in_place", 0.1 * s)
    arm(g, s < 0 and "L" or "R", 55, -30) end   -- each guard's inner hand gripping his arm
  local crowd = { { "Maid1", -5.5, 30 }, { "Maid2", 5.5, 34 }, { "Maid1", -6, 44, "Wife" }, { "Knight", 6, 26, "Watch" }, { "Maid2", -5, 50, "Girl" }, { "Knight", 5.8, 48, "Watch2" } }
  for i, c in crowd do local r = actor(c[1], c[4]); put(r, O.X + c[2], 5, c[3], O.X, 18); clip(r, i % 2 == 0 and "yelling" or "standing_arguing", i) end
end, cams = {
  { V = { 1, 4.6, 34 }, L = { 0, 5, 14 } },
  { V = { 3, 5, 48 }, L = { 0, 8, 0 } },
  { V = { -3.5, 4.8, 25 }, L = { 0, 4.6, 16 }, f = 38 },
  { V = { 0, 4.6, 6 }, L = { 0, 4.6, 40 } },
  { V = { 6.5, 5, 22 }, L = { -4, 4.5, 34 } },
  { V = { -3, 9, 70 }, L = { 0, 6, 10 } },
} }
-- CELL (25000,0,0): Theo sits on the cot in the last cell (x -4..8, z -12..0), head down; the torch down the corridor
-- cell: Theo sits up on the cot with his legs along it (legs toward the lens showed the pale shoe soles)
local function cellStage(void)
  local O = V(25000, 0, 0)
  local plug = workspace.SetCellVoid.CellTheo.Crack.Plug
  for _, d in plug:GetDescendants() do if d:IsA("BasePart") and d.Name ~= "Leak" then d.Transparency = void and 1 or 0 end end
  local t = actor("Theo")
  if void then put(t, O.X + 2, 3, -7.5, O.X + 2, -40); clip(t, "breathing_idle", 0); face(t, "Theo", "shocked2")
  else put(t, O.X + 1.4, 3, -10.4, O.X + 10, -10.4, { y = O.Y + 1.6, dy = -1.5 }); clip(t, "breathing_idle", 0); hips(t, 90); bend(t, 14, 0); head(t, -22, 0); face(t, "Theo", "sad2") end
  local sh = prop("Shield", "Cell"); sh:PivotTo(CFrame.new(O + V(-2.6, 1.8, -10.8)) * CFrame.Angles(rad(-14), rad(180), 0)); sh.GemCore.GemLight.Brightness = void and 0.6 or 0.25
end
SETS.cell = { mood = "cell", stage = function() cellStage(false) end, cams = {
  { V = { 2, 4.6, 6 }, L = { 2, 3, -10 } },
  { V = { -16, 4.6, 5 }, L = { 6, 3.6, -2 } },
  { V = { 4.5, 3.8, -4 }, L = { 1.6, 3.4, -10.4 }, f = 40 },
  { V = { 10, 5, 4 }, L = { -10, 3.6, -4 } },
  { V = { 6.5, 4, -2 }, L = { 0, 4, -11 } },
  { V = { -30, 5, 5 }, L = { 0, 4, 4 } },
} }
SETS.void = { mood = "cellvoid", stage = function() cellStage(true) end, cams = {
  { V = { 2, 4.6, 5 }, L = { 2, 4.6, -30 } },
  { V = { 2.6, 4.4, -22 }, L = { 2, 4, -7 }, f = 40 },
  { V = { 6, 4.2, -1 }, L = { 0, 5, -20 } },
  { V = { 4, 4.6, -11.5 }, L = { 2, 4.6, -7.5 }, f = 40 },
  { V = { 2, 10, -60 }, L = { 2, 4, -10 } },
  { V = { 6, 4.6, 2 }, L = { -2, 5, -40 } },
} }

local M = {}
local function set() return SETS[workspace:GetAttribute("GateSet") or "throne"] end
function M.count() return #set().cams end
local CUR
function M.frame(i)
  local name = workspace:GetAttribute("GateSet") or "throne"
  local s = set(); local c = s.cams[i + 1]
  Moods.apply(s.mood)
  -- the throne-room lineup from the cast sheet stands on the circle: park it while these stills run
  local lu = workspace:FindFirstChild("SS_Lineup"); if lu then lu.Parent = SS end
  if CUR ~= name then
    table.clear(used); s.stage(); CUR = name
    for _, r in A:GetChildren() do if not used[r] then r:PivotTo(CFrame.new(0, -900, 0)) else solve(r) end end
    for _, m in P:GetChildren() do if not used[m] then m:PivotTo(CFrame.new(0, -900, 0)) end end
    s.stage()   -- again, now every rig is solved: held props follow the posed hands
    for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  end
  local base = ({ throne = V(20000, 0, 0), street = V(22000, 0, 0), guestroom = V(23000, 40, 0), stairs = V(24000, 0, 0),
    gate = V(26000, 0, 0), cell = V(25000, 0, 0), void = V(25000, 0, 0) })[name]
  local cf = CFrame.lookAt(base + V(unpack(c.V)), base + V(unpack(c.L)))
  local vf = c.f or VF
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, name, s.mood)   -- set= picks the REC_SETGRADE entry
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
