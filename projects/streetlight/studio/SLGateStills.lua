-- Streetlight look-gate stills for the recorder (portrait, camera rolled 90 like the real shots): 6 per set WITH the
-- cast posed in it (stage 3 gate). workspace attribute GateSet picks the set: lane, kitchen, hall, dinner.
-- Not the shot plan: these frames only measure each set's look (tune_check / look_check) with people in it.
-- Helpers copied from projects/one-more-second/studio/OMSGateStills.lua (same rigs, same solve).
-- All positions are PLAN coordinates (x east, z north); Roblox X = 52000 - x.
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.SLMoods:Clone())
local CAST = SS.SL_Cast
local V, rad = Vector3.new, math.rad
local cam = workspace.CurrentCamera
local FACES = game:GetService("HttpService"):JSONDecode(SS.EDFaces.Value)   -- assets/roblox/talkfaces/eyesdown/ids.json
local FACEACC = { Eli = "Accessory (seriousboyfaceAccessory)", Nate = "Cute Freckle Face", Kemp = "Accessory (Meshes/kawaiAccessory)",
  Mom = "Anime Face Girl", LunchLady = "Anime Face", Mia = "Accessory (Blue Girl)" }
-- The boy wears Eli's head, so he gets all of Eli's One More Second faces (assets/roblox/talkfaces/oms/ids.json; zaiyh 2026-12-23:
-- "the facial expressions need to match the scene"). The Eyes Down Eli_shocked2 / worried2 keep his half-shut eyes: not used here.
for k, v in { Eli_alarm = "rbxassetid://104596868863313", Eli_awe = "rbxassetid://89053471034783", Eli_dread = "rbxassetid://119723474246698", Eli_flat = "rbxassetid://83424363856257", Eli_glad = "rbxassetid://75717031679551", Eli_glad_talk = "rbxassetid://108477691187943", Eli_grin = "rbxassetid://83250187734045", Eli_hurt = "rbxassetid://108080458349038", Eli_numb = "rbxassetid://139934072477724", Eli_smile = "rbxassetid://80271333612496", Eli_strain = "rbxassetid://88611801884295", Eli_tear = "rbxassetid://104388810945623", Eli_worry = "rbxassetid://112235815289977", Eli_worry_talk = "rbxassetid://108895555088186" } do FACES[k] = v end

-- Mr. Pike is the One More Second teacher re-dressed; that face had no emotion set. Drawn from his own face texture
-- by projects/streetlight/studio/pike_faces.py (ids: assets/roblox/talkfaces/streetlight/ids.json). Pike_ alone = his own stern face.
for k, v in { Pike_ = "rbxassetid://106061474953489", Pike_tired = "rbxassetid://91811929147185", Pike_tired_talk = "rbxassetid://70902907199637", Pike_relief = "rbxassetid://79374194689881", Pike_relief_shut = "rbxassetid://138867928103488", Pike_relief_talk = "rbxassetid://122973827571644" } do FACES[k] = v end

---------------------------------------------------------------- rigs
local A = workspace:FindFirstChild("SLActors") or Instance.new("Folder"); A.Name = "SLActors"; A.Parent = workspace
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
-- Every face texture is held by a Decal in the place and loaded before the first frame. Preloading the id strings
-- alone left a face blank grey on the first frames that used it (2026-12-23: new emotion faces, s5-s7 stills).
local function preFaces()
  local CP = game:GetService("ContentProvider")
  local f = workspace:FindFirstChild("SLFacePre"); if f then f:Destroy() end
  f = Instance.new("Part"); f.Name = "SLFacePre"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Size = V(1, 1, 1); f.Transparency = 1
  f.CFrame = CFrame.new(0, -950, 0)
  local list, bad = {}, {}
  for k, v in FACES do local d = Instance.new("Decal"); d.Name = k; d.Texture = v; d.Parent = f; list[#list + 1] = d end
  f.Parent = workspace
  CP:PreloadAsync(list, function(id, st) if st ~= Enum.AssetFetchStatus.Success then bad[#bad + 1] = id .. " " .. st.Name end end)
  local t = os.clock(); while CP.RequestQueueSize > 0 and os.clock() - t < 8 do task.wait() end
  task.wait(1)
  workspace:SetAttribute("SLFaceBad", table.concat(bad, "; "))
  if #bad > 0 then warn("faces not loaded: " .. table.concat(bad, "; ")) end
end
-- seated at a desk: seat top y, facing (tx, tz); hips 90, a breathing upper body (the Mixamo sitting clips slump)
local function sit(r, x, seatY, z, tx, tz, t)
  put(r, x, seatY + 2, z, tx, tz, { y = seatY, dy = -1.5 }); clip(r, "breathing_idle", t or 0); hips(r, 90)
end


---------------------------------------------------------------- sets
local function Wp(x, z, y) return V(52000 - x, y or 0, z) end
FACEACC.Boy = FACEACC.Eli; FACEACC.Mum = FACEACC.Mom
local function bface(r, emo) local a = r:FindFirstChild(FACEACC.Eli); local id = FACES["Eli_" .. emo]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
FACEACC.Pike = "Accessory (Meshes/nladeAccessory)"
local function pface(r, emo) local a = r:FindFirstChild(FACEACC.Pike); local id = FACES["Pike_" .. (emo or "")]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
local function mface(r, emo) local a = r:FindFirstChild(FACEACC.Mom); local id = FACES["Mom_" .. emo]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
----------------------------------------------------------------- fireflies: the small lights in the air (living world)
-- tune_check 2026-12-24: Old Souls shows 40-70 small lights a frame; our close shots in the town showed 0-11 (no sky,
-- no bulbs in frame). A drift of fireflies BEHIND whoever the lens looks at (never between the lens and a face), fixed
-- in the world for the length of a shot: p, l = where the shot's lens starts and what it looks at (constants of the
-- shot, so the lens moves past them properly). Each one slides sideways with T and wraps outside the frame.
local FLIES, FLYH
local FIREFLIES = false   -- OFF (2026-12-24 night): at the size that keeps them off faces they are 3-5 px specks that read as dust, and zaiyh never asked for them; true brings them back in every shot that calls fireflies()
-- Fireflies over the gardens and the road: small warm lights behind the subject, drifting sideways (2026-12-24: the
-- street's close shots had no small lights at all; Old Souls' frames carry stars, sparks and lit details).
-- They keep to a band from knee height to just over head height, sit BEHIND the look target l, and one that would be
-- inside or behind a wall is pulled along its own sight line to just in front of the wall (same place and size on screen).
local function fireflies(T, p, l, vfov, floorY, span)   -- span = how deep the drift is behind l
  if not FIREFLIES then local f = workspace:FindFirstChild("SLFireflies"); if f then f:Destroy() end; return end
  if not FLIES then
    local f = workspace:FindFirstChild("SLFireflies"); if f then f:Destroy() end
    f = Instance.new("Folder"); f.Name = "SLFireflies"; f.Parent = workspace; FLIES = {}; FLYH = {}
    local rnd = Random.new(4107)   -- NOT hash("ff" .. i): that hash moves by a millionth between neighbouring names, and all of them sat in one clump
    for i = 1, 40 do
      FLYH[i] = { rnd:NextNumber(), rnd:NextNumber(), rnd:NextNumber(), rnd:NextNumber() }
      local q = Instance.new("Part"); q.Name = "Firefly"; q.Shape = Enum.PartType.Ball; q.Material = Enum.Material.Neon
      q.Color = Color3.fromRGB(255, 230, 120); q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CanTouch = false; q.CastShadow = false
      q.Parent = f; FLIES[i] = q
    end
  end
  local fw = Vector3.new(l.X - p.X, 0, l.Z - p.Z); local D = fw.Magnitude; fw = fw.Unit
  local rt = Vector3.new(-fw.Z, 0, fw.X)
  span = span or 9
  local th = 1.25 * math.tan(rad(vfov or 44) / 2) * 9 / 16      -- a quarter wider than the frame at each one's own distance
  local y0 = (floorY or 9.2) + 0.5
  for i, q in FLIES do
    local h1, h2, h3, h4 = FLYH[i][1], FLYH[i][2], FLYH[i][3], FLYH[i][4]
    local dep = D + 0.6 + span * h2 + 0.4 * math.sin(T * 0.5 + i)
    local lat = ((h1 + ((i % 2 == 0) and 1 or -1) * T * (0.012 + 0.014 * h4)) % 1 - 0.5) * 2 * th * dep
    local pos = Vector3.new(p.X, y0 + 4.8 * h3 + 0.3 * math.sin(T * 0.9 + i * 1.7), p.Z) + fw * dep + rt * lat
    local d = pos - p; local hit = workspace:Raycast(p, d)
    if hit then
      local k = ((hit.Position - p).Magnitude - 0.35) / d.Magnitude
      if k * dep >= D + 0.5 then pos = p + d * k; dep = dep * k else pos = nil end   -- hidden behind the subject: park it
    end
    if pos then
      local sz = dep * (0.0034 + 0.0018 * h4)                                 -- the same few pixels at any distance
      q.Size = Vector3.new(sz, sz, sz); q.Position = pos
    else q.Position = Vector3.new(0, -940, 0) end
  end
end
local function firefliesOff() if FLIES then for _, q in FLIES do q.Position = Vector3.new(0, -940, 0) end end end

local VF = 44
local SETS = {}
-- stand an actor: plan x, z, looking at plan tx, tz; y0 = a height above the floor there and under any ceiling
local function at(who, x, z, tx, tz, y0, cl, t, key) local r = actor(who, key); put(r, 52000 - x, y0, z, 52000 - tx, tz); clip(r, cl or "breathing_idle", t or 0); return r end
local function seat(who, x, z, tx, tz, y0, t) local r = actor(who); local sy = ground(52000 - x, z, y0); sit(r, 52000 - x, sy, z, 52000 - tx, tz, t); return r end

SETS.lane = { mood = "wick", stage = function()
  -- the look stills measure the street AS BUILT: the first scene's lamp() scales Lamp_7's lights (it left them 1.5x
  -- brighter when it finished, and the same grade then read contrast 0.266 instead of 0.262), so put them back first
  local wk = workspace:FindFirstChild("Wickham"); local l7 = wk and wk.Lamps:FindFirstChild("Lamp_7")
  if l7 then for _, d in l7:GetDescendants() do
    if d:IsA("Light") then local b0 = d:GetAttribute("B0"); if b0 then d.Brightness = b0 end; d.Enabled = true
    elseif d:IsA("BasePart") and d:GetAttribute("C0") then d.Color = d:GetAttribute("C0"); d.Material = Enum.Material[d:GetAttribute("M0") or "Neon"] end
  end end
  for _, n in { "Key7", "Spill" } do local q = workspace:FindFirstChild(n, true); if q then q:Destroy() end end
  local b = at("Boy", -4.5, 145.1, -10, 147.2, 16, "breathing_idle", 0.2); head(b, 24, 0); bface(b, "worry")   -- at the road's edge under his own lamp (Lamp_7 at -10, 147.2), looking up at it
  at("Carter", 2.5, 118, 2.5, 220, 16, "walk_in_place", 0.3); at("Widow", -6.6, 99, 0, 99, 14, "breathing_idle", 0.6)
  at("Baker2", 6.4, 131, 0, 140, 16, "talking_general", 0.4); at("LaneKid1", 3.6, 163, 3.6, 100, 16, "run_in_place", 0.2); at("LaneKid2", 5.4, 166, 5.4, 100, 16, "run_in_place", 0.7)
end, cams = {
  { V = { -1.5, 11.6, 137.2 }, L = { -4.9, 12.9, 150 } },       -- the boy at the road's edge, the west row and its lamps running north behind him
  { V = { -9.3, 12.3, 148.0 }, L = { -4.5, 12.7, 145.1 } },      -- the boy, lens under his eye line
  { V = { -0.4, 10.4, 142.6 }, L = { -10, 20, 147.2 } },         -- up at his lamp past him
  { V = { 0, 10.5, 96 }, L = { 0, 15, 230 } },                  -- up Lamp Street to the works
  { V = { 2, 15, 196 }, L = { -2, 9, 110 } },                   -- back down the street
  { V = { 5, 12.6, 141 }, L = { -12, 13.5, 148 } },             -- number 7 and its lamp, the boy on the road
} }
-- Kitchen and dining room in each house's own coordinates (lx along the front wall, lz into the room from the street):
-- kitchen plan x = -22.5 - lz, z = 150 - lx; dining room plan x = -23.5 - lz, z = 131 - lx; both floors at y 9.42.
-- The stills are the plan's own angles (s8 from the back corner, s9 the counter insert, s10 behind Mum to the boy).
SETS.kitchen = { mood = "kitchen", stage = function()
  local m = at("Mum", -19.7, 147.6, -10, 147.6, 14, "breathing_idle", 0.3); bend(m, 10, 0); arm(m, "R", 38, -26); arm(m, "L", 38, -26); head(m, -14, 0); mface(m, "flat")   -- at the counter under the window, both hands at the lunchbox, eyes down
  local b = at("Boy", -18.9, 153.2, -19.7, 147.6, 14, "breathing_idle", 0.6); bface(b, "worry")                                                                -- just inside the front door, watching her
end, cams = {
  { V = { -17.3, 13.3, 144.7 }, L = { -18.2, 11.8, 148.1 }, f = 46 },  -- s9: from the window end of the counter back at her hands, the bread and the open lunchbox; her lower face at the top
  { V = { -24.0, 13.12, 145.1 }, L = { -18.9, 12.72, 151.6 }, f = 60 },  -- s10: past Mum's back to the boy by the door
  { V = { -27.4, 13.62, 153.9 }, L = { -18.5, 12.62, 148.4 } },          -- s8: from the back corner to the counter and the window
  { V = { -20.4, 12.82, 149.6 }, L = { -18.9, 13.1, 153.2 } },           -- the boy watching her
  { V = { -18.9, 13.02, 151.0 }, L = { -27.1, 12.72, 147.0 } },          -- across the kitchen to the range: kettle, pan, fire door
  { V = { -25.5, 13.2, 147.5 }, L = { -23.7, 12.6, 153.5 } },            -- the table set for one, the shelf, the coats
} }
SETS.hall = { mood = "hall", stage = function()
  local b = at("Boy", -1, 252.5, -1, 258, 22, "breathing_idle", 0.2); head(b, 14, 0); bface(b, "awe")
  local pc = workspace.Wickham.Hall.WorksInside.PikeCorner; local a = pc:GetAttribute("SeatAt"); local p = actor("Pike")   -- in his armchair, as the story first shows him
  sit(p, a.X, a.Y - 4.42 * 1.22 / 2 + pc:GetAttribute("SeatY"), a.Z + 0.25, a.X, a.Z + 10, 0.7); head(p, 4, -24)
end, cams = {
  { V = { -1, 19.6, 244.5 }, L = { -1, 21.5, 256 } },            -- from behind the boy to the wall of switches
  { V = { -5.2, 18.9, 255.7 }, L = { -1.1, 19.0, 252.5 } },      -- the boy's face lit by the bulbs
  { V = { -6.4, 19.4, 249.6 }, L = { -10.0, 18.7, 243.8 }, f = 46 },      -- Mr. Pike by his chair and window
  { V = { 5.8, 21.6, 243.6 }, L = { -5, 19.4, 256 } },               -- diagonal across the hall
  { V = { 6.5, 18.2, 253 }, L = { 9.8, 17.5, 256.5 }, f = 42 },         -- the old unnamed switch
  { V = { -4.2, 19.6, 254.6 }, L = { -9.8, 17.9, 244.6 }, f = 58 },     -- Mr. Pike's corner: chair, blanket, mug, stove (s30-s34)
} }
-- Mr. Pike's faces at s50's size (C, near front): his own, then the five drawn ones. Stage 4: every emotion face is
-- checked in a recorded close-up before a shot uses it.  sh gate_set.sh pikefaces raw
local PIKE
local function pk(emo) return function() pface(PIKE, emo); game:GetService("ContentProvider"):PreloadAsync(PRE); table.clear(PRE); task.wait(0.4) end end
SETS.pikefaces = { mood = "hall", stage = function()
  PIKE = at("Pike", -7.5, 249, -1, 252.5, 22, "breathing_idle", 0.7)
  for _, e in { "", "tired", "tired_talk", "relief", "relief_shut", "relief_talk" } do table.insert(PRE, FACES["Pike_" .. e]) end
end, cams = {
  { V = { -3.40, 19.98, 251.20 }, L = { -7.24, 19.9, 248.66 }, f = 32, pre = pk("") },
  { V = { -3.40, 19.98, 251.20 }, L = { -7.24, 19.9, 248.66 }, f = 32, pre = pk("tired") },
  { V = { -3.40, 19.98, 251.20 }, L = { -7.24, 19.9, 248.66 }, f = 32, pre = pk("tired_talk") },
  { V = { -3.40, 19.98, 251.20 }, L = { -7.24, 19.9, 248.66 }, f = 32, pre = pk("relief") },
  { V = { -3.40, 19.98, 251.20 }, L = { -7.24, 19.9, 248.66 }, f = 32, pre = pk("relief_shut") },
  { V = { -3.40, 19.98, 251.20 }, L = { -7.24, 19.9, 248.66 }, f = 32, pre = pk("relief_talk") },
} }
SETS.dinner = { mood = "dinner", stage = function()
  seat("Kid5a", -19.1, 129.2, -21.9, 129.2, 13.5, 0.2); seat("Kid5b", -19.1, 125.6, -21.9, 125.6, 13.5, 0.6)   -- backs to the window
  seat("Dad5", -21.9, 132.4, -21.9, 127.4, 13.5, 0.9); seat("Mum5", -21.9, 122.6, -21.9, 127.4, 13.5, 0.4)
  at("Gran5", -25.4, 124.6, -21.9, 127.4, 13.5, "talking_general", 1.2)   -- by the hearth: the fifth place is the baby's high chair
end, cams = {
  { V = { -10.6, 14.4, 130.2 }, L = { -21.9, 13.8, 127.4 } },    -- from the street through the window, their lamp side
  { V = { -28, 15.2, 133 }, L = { -20.5, 13.2, 126.5 } },        -- the table from the back corner
  { V = { -24.4, 14.0, 131.2 }, L = { -19.1, 13.6, 129.4 } },   -- a child, the dark window behind
  { V = { -25.7, 13.82, 130.6 }, L = { -19.9, 12.62, 126.6 }, f = 52 },   -- s27's look: across the table to the children, the window behind them (the wall is a hand behind Dad's chair: no lens fits there)
  { V = { -17.0, 15.6, 133.4 }, L = { -23.5, 13.2, 126 } },        -- over the children to the room
  { V = { -26.1, 13.9, 131.6 }, L = { -26.0, 13.0, 123.7 }, f = 40 },     -- Gran by the fire, the hearth and the mantel clock (it was her face filling the frame)
} }

local M = {}
local function set() return SETS[workspace:GetAttribute("GateSet") or "lane"] end
function M.count() return #set().cams end
local CUR
function M.frame(i)
  local name = workspace:GetAttribute("GateSet") or "lane"
  local s = set(); local c = s.cams[i + 1]
  Moods.apply(s.mood)
  if CUR ~= name then
    table.clear(used); s.stage(); CUR = name
    for _, r in A:GetChildren() do if not used[r] then r:PivotTo(CFrame.new(0, -900, 0)) else solve(r) end end
    s.stage()
    for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
    game:GetService("ContentProvider"):PreloadAsync(PRE); table.clear(PRE); task.wait(1)
  end
  if c.pre then c.pre() end   -- a per-still change (a face) on the same staging
  local cf = CFrame.lookAt(Wp(c.V[1], c.V[3], c.V[2]), Wp(c.L[1], c.L[3], c.L[2]))   -- cams are in PLAN coordinates { x, y, z }
  local vf = c.f or VF
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  if s.mood == "wick" then fireflies(0, Wp(c.V[1], c.V[3], c.V[2]), Wp(c.L[1], c.L[3], c.L[2]), vf) else firefliesOff() end
  return string.format("%d %s set=%s", i, name, s.mood)   -- set= picks the REC_SETGRADE entry
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed; firefliesOff() end
return M
