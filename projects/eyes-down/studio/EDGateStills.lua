-- Eyes Down look-gate stills for studio_rec.py (portrait 1080x1920, camera rolled 90 like the real shots):
-- 6 per set WITH the cast posed in it (stage 3 gate). workspace attribute GateSet picks the set:
-- street, class, behindgym, cafeteria.
-- usage: REC_POLISH=0 python scripts/roblox/studio_rec.py projects/eyes-down/studio/EDGateStills.lua <out> --frames 0,1,2,3,4,5
-- Not the shot plan: these frames only measure each set's look (tune_check / look_check) with people in it.
-- Helpers copied from projects/shield-summon/studio/GateStills.lua (same rigs, same solve).
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.EDMoods:Clone())
local CAST = SS.ED_Cast
local V, rad = Vector3.new, math.rad
local cam = workspace.CurrentCamera
local FACES = game:GetService("HttpService"):JSONDecode(SS.EDFaces.Value)   -- assets/roblox/talkfaces/eyesdown/ids.json
local FACEACC = { Eli = "Accessory (seriousboyfaceAccessory)", Nate = "Cute Freckle Face", Kemp = "Accessory (Meshes/kawaiAccessory)",
  Mom = "Anime Face Girl", LunchLady = "Anime Face" }
local SUNDIR = V(0.8421, 0.4862, -0.2334).Unit   -- sun.luau: the street sun (clock 8, lat 10)

---------------------------------------------------------------- rigs
local A = workspace:FindFirstChild("EDActors") or Instance.new("Folder"); A.Name = "EDActors"; A.Parent = workspace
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
  local p = V(x, g + 3 * s + (opt.dy or 0) * s, z)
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
local PRE = {}   -- face textures to preload before the first frame (a fresh TextureID rendered blank in frame 0)
local function face(r, who, emo)
  local id = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")]; if not id then return end
  local a = r:FindFirstChild(FACEACC[who]); local h = a and a:FindFirstChild("Handle")
  if h and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end
end
-- seated at a desk: seat top y, facing (tx, tz); hips 90, a breathing upper body (the Mixamo sitting clips slump)
local function sit(r, x, seatY, z, tx, tz, t)
  put(r, x, seatY + 2, z, tx, tz, { y = seatY, dy = -1.5 }); clip(r, "breathing_idle", t or 0); hips(r, 90)
end
-- eyes down: the town walks with heads bowed (every street wide, notes.md must-show)
local function eyesDown(r) head(r, -18, 0) end

---------------------------------------------------------------- sets
local VF = 44
local SETS = {}
-- STREET (32000,0,0): Eli walks the north sidewalk (z 13) toward the school (+X), heads-down townsfolk, the orange man
-- at the market, Mom on the porch, the crossing guard at the school crosswalk
SETS.street = { base = V(32000, 0, 0), mood = "street", stage = function()
  local O = V(32000, 0, 0)
  local e = actor("Eli"); put(e, O.X - 80, 3, 13, O.X + 40, 13); clip(e, "walk_in_place", 0.3); head(e, 8, 0); face(e, "Eli")   -- chin up: he is the one who notices, and his fringe clears his eyes
  local m = actor("Mom"); put(m, O.X - 105, 4, 28.4, O.X - 105, 0); clip(m, "breathing_idle", 1); face(m, "Mom", "happy")
  local o = actor("OrangeMan"); put(o, O.X - 12.5, 3, 17.4, O.X - 15, 9.5); clip(o, "talking_general", 0.5)   -- at the produce crates (x -10..-6)
  local g = actor("Guard"); put(g, O.X + 101, 3, 16, O.X + 101, 0); clip(g, "breathing_idle", 2); arm(g, "R", 80, 0)
  for i, w in { { "A1", -60, 12.2, 1 }, { "A2", -90, -12.6, -1 }, { "A3", -30, -13.4, -1 }, { "S1", -52, 13.8, 1 }, { "S3", 60, 13.2, 1 } } do
    local r = actor(w[1]); put(r, O.X + w[2], 3, w[3], O.X + w[2] + 40 * w[4], w[3]); clip(r, "walk_in_place", i * 0.37); eyesDown(r)
  end
end, cams = {
  { V = { -66, 4.8, 13.8 }, L = { -80, 4.3, 13 } },              -- Eli walking toward the lens, houses behind
  { V = { -112, 6, 6 }, L = { -60, 5, 12 } },                   -- down the block from his house: the whole street
  { V = { -76.6, 4.15, 11 }, L = { -80, 4.5, 13 }, f = 34 },      -- Eli medium, lens just under his eye line
  { V = { -15, 5.2, 9.5 }, L = { -10.5, 3.6, 18 } },             -- the orange man beside the produce crates, oranges on the right
  { V = { 90, 4.6, 5 }, L = { 106, 5, 20 } },                   -- crossing guard, school behind
  { V = { -100, 4.6, 17 }, L = { -105, 5, 28.4 }, f = 38 },      -- Mom on the porch, 3/4
} }
-- CLASS (35000,0,0): Mrs. Kemp at the board, the class seated facing -Z, Eli at the window seat, the empty desk, Nate
SETS.class = { base = V(35000, 0, 0), mood = "class", stage = function()
  local O = V(35000, 0, 0)
  local k = actor("Kemp"); put(k, O.X + 2.5, 3, -14.5, O.X + 2.5, 10); clip(k, "talking_general", 0.8); face(k, "Kemp", "happy_talk_1")
  local es = workspace.SetClassUS:GetAttribute("EliSeat")
  local e = actor("Eli"); sit(e, es.X, es.Y, es.Z, es.X, -40, 0.2); head(e, 8, 0); face(e, "Eli", "worried2")
  local ns = workspace.SetClassUS:GetAttribute("NateSeat")
  local n = actor("Nate"); sit(n, ns.X, ns.Y, ns.Z, ns.X, -40, 0.6); face(n, "Nate", "happy")
  local COLS, ROWS = { -14.5, -9.5, -4.5, 2.5, 7.5, 12.5 }, { -7, -1.5, 4, 9.5 }
  for i, d in { { 1, 2 }, { 1, 4 }, { 1, 5 }, { 2, 1 }, { 2, 3 }, { 2, 5 }, { 3, 4 }, { 3, 6 }, { 4, 2 }, { 4, 5 } } do
    local r = actor("S" .. i); sit(r, O.X + COLS[d[2]], 1.9, ROWS[d[1]] + 1.95, O.X + COLS[d[2]], -40, i * 0.41)
  end
end, cams = {
  { V = { 18, 6.5, 16 }, L = { -4, 4, -12 } },                  -- the room from the back corner, class + board
  { V = { -1, 4.6, 12 }, L = { 2.5, 4.8, -14.5 }, f = 40 },      -- Mrs. Kemp at the board, down the aisle between the rows
  { V = { -12.5, 4.0, 0.8 }, L = { -15.5, 4.0, 6.4 }, f = 36 },  -- Eli at the window seat, 3/4 front, lens under his eye line
  { V = { 6, 5.6, -15.5 }, L = { -4, 3.5, 6 } },                -- the class from the front (her view)
  { V = { -7, 4.8, -2 }, L = { -9.5, 3.4, 5 }, f = 40 },          -- the empty desk between Eli and Nate, from the aisle in front
  { V = { 0, 4.8, 16 }, L = { 2, 4.6, -15 } },                  -- down the middle aisle to Mrs. Kemp
} }
-- CAFETERIA (37000,0,0): the lunch lady behind the fish-stick pan (only her worried faces: her base face has fangs),
-- three kids in line facing -Z, Eli (facing the windows, +Z) and Nate at EliTable, diners at the other tables
SETS.cafeteria = { base = V(37000, 0, 0), mood = "cafeteria", stage = function()
  local O = V(37000, 0, 0)
  local ll = actor("LunchLady"); put(ll, O.X - 15.7, 3, -18.5, O.X - 15.7, 0); clip(ll, "talking_general", 0.3); face(ll, "LunchLady", "worried_talk_1")
  for i, x in { -11, -7.5, -4 } do local r = actor("S" .. i); put(r, O.X + x, 3, -12.6, O.X + x, -40); clip(r, "breathing_idle", i * 0.5) end
  local es, ns = workspace.SetCafeteria:GetAttribute("EliSeat"), workspace.SetCafeteria:GetAttribute("NateSeat")   -- stools 4.6 apart since 2026-12-19
  local e = actor("Eli"); sit(e, es.X, es.Y, es.Z, es.X, 40, 0.2); head(e, 8, 0); face(e, "Eli", "worried2")
  local n = actor("Nate"); sit(n, ns.X, ns.Y, ns.Z, ns.X, -40, 0.6); face(n, "Nate", "happy_talk_2")
  for i, d in { { -13, 9, 0, -1 }, { -13, 9, 4.6, 1 }, { -13, 1.5, 0, -1 }, { 13, 9, 0, 1 }, { 13, 1.5, 4.6, -1 }, { 13, 16.5, 0, -1 }, { -13, -6, -4.6, 1 } } do
    local r = actor(i <= 4 and ("S" .. (i + 3)) or ("A" .. (i - 4))); local z = d[2] + 2.4 * d[4]
    sit(r, O.X + d[1] + d[3], 1.9, z, O.X + d[1] + d[3], d[2] + O.Z, i * 0.37)
  end
end, cams = {
  { V = { 24, 8, 18 }, L = { -10, 3, -12 } },                     -- the whole hall from the +X corner
  { V = { -21, 4.8, -11 }, L = { -15.7, 4.6, -18.5 }, f = 40 },  -- the lunch lady from the tray end, the line to her left
  { V = { -1, 5.4, 8 }, L = { -13, 4.1, 16.5 }, f = 40 },          -- Eli and Nate face to face, 3/4 from the aisle, ~15 studs back (portrait is 23 deg wide)
  { V = { -10.8, 4.1, 17.4 }, L = { -13, 4.2, 14.1 }, f = 36 },   -- Eli over the trays, windows behind the lens
  { V = { -11, 4.3, 15.2 }, L = { -13, 4.2, 18.9 }, f = 36 },     -- Nate from Eli's side, windows behind him
  { V = { 0, 6, 20 }, L = { -8, 4, -16 } },                       -- from the window end back to the line
} }
-- BEHIND THE GYM (32000,0,0) pad x 190..212: Nate shaking, Eli asking one more time
SETS.behindgym = { base = V(32000, 0, 0), mood = "behindgym", stage = function()
  local O = V(32000, 0, 0)
  -- Nate's back to the gym wall beside the back door (x 190, z 84..88); Eli facing him from the open pad
  local n = actor("Nate"); put(n, O.X + 191.6, 3, 90.2, O.X + 195, 91); clip(n, "breathing_idle", 0.4); head(n, -12, 0); face(n, "Nate", "worried_talk_1")   -- nervously_look_around turned him away from Eli
  local e = actor("Eli"); put(e, O.X + 195, 3, 91, O.X + 191.6, 90.2); clip(e, "talking_question_one_hand", 0.2); head(e, 4, 0); face(e, "Eli", "worried2")
end, cams = {
  { V = { 207, 5.5, 100 }, L = { 193, 4, 90 } },                  -- wide from the fence corner: the gym wall, both kids
  { V = { 197.2, 4.9, 89.9 }, L = { 191.6, 4.4, 90.2 }, f = 36 }, -- over Eli's right shoulder onto Nate
  { V = { 190.5, 4.7, 91.3 }, L = { 195, 4.3, 91 }, f = 36 },     -- over Nate's right shoulder onto Eli, lens against the wall
  { V = { 206, 9, 104 }, L = { 193, 3, 89 } },                    -- high wide from the far corner, fence shadows on the pad
  { V = { 198, 4.4, 84 }, L = { 193.3, 4.2, 91 } },               -- two-shot from the front, the back door between them
  { V = { 195.6, 4.5, 88.8 }, L = { 191.6, 4.3, 90.2 }, f = 40 }, -- Nate close, scared
} }

local M = {}
local function set() return SETS[workspace:GetAttribute("GateSet") or "street"] end
function M.count() return #set().cams end
local CUR
function M.frame(i)
  local name = workspace:GetAttribute("GateSet") or "street"
  local s = set(); local c = s.cams[i + 1]
  Moods.apply(s.mood)
  local lu = workspace:FindFirstChild("ED_Lineup"); if lu then lu.Parent = SS end   -- the cast lineup parks out of the way
  if CUR ~= name then
    table.clear(used); s.stage(); CUR = name
    for _, r in A:GetChildren() do if not used[r] then r:PivotTo(CFrame.new(0, -900, 0)) else solve(r) end end
    s.stage()
    for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
    game:GetService("ContentProvider"):PreloadAsync(PRE); table.clear(PRE); task.wait(1)
  end
  local cf = CFrame.lookAt(s.base + V(unpack(c.V)), s.base + V(unpack(c.L)))
  local vf = c.f or VF
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  local sun = workspace:FindFirstChild("EDSun")   -- the skybox sun rides the lens (sun.luau): plain face, grin hidden
  if sun then sun.Anchor.Position = cf.Position + SUNDIR * 300; sun.Anchor.SunGui.Grin.ImageTransparency = 1 end
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, name, s.mood)   -- set= picks the REC_SETGRADE entry
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
