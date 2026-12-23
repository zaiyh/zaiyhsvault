-- One More Second look-gate stills for the recorder (portrait 1080x1920, camera rolled 90 like the real shots):
-- 6 per set WITH the cast posed in it (stage 3 gate). workspace attribute GateSet picks the set:
-- mapledusk, corridor, room12, entry, hall, storage.
-- usage: set GateSet, then REC_POLISH=0 <recorder> projects/one-more-second/studio/OMSGateStills.lua <out> --frames 0,1,2,3,4,5
-- Not the shot plan: these frames only measure each set's look (tune_check / look_check) with people in it.
-- Helpers copied from projects/eyes-down/studio/EDGateStills.lua (same rigs, same solve).
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.OMSMoods:Clone())
local CAST = SS.OMS_Cast
local V, rad = Vector3.new, math.rad
local cam = workspace.CurrentCamera
local FACES = game:GetService("HttpService"):JSONDecode(SS.EDFaces.Value)   -- assets/roblox/talkfaces/eyesdown/ids.json
local FACEACC = { Eli = "Accessory (seriousboyfaceAccessory)", Nate = "Cute Freckle Face", Kemp = "Accessory (Meshes/kawaiAccessory)",
  Mom = "Anime Face Girl", LunchLady = "Anime Face", Mia = "Accessory (Blue Girl)" }
-- One More Second's own emotion faces (assets/roblox/talkfaces/oms/ids.json, drawn by oms_faces.py; zaiyh 2026-12-23:
-- "the facial expressions need to match the scene"). The Eyes Down Eli_shocked2 / worried2 keep his half-shut eyes: not used here.
for k, v in { Eli_alarm = "rbxassetid://104596868863313", Eli_awe = "rbxassetid://89053471034783", Eli_strain = "rbxassetid://88611801884295",
  Eli_worry = "rbxassetid://100933023444794", Eli_grin = "rbxassetid://83250187734045", Eli_smile = "rbxassetid://80271333612496",
  Mia_scared = "rbxassetid://115543414597410" } do FACES[k] = v end


---------------------------------------------------------------- rigs
local A = workspace:FindFirstChild("OMSActors") or Instance.new("Folder"); A.Name = "OMSActors"; A.Parent = workspace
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
  local f = workspace:FindFirstChild("OMSFacePre"); if f then f:Destroy() end
  f = Instance.new("Part"); f.Name = "OMSFacePre"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Size = V(1, 1, 1); f.Transparency = 1
  f.CFrame = CFrame.new(0, -950, 0)
  local list, bad = {}, {}
  for k, v in FACES do local d = Instance.new("Decal"); d.Name = k; d.Texture = v; d.Parent = f; list[#list + 1] = d end
  f.Parent = workspace
  CP:PreloadAsync(list, function(id, st) if st ~= Enum.AssetFetchStatus.Success then bad[#bad + 1] = id .. " " .. st.Name end end)
  local t = os.clock(); while CP.RequestQueueSize > 0 and os.clock() - t < 8 do task.wait() end
  task.wait(1)
  workspace:SetAttribute("OMSFaceBad", table.concat(bad, "; "))
  if #bad > 0 then warn("faces not loaded: " .. table.concat(bad, "; ")) end
end
-- seated at a desk: seat top y, facing (tx, tz); hips 90, a breathing upper body (the Mixamo sitting clips slump)
local function sit(r, x, seatY, z, tx, tz, t)
  put(r, x, seatY + 2, z, tx, tz, { y = seatY, dy = -1.5 }); clip(r, "breathing_idle", t or 0); hips(r, 90)
end


---------------------------------------------------------------- sets
local VF = 44
local SETS = {}
local function at(O, who, x, z, tx, tz, cl, t, key) local r = actor(who, key); put(r, O.X + x, 3, O.Z + z, O.X + tx, O.Z + tz); clip(r, cl or "breathing_idle", t or 0); return r end
-- MAPLE ROW (48000): Mia in the road after the ball, Eli running from the pavement, neighbours on both pavements
SETS.mapledusk = { base = V(48000, 0, 0), mood = "mapledusk", stage = function()
  local O = V(48000, 0, 0)
  local m = at(O, "Mia", -6, 4, -2, 2, "run_in_place", 0.2)
  local e = at(O, "Eli", -16, 14.4, -6, 4, "run_in_place", 0.5); head(e, 6, 0); face(e, "Eli", "shocked2")
  at(O, "Neighbour1", 12, 14.2, 60, 14.2, "walk_in_place", 0.3); at(O, "Neighbour2", -40, 14.4, -90, 14.4, "walk_in_place", 0.8)
  at(O, "Neighbour3", 34, -20, -40, -20, "walk_in_place", 1.1); at(O, "PumpkinWoman", -30, 15.6, -30, 0, "talking_general", 0.4)
  at(O, "P1", 22, 13.6, 60, 13.6, "walk_in_place", 0.6); at(O, "P3", 24.4, 14.8, 60, 14.8, "walk_in_place", 0.9)
end, cams = {
  { V = { 0.5, 3, -4 }, L = { -6, 2.9, 4 } },                    -- Mia in the road, houses behind
  { V = { -8, 4, -6 }, L = { -11, 3, 10 } },                    -- from the road: Mia near, Eli coming off the pavement
  { V = { -9.5, 3.8, 8.5 }, L = { -16, 4, 14.4 } },              -- Eli medium, lens under his eye line
  { V = { -44, 5, 2 }, L = { 10, 4, 6 } },                      -- down the road to the east
  { V = { 60, 5, 2 }, L = { -10, 4, 6 } },                      -- from the east end back
  { V = { -12, 7, 24 }, L = { -6, 2, 4 } },                     -- from the home side, high
} }
-- CORRIDOR (49000): Eli at locker 114, Owen beside the bench, the janitor, the clerk at the hatch, Mr. Harlan at Room 12
SETS.corridor = { base = V(49000, 0, 0), mood = "corridor", stage = function()
  local O = V(49000, 0, 0)
  local e = at(O, "Eli", -3.9, 5.9, -8, 5.9, "breathing_idle", 0.2); face(e, "Eli", "worried2")
  at(O, "Owen", 3.4, 8, -3.9, 5.9, "talking_general", 0.3)
  at(O, "Janitor", 0.6, 20.6, 0.6, -20, "breathing_idle", 1); at(O, "Clerk", 0, -51.5, 0, 0, "breathing_idle", 2)
  at(O, "Harlan", -5.6, 36.5, 6, 36.5, "breathing_idle", 0.6)
  at(O, "P1", 2.4, -12, 2.4, 40, "walk_in_place", 0.3); at(O, "P3", -2, -22, -2, 40, "walk_in_place", 0.7)
  at(O, "P4", 3.2, 28, 3.2, -40, "walk_in_place", 1.0); at(O, "P5", 1, -33, 1, -48, "walk_in_place", 0.2); at(O, "P6", -1.5, 14, -1.5, -40, "walk_in_place", 1.4)
end, cams = {
  { V = { 0, 5, -30 }, L = { 0, 4, 10 } },                      -- the long corridor, north
  { V = { 2.6, 4.2, 2.2 }, L = { -5, 4, 6 }, f = 38 },           -- Eli at 114
  { V = { -1.2, 4, 11.5 }, L = { 3.4, 3.7, 8 }, f = 38 },        -- Owen
  { V = { 0, 5, 44 }, L = { 0, 4, 0 } },                        -- the long corridor, south
  { V = { 3, 4.5, -36 }, L = { 0, 3.6, -48 } },                 -- lost and found
  { V = { 4, 4.4, 30 }, L = { -6, 4.4, 36 }, f = 40 },           -- Room 12 door and Mr. Harlan
} }
-- ROOM 12 (inside the school model): the class faces +Z (the board), Mr. Harlan at the board, Eli at row 3 col 1
SETS.room12 = { base = V(49000, 0, 0), mood = "room12", stage = function()
  local O = V(49000, 0, 0); local S = workspace.SetSchoolOMS
  local h = at(O, "Harlan", -26, 45.4, -26, 0, "talking_general", 0.8)
  local function seat(who, n, t, key) local p = S:GetAttribute(n); local r = actor(who, key); sit(r, p.X, p.Y, p.Z, p.X, p.Z + 60, t); return r end
  local e = seat("Eli", "Seat3_1", 0.2); head(e, 6, 0); face(e, "Eli", "worried2")
  seat("Owen", "Seat3_2", 0.6)
  for i, s in { "Seat1_1", "Seat1_3", "Seat1_4", "Seat2_2", "Seat2_3", "Seat2_4", "Seat4_1", "Seat4_3", "Seat5_2" } do
    seat(({ "P1", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10" })[i], s, i * 0.41)
  end
end, cams = {
  { V = { -12, 7, 18 }, L = { -34, 3, 40 } },                   -- the room from the back corner
  { V = { -30.2, 4.6, 22 }, L = { -26, 4.8, 45.4 }, f = 40 },    -- Mr. Harlan down the aisle
  { V = { -36.8, 4.1, 30 }, L = { -40, 4.1, 25.7 }, f = 36 },    -- Eli 3/4 front
  { V = { -22, 5.6, 45.5 }, L = { -34, 3.5, 26 } },             -- the class from the front
  { V = { -45, 5, 44 }, L = { -28, 3.5, 24 } },                 -- from the window corner
  { V = { -36.8, 4.6, 21.4 }, L = { -40, 3.4, 27.5 }, f = 40 },  -- over Eli's shoulder to his desk
} }
-- ENTRY (50000): Eli on the mat, Mom at the stove, Mia in the kitchen arch
SETS.entry = { base = V(50000, 0, 0), mood = "entry", stage = function()
  local O = V(50000, 0, 0)
  local e = at(O, "Eli", 0, 2.2, 0, 20, "breathing_idle", 0.2); head(e, 8, 0); face(e, "Eli", "worried2")
  local mo = at(O, "Mom", 0.6, 23.4, 0, 0, "talking_general", 0.4); face(mo, "Mom", "happy")
  local mi = actor("Mia"); sit(mi, O.X - 2.5, 2.1, O.Z + 19.3, O.X - 5.6, O.Z + 20.6, 0.9)   -- her chair at the table (MiaKitchen)
end, cams = {
  { V = { -5, 4.2, 9 }, L = { 0, 3.6, 2.2 }, f = 40 },           -- Eli at the door
  { V = { 0.6, 4.6, 7 }, L = { 0, 3.8, 23 } },                  -- through the arch: Mia and Mom
  { V = { -7.6, 4, 17.4 }, L = { -2.5, 3.4, 19.3 }, f = 40 },     -- Mia at the table
  { V = { 4, 4.8, 18 }, L = { 0.6, 4.2, 23.4 } },                -- Mom at the stove, from the side away from Mia
  { V = { 7.5, 6, 1.5 }, L = { -6, 3, 14 } },                   -- wide from the door corner
  { V = { -8, 5, 13.5 }, L = { 4, 4, 3 } },                     -- from the hall mouth
} }
-- PHOTO HALL: Eli in front of the photos
SETS.hall = { base = V(50000, 0, 0), mood = "hall", stage = function()
  local O = V(50000, 0, 0)
  local e = at(O, "Eli", -18.6, 8.2, -18.6, 20, "breathing_idle", 0.2); head(e, 10, 0); face(e, "Eli", "shocked2")
end, cams = {
  { V = { -39, 4.6, 7.5 }, L = { -10, 4.4, 7.8 } },             -- the hall toward the entry
  { V = { -14.4, 4.4, 9.9 }, L = { -18.6, 4.3, 8.4 }, f = 38 },  -- his face, from along the photo wall
  { V = { -18.2, 5, 4.9 }, L = { -18.6, 5.8, 11 } },            -- the photos over his shoulder
  { V = { -11, 4.6, 7.5 }, L = { -41, 4.4, 7.5 } },             -- from the entry end to the bedroom door
  { V = { -22.6, 4.2, 9.9 }, L = { -18.6, 4.4, 8.4 }, f = 36 },  -- his face from the other side
  { V = { -30, 5.5, 5 }, L = { -19, 5, 10.5 } },                -- diagonal on the photo wall
} }
-- STORAGE ROOM: the door open, The Man in it, Eli between the boxes
SETS.storage = { base = V(50000, 0, 0), mood = "storage", stage = function()
  local O = V(50000, 0, 0)
  local d = workspace.SetHouseOMS.BedroomDoor; local c = d:GetAttribute("Closed") or d:GetPivot(); d:SetAttribute("Closed", c); d:PivotTo(c * CFrame.Angles(0, rad(-100), 0))
  local e = at(O, "Eli", -50, 9, -42, 7.5, "breathing_idle", 0.2); head(e, 12, 0); face(e, "Eli", "shocked2")
  at(O, "Man", -43.4, 7.5, -60, 8.5, "breathing_idle", 0.5)
end, cams = {
  { V = { -58, 5, 13 }, L = { -44, 3.4, 7 } },                  -- the room, the door and The Man
  { V = { -46.6, 4.3, 10.6 }, L = { -50, 3.9, 9 }, f = 38 },     -- Eli from the door side
  { V = { -54, 4.6, 11.5 }, L = { -43.4, 4.6, 7.5 } },           -- The Man in the door, past Eli
  { V = { -57, 6, 3 }, L = { -51, 2, 13 } },                    -- the box bed
  { V = { -44.5, 5, 14.5 }, L = { -56, 3, 6 } },                -- from beside the door into the room
  { V = { -48.5, 5, 9.6 }, L = { -43.4, 5.6, 7.5 }, f = 34 },    -- the mask
} }

local M = {}
local function set() return SETS[workspace:GetAttribute("GateSet") or "mapledusk"] end
function M.count() return #set().cams end
local CUR
function M.frame(i)
  local name = workspace:GetAttribute("GateSet") or "mapledusk"
  local s = set(); local c = s.cams[i + 1]
  Moods.apply(s.mood)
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
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, name, s.mood)   -- set= picks the REC_SETGRADE entry
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M