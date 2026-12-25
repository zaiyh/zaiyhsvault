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

local OSCam = (function()
-- OSCam: the Old Souls camera kit (prep chat, 2026-12-13). Replaces close()/facing() as the default.
-- Five moves, each built from his 139 measured shots (out/ref/os_clips/index.md):
--   M.push      low eased push-in with foreground (median 17%/s, ~19% closer per shot)       clips 049, 010, 052
--   M.travel    travel with a walker (backwards in front of them, or beside them)            clips 087, 119
--   M.jump      jump-cut push: one setup cut into word-long pieces, each a step closer        clip 091 (+ 014)
--   M.ots       over the shoulder: the listener's shoulder as foreground, the speaker's face  clip 010
--   M.wide      establishing wide: lens low, far, a slow push or pull with a little pan       clips 044, 023, 000
-- Every move is checked along its WHOLE path (24 samples, first to last frame) against the same rules as
-- scripts/roblox/overlap_check.py's LENS scan, with margins: no part within 0.6 studs of the lens, nothing solid
-- 2.8 studs ahead (actors ahead are allowed: a shoulder is foreground), and the subject visible. A blocked path tries
-- other yaws, distances and heights in a fixed order and keeps the first clear one (cached per shot key), so the
-- answer depends only on the set and every frame renders alone. No clear path: error, so the shot gets restaged.
-- Every call: (key, o, u, d, T) -> CFrame (unrolled), vertical fov, focus distance. key = the shot code.
local M = {}
local V, rad = Vector3.new, math.rad
local function clamp(u) return math.clamp(u, 0, 1) end
local function lerp(a, b, u) return a + (b - a) * u end
-- eased but never stopped (a full stop at the end of a shot reads as frozen frames): 60% ease-out + 40% linear
function M.ease(u) u = clamp(u); return 0.6 * (1 - (1 - u) ^ 2) + 0.4 * u end

M.SKIP = {}        -- instances the lens may touch (overlap_check skips workspace.ShotProps); set by the caller
M.ACTORS = nil     -- workspace.Actors; actors never block the 2.8-stud ray ahead (overlap_check's rule)
M.LOG = {}         -- key -> chosen candidate, for the shot list notes
M.prep = nil       -- function(rig): place every part from its joints (Shots.lua solve). Edit mode never moves Part1 when a
                   -- joint changes, so without it the kit would test faces and bodies at the LAST frame's pose
local function prep(list) if M.prep then for _, r in list do if r and typeof(r) == "Instance" then M.prep(r) end end end end
local cache = {}
function M.reset() table.clear(cache); table.clear(M.LOG) end

local op = OverlapParams.new(); op.FilterType = Enum.RaycastFilterType.Exclude
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude
local function excl(extra)
  local t = {}
  for _, x in M.SKIP do t[#t + 1] = x end
  for _, x in extra or {} do t[#t + 1] = x end
  return t
end
-- a part the lens must not touch: same filter as overlap_check (Transparency < 0.6, Size.Magnitude > 0.6)
local function solid(h) return h.Transparency < 0.6 and h.Size.Magnitude > 0.6 end
-- is the lens at cf clear?  avoid: rigs (posed this frame, standing still) the lens must also stay out of
local function lensClear(cf, avoid)
  op.FilterDescendantsInstances = excl(M.ACTORS and { M.ACTORS } or nil)
  for _, h in workspace:GetPartBoundsInRadius(cf.Position, 0.6, op) do if solid(h) then return false, "inside " .. h.Name end end
  for _, r in avoid or {} do
    for _, h in r:GetDescendants() do
      if h:IsA("BasePart") and h.Transparency < 0.6 then
        local q = h.CFrame:PointToObjectSpace(cf.Position); local s = h.Size / 2 + V(0.6, 0.6, 0.6)
        if math.abs(q.X) < s.X and math.abs(q.Y) < s.Y and math.abs(q.Z) < s.Z then return false, "in actor " .. r.Name end
      end
    end
  end
  rp.FilterDescendantsInstances = excl(M.ACTORS and { M.ACTORS } or nil)
  local hit = workspace:Raycast(cf.Position, cf.LookVector * 2.8, rp)
  if hit and hit.Instance.Transparency < 0.6 then return false, "wall ahead " .. hit.Instance.Name end
  return true
end
local function sees(p, aim)
  rp.FilterDescendantsInstances = excl(M.ACTORS and { M.ACTORS } or nil)
  local v = aim - p   -- stop 1 stud short: a seated subject's aim point can sit inside the seat's back
  local hit = workspace:Raycast(p, v.Unit * math.max(v.Magnitude - 1, 0.1), rp)
  return not hit or hit.Instance.Transparency >= 0.6
end
-- the subject's face: hidden by set parts, foreground props AND other actors (an OTS listener must not cover it)
local function seesFace(p, face, own, r)
  -- skip the head, torso (a low lens sees the chin past the shoulders) and what is worn: the subject's own arm across the face blocks
  local skip = nil
  if own then skip = { own:FindFirstChild("Head"), own:FindFirstChild("Torso"), own:FindFirstChild("HumanoidRootPart") }; for _, a in own:GetChildren() do if a:IsA("Accessory") then table.insert(skip, a) end end end
  rp.FilterDescendantsInstances = excl(skip)
  local v = face - p
  local hit = workspace:Raycast(p, v.Unit * math.max(v.Magnitude - 0.4, 0.1), rp)
  if hit and hit.Instance.Transparency < 0.6 then return false end
  -- other actors get a fat sphere, not a thin ray: a ray that grazed a listener's shoulder passed while it filled the frame (O2)
  if (r or 0.3) > 0 and M.ACTORS then
    local others = {}; for _, a in M.ACTORS:GetChildren() do if a ~= own then others[#others + 1] = a end end
    local ap = RaycastParams.new(); ap.FilterType = Enum.RaycastFilterType.Include; ap.FilterDescendantsInstances = others
    local sh = workspace:Spherecast(p, r or 0.3, v.Unit * math.max(v.Magnitude - 0.4 - (r or 0.3), 0.1), ap)
    if sh and sh.Instance.Transparency < 0.6 then return false end
  end
  return true
end
-- foreground: something solid in the lower frame corners, between 1 and 45% of the way to the subject (Old Souls depth)
local function fgScore(cf, focus, vfov)
  rp.FilterDescendantsInstances = excl()
  local tv = math.tan(rad(vfov / 2)); local n = 0
  for _, sx in { -0.75, 0.75 } do for _, sy in { -0.7, -0.35 } do
    local dir = (cf.LookVector + cf.RightVector * sx * tv * 9 / 16 + cf.UpVector * sy * tv).Unit
    local hit = workspace:Raycast(cf.Position, dir * focus * 0.45, rp)
    if hit and hit.Distance > 1 then n += 1 end
  end end
  return n
end

-- a move: lens p0 -> p1, aim l0 -> l1, roll r0 -> r1 (deg), fov; at(u) eases along it
-- Old Souls keeps the camera level: verticals upright (measured 1.9 deg vs our 6.8 with 4 deg rolls and tilted lenses)
M.MAXROLL, M.MAXPITCH = 1.5, 6
local function at(mv, u)
  local k = (mv.ease or M.ease)(u)
  local p, l = lerp(mv.p0, mv.p1, k), lerp(mv.l0, mv.l1, k)
  local d = l - p; local h = Vector3.new(d.X, 0, d.Z).Magnitude; local lim = h * math.tan(rad(M.MAXPITCH))
  if math.abs(d.Y) > lim then l = p + Vector3.new(d.X, math.sign(d.Y) * lim, d.Z) end
  local r = math.clamp(lerp(mv.r0 or 0, mv.r1 or 0, k), -M.MAXROLL, M.MAXROLL)
  return CFrame.lookAt(p, l) * CFrame.Angles(0, 0, rad(r))
end
M.at = at
-- check a whole move; returns ok, why, foreground score
local function check(mv, avoid, u0, u1)
  local seen, faces = 0, 0
  for i = 0, 23 do
    local u = lerp(u0 or 0, u1 or 1, i / 23)
    local cf = at(mv, u)
    local ok, w = lensClear(cf, avoid); if not ok then return false, string.format("u=%.2f %s", u, w) end
    if sees(cf.Position, lerp(mv.l0, mv.l1, (mv.ease or M.ease)(u))) then seen += 1 end
    -- the whole face: forehead, centre and chin all clear (a ray that only grazes past a shoulder hides the mouth)
    if mv.face and seesFace(cf.Position, mv.face, mv.own, mv.faceR) and seesFace(cf.Position, mv.face - V(0, 0.4, 0), mv.own, mv.faceR)
      and seesFace(cf.Position, mv.face + V(0, 0.3, 0), mv.own, mv.faceR) then faces += 1 end
  end
  if seen < 19 then return false, "subject hidden " .. (24 - seen) .. "/24" end
  if mv.face and faces < 19 then return false, "face hidden " .. (24 - faces) .. "/24" end
  if mv.faceDir then   -- the lens must be in front of the face (within ~70 deg of where it looks): a back of a head is not a face
    for _, u in { 0, 0.5, 1 } do if (at(mv, u).Position - mv.face).Unit:Dot(mv.faceDir) < (mv.faceMin or 0.33) then return false, "behind the face" end end
  end
  return true, nil, fgScore(at(mv, 0), (mv.l0 - mv.p0).Magnitude, mv.fov)
end
M.check = check

-- candidates in a fixed order: the asked angle first, then nearby yaws, then closer, then higher
local YAWS = { 0, 15, -15, 30, -30, 45, -45, 60, -60, 80, -80, 100, -100, 130, -130, 160, -160, 180 }
local function solve(key, build, avoid, o)
  local c = cache[key]; if c then return c end
  local best, firstWhy, whys = nil, nil, {}
  for _, ds in o.dists or { 1, 0.85, 0.72, 0.6, 0.5 } do   -- 0.6/0.5: small rooms fall back to about the old, tighter full size
    for _, hs in o.heights or { 1, 1.3 } do
      for _, dy in o.yaws or YAWS do
        local mv = build(dy, ds, hs)
        local ok, why, fg = check(mv, avoid)
        if ok then
          -- prefer foreground among the clear angles near the asked one (within 30 deg, same distance/height)
          if not best then best = { mv = mv, fg = fg, dy = dy, ds = ds, hs = hs } end
          if fg > best.fg and math.abs(dy - best.dy) <= 30 and ds == best.ds and hs == best.hs then best = { mv = mv, fg = fg, dy = dy, ds = ds, hs = hs } end
          if math.abs(dy) > math.abs(best.dy) + 30 then break end
        else
          local w = why:gsub("^u=[%d.]+ ", ""):gsub(" %d+/24", ""); whys[w] = (whys[w] or 0) + 1
          if not firstWhy then firstWhy = why end
        end
      end
      if best then break end
    end
    if best then break end
  end
  if not best then
    local l = {}; for w, n in whys do l[#l + 1] = n .. "x " .. w end
    table.sort(l, function(a, b) return tonumber(a:match("^%d+")) > tonumber(b:match("^%d+")) end)
    error("OSCam " .. key .. ": no clear path (" .. table.concat(l, "; ", 1, math.min(4, #l)) .. "): restage the shot")
  end
  cache[key] = best.mv
  M.LOG[key] = string.format("yaw%+d dist x%.2f height x%.2f fg %d", best.dy, best.ds, best.hs, best.fg)
  return best.mv
end
M.solve = solve

-- FOREGROUND (Old Souls: a rail, crib edge, desk or bush near the lens). When a push/jump/wide finds none on its
-- path, o.fg = the name of a Model in M.FG (a Folder outside ShotProps, pivots at the bottom centre) is set on the
-- ground near the lens at a lower frame edge, part in frame, and the whole move is checked again WITH it (lens clear,
-- subject seen). It never overlaps a wall or an actor. Call M.frame() at the start of every frame (parks unused ones).
M.FG = nil
local fgCache = {}
function M.frame() if M.FG then for _, m in M.FG:GetChildren() do m:PivotTo(CFrame.new(0, -950, 0)) end end end
local function placeFG(key, mv, o, fg)
  if not (o.fg and M.FG) or (fg or 0) >= 2 then return end
  local m = M.FG:FindFirstChild(o.fg); if not m then return end
  local c = fgCache[key]
  if c == nil then
    c = false
    local fwd = (mv.l0 - mv.p0) * V(1, 0, 1); local dist = fwd.Magnitude; fwd = fwd.Unit
    local right = fwd:Cross(Vector3.yAxis).Unit
    local _, size = m:GetBoundingBox()
    local ob = OverlapParams.new(); ob.FilterType = Enum.RaycastFilterType.Exclude
    for _, side in { o.fgSide or 1, -(o.fgSide or 1) } do
      for _, k in { 0.3, 0.4, 0.5 } do
        for _, lat in { 1.0, 1.3 } do
          local along = dist * k
          local half = along * math.tan(rad(mv.fov / 2)) * 9 / 16
          local p = mv.p0 + fwd * along + right * side * (half * lat + size.X * 0.15)
          rp.FilterDescendantsInstances = excl({ M.ACTORS, M.FG })
          local g = workspace:Raycast(V(p.X, mv.p0.Y + 4, p.Z), V(0, -12, 0), rp)
          if g and math.abs(g.Position.Y - (mv.floor or g.Position.Y)) < 0.75 then   -- on the floor the subject stands on, never on a sign or a roof
            local cf = CFrame.new(g.Position) * CFrame.Angles(0, math.atan2(-fwd.X, -fwd.Z) + side * 0.5, 0)
            ob.FilterDescendantsInstances = excl({ M.FG, g.Instance })   -- the floor it stands on is fine; walls and actors are not
            local blocked = false
            for _, h in workspace:GetPartBoundsInBox(cf * CFrame.new(0, size.Y / 2 + 0.15, 0), size * 0.9, ob) do
              if h.Transparency < 0.6 and h.CanCollide ~= false or (M.ACTORS and h:IsDescendantOf(M.ACTORS)) then blocked = true break end
            end
            if not blocked then
              m:PivotTo(cf)
              if check(mv, o.avoid) then c = cf break end
            end
          end
        end
        if c then break end
      end
      if c then break end
    end
    m:PivotTo(CFrame.new(0, -950, 0))
    fgCache[key] = c
    if M.LOG[key] then M.LOG[key] ..= c and (" +fg " .. o.fg) or " (no room for fg)" end
  end
  if c then m:PivotTo(c) end
end
local function fgOf(key) return tonumber((M.LOG[key] or ""):match("fg (%d+)")) or 0 end

-- handheld: a slow drift and a little shake, like his camera (never a static frame). Every move takes o.hand (amp, deg)
-- to set it per shot; defaults unchanged. 2026-12-14 measured: his |roll| 0.45 deg/s; ours at the defaults 1.06.
function M.handheld(cf, T, amp)
  amp = amp or 0.35
  return cf * CFrame.Angles(rad(math.noise(T * 0.9, 11) * amp), rad(math.noise(T * 0.9, 23) * amp), rad(math.noise(T * 0.6, 37) * amp * 0.6))
end

-- shot sizes (blocky R6, scale s): frame height at the subject, lens height over the feet, aim height over the feet
M.SIZES = {
  -- 2026-12-13: Old Souls shoots level from chest/neck height with a tight lens: on screen head/torso width 0.65,
  -- legs/torso 0.93. Our old hip-height wide lens (fov 55) gave 0.43 and 1.43: small heads, long thick legs.
  -- 2026-12-14 (zaiyh: "you didn't show the scenery and nice set we've built"): full was h 8.6, a body edge to edge
  -- with no set; measured on Star Gap the solver's pull-ins made half the "full" shots waist-up. Full now leaves the
  -- set round the person (~half the frame height), and wide frames a person small in the set. Same lens height and fov,
  -- so the R6 proportions don't change. Gate: scripts/roblox/shot_mix.luau + shot_mix.py.
  wide  = { h = 19, lens = 3.4, aim = 3.4, fov = 40 },    -- the set with someone in it (~0.28 of the frame height)
  full  = { h = 11, lens = 3.6, aim = 2.9, fov = 38 },    -- whole body IN the set, lens at chest height, nearly level
  waist = { h = 3.6, lens = 4.0, aim = 3.9, fov = 36 },   -- dialogue: waist up, lens at the neck, level
  close = { h = 2.2, lens = 4.4, aim = 4.5, fov = 32 },   -- peaks only: eyes to chin, lens at the eyes
}
local function distFor(h, fov) return h / (2 * math.tan(rad(fov / 2))) end
local function sub(o) -- subject CFrame (HRP) and scale from o.sub (a rig or a CFrame)
  if typeof(o.sub) == "CFrame" then return o.sub, o.scale or 1 end
  return o.sub.HumanoidRootPart.CFrame, o.sub:GetScale()
end

-- PUSH: o = { sub = rig|CFrame, size = "full"|"waist"|"close", yaw = deg from the subject's front (+ = its left),
--   to = Vector3 (where its HRP ends, when it moves during the shot),
--   dist, push (fraction closer, default 17%/s x d), pan (frame widths), roll (deg drift), fov, avoid = {rigs} }
function M.push(key, o, u, d, T)
  local cf, s = sub(o); local z = M.SIZES[o.size or "full"]
  local fov = o.fov or z.fov
  local d0 = o.dist or distFor(z.h * s, fov) * 1.1
  -- o.still: a held shot that only breathes (his median zoom over ALL frames is 3.8%/s: about half his shots hardly move)
  local push = o.still and 0.03 or (o.push or math.clamp(0.17 * (d or 1.1) * 1.05, 0.12, 0.35))
  local feet = cf.Position - V(0, 3 * s, 0)
  local aimY = (o.aim or z.aim) * s
  local own = typeof(o.sub) ~= "CFrame" and o.sub or nil; prep({ own, table.unpack(o.avoid or {}) })
  local face = own and own.Head.Position or nil; local faceDir = own and own.Head.CFrame.LookVector or nil
  local mv = solve(key, function(dy, ds, hs)
    local dir = (cf * CFrame.Angles(0, rad((o.yaw or 25) + dy), 0)).LookVector
    local a0 = feet + V(0, aimY, 0)
    local a1 = o.to and (o.to - V(0, 3 * s, 0) + V(0, aimY, 0)) or a0   -- a subject that moves (sits back, steps): aim follows to o.to
    local dd = d0 * ds
    local right = dir:Cross(Vector3.yAxis).Unit
    local panW = (o.pan or (o.still and 0.02 or 0.08)) * dd * 2 * math.tan(rad(fov / 2)) * 9 / 16
    local lens = V(0, (o.lens or z.lens) * s * hs, 0)
    return { face = face, faceDir = faceDir, faceMin = o.profile and 0 or nil, faceR = o.faceR, own = own, floor = feet.Y, p0 = feet + dir * dd + lens, p1 = feet + dir * dd * (1 - push) + lens,
      l0 = a0 + right * panW * 0.5, l1 = a1 - right * panW * 0.5 - V(0, (o.tilt or 0.06) * z.h * s, 0),   -- his pushes drift and tilt down a touch (o.tilt: share of the frame height)
      r0 = 0, r1 = o.roll or 0, fov = fov }
  end, o.avoid, o)
  placeFG(key, mv, o, fgOf(key))
  return M.handheld(at(mv, u), T or u * (d or 1), o.hand), fov, (mv.l0 - mv.p0).Magnitude
end

-- JUMP-CUT PUSH: piece k of n of one setup, each piece a step closer (~22%) and pushing on its own (~10%).
-- The whole run of pieces is checked as one path, so every piece is clear. o as M.push.
function M.jump(key, o, k, n, u, d, T)
  local cf, s = sub(o); local z = M.SIZES[o.size or "full"]
  local fov = o.fov or z.fov
  local d0 = o.dist or distFor(z.h * s, fov) * 1.25
  local step = o.step or 0.22
  local dEnd = (1 - step) ^ (n - 1) * (1 - 0.10)
  local feet = cf.Position - V(0, 3 * s, 0)
  local own = typeof(o.sub) ~= "CFrame" and o.sub or nil; prep({ own, table.unpack(o.avoid or {}) })
  local face = own and own.Head.Position or nil; local faceDir = own and own.Head.CFrame.LookVector or nil
  local mv = solve(key, function(dy, ds, hs)
    local dir = (cf * CFrame.Angles(0, rad((o.yaw or 20) + dy), 0)).LookVector
    -- the aim and lens rise to the next size down as it closes in (a fixed hip aim cut the head off the last piece)
    local ze = M.SIZES[({ wide = "full", full = "waist" })[o.size or "full"] or "close"]
    local a = feet + V(0, (o.aim or z.aim) * s, 0); local lens = V(0, (o.lens or z.lens) * s * hs, 0)
    local a1 = feet + V(0, (o.aim or ze.aim) * s, 0); local lens1 = V(0, (o.lens or ze.lens) * s * hs, 0)
    return { face = face, faceDir = faceDir, own = own, floor = feet.Y, p0 = feet + dir * d0 * ds + lens, p1 = feet + dir * d0 * ds * dEnd + lens1, l0 = a, l1 = a1, fov = fov, ease = function(x) return x end }
  end, o.avoid, o)
  placeFG(key, mv, o, fgOf(key))
  -- piece k covers distance factor (1-step)^(k-1) .. that x 0.9: map onto the linear path
  local f0 = (1 - step) ^ (k - 1); local f1 = f0 * 0.9
  local function fu(f) return (1 - f) / (1 - dEnd) end
  local uu = lerp(fu(f0), fu(f1), M.ease(u))
  return M.handheld(at(mv, uu), T or u * (d or 1), o.hand), fov, (mv.l0 - mv.p0).Magnitude * (1 - (1 - dEnd) * uu)
end

-- TRAVEL WITH A WALKER: o = { a = Vector3, b = Vector3 (the walker's HRP at u = 0 and u = 1), scale,
--   side = 0 (in front, walking backwards) | 90 (beside, on the walker's left) | -90 | 35 (3/4 front), dist, size, gain }
-- The walker gains on the lens a little (gain, default 15% closer by the end), like his porthole walk.
function M.travel(key, o, u, d, T)
  local s = o.scale or 1; local z = M.SIZES[o.size or "full"]
  local fov = o.fov or z.fov
  local d0 = o.dist or distFor(z.h * s, fov) * 1.05
  local hd = (o.b - o.a) * V(1, 0, 1); hd = hd.Magnitude > 0.01 and hd.Unit or V(0, 0, -1)
  local feetA, feetB = o.a - V(0, 3 * s, 0), o.b - V(0, 3 * s, 0)
  prep(o.avoid or {})
  local gain = o.gain or 0.15
  local mv = solve(key, function(dy, ds, hs)
    local dir = (CFrame.lookAt(Vector3.zero, hd) * CFrame.Angles(0, rad((o.side or 0) + dy * 0.5), 0)).LookVector
    local lens = V(0, (o.lens or z.lens) * s * hs, 0); local aim = V(0, (o.aim or z.aim) * s, 0)
    return { p0 = feetA + dir * d0 * ds + lens, p1 = feetB + dir * d0 * ds * (1 - gain) + lens, l0 = feetA + aim, l1 = feetB + aim,
      r0 = 0, r1 = o.roll or 0, fov = fov, ease = function(x) return x end }   -- linear: the lens keeps the walker's pace
  end, o.avoid, { yaws = { 0, 10, -10, 20, -20, 30, -30, 45, -45 }, dists = { 1, 0.85, 0.72, 0.6 }, heights = { 1, 1.25 } })
  return M.handheld(at(mv, u), T or u * (d or 1), o.hand or 0.45), fov, (mv.l0 - mv.p0).Magnitude
end

-- OVER THE SHOULDER: o = { speaker = rig, listener = rig, side = 1 (listener's right shoulder) | -1, back, off (sideways, 1.8; wider for a speaker shorter than the listener), fov }
-- Lens behind and beside the listener's head at shoulder height, aimed at the speaker's face, a slow push.
-- The listener is foreground (on the frame edge); the lens is kept 0.6 studs out of every listener part.
function M.ots(key, o, u, d, T)
  local sp, ls = o.speaker, o.listener
  prep({ sp, ls, table.unpack(o.avoid or {}) })
  local sh, lh = sp.Head.Position, ls.Head.Position
  local s = ls:GetScale(); local fov = o.fov or 50
  local fwd = ((sh - lh) * V(1, 0, 1)).Unit; local right = fwd:Cross(Vector3.yAxis).Unit
  local avoid = { ls, table.unpack(o.avoid or {}) }
  local mv = solve(key, function(dy, ds, hs)
    local side = (o.side or 1) * (dy >= 0 and 1 or -1)   -- the other shoulder is the first fallback
    local back = (o.back or 3.0) * s * ds; local off = ((o.off or 1.8) + math.abs(dy) / 50) * s   -- the face line must clear the listener's head and hair; far enough back that the shoulder is a sliver at the edge
    local p = lh - fwd * back + right * side * off + V(0, (-0.45 + 0.8 * (hs - 1)) * s, 0)
    local aim = sh + V(0, -0.15, 0)   -- the lens pushes 12% and slides outward 0.3 (his OTS pans ~0.2w)
    return { face = sh, faceDir = sp.Head.CFrame.LookVector, own = sp, p0 = p, p1 = p + (aim - p).Unit * (o.push or 0.12) * (aim - p).Magnitude + right * side * (o.slide or 0.3) * s, l0 = aim, l1 = aim - V(0, 0.1, 0), fov = fov }
  end, avoid, { yaws = { 0, -1, 15, -15, 30, -30, 45, -45 }, dists = { 1, 1.25, 0.8 }, heights = { 1, 0.6, 1.3, 1.6 } })   -- lower for a short speaker, higher to clear a tall listener's shoulder
  return M.handheld(at(mv, u), T or u * (d or 1), o.hand or 0.3), fov, (mv.l0 - mv.p0).Magnitude
end

-- ESTABLISHING WIDE: o = { center = Vector3 (what the set is about, on the ground), yaw = world deg of the view
--   (0 looks toward -Z), dist (default 24), lens (height over the ground, default 2.6), push (+ in / - out, default
--   0.12), pan (frame widths, default 0.15), roll, fov (default 62), people = {rigs} it must see past }
function M.wide(key, o, u, d, T)
  local fov = o.fov or 62
  local dist = o.dist or 24
  local push = o.push or 0.12
  prep(o.avoid or {})
  local mv = solve(key, function(dy, ds, hs)
    local yaw = rad((o.yaw or 0) + dy)
    local back = V(math.sin(yaw), 0, math.cos(yaw))   -- the view looks along -back
    local right = back:Cross(Vector3.yAxis).Unit * -1
    local dd = dist * ds
    local lens = V(0, (o.lens or 2.6) * hs, 0)
    local a = o.center + V(0, o.aim or 3.2, 0)
    local panW = (o.pan or 0.15) * dd * 2 * math.tan(rad(fov / 2)) * 9 / 16
    return { floor = o.center.Y, p0 = o.center + back * dd + lens, p1 = o.center + back * dd * (1 - push) + lens,
      l0 = a - right * panW * 0.5, l1 = a + right * panW * 0.5, r0 = -(o.roll or 3) * 0.5, r1 = (o.roll or 3) * 0.5, fov = fov }
  end, o.avoid, { dists = { 1, 0.8, 0.65, 1.25 }, heights = { 1, 1.6, 2.4 } })
  placeFG(key, mv, o, fgOf(key))
  return M.handheld(at(mv, u), T or u * (d or 1), o.hand or 0.3), fov, (mv.l0 - mv.p0).Magnitude
end

return M

end)()
local Act = (function()
-- R6Actions: the action library (prep chat, 2026-12-13), so nobody stands idle (The Well v1: 80 of 123 shots static).
-- Every action is a pure function of time: A.play(rig, name, t) poses the rig for second t of the action, so any frame
-- renders alone. Mixamo clips (ReplicatedStorage.MixamoR6, converted from FBX like the walk) are used where one exists;
-- the rest are key poses on the R6 joints in the same terms as Shots.lua's arm()/bend()/head()/hips(), eased between
-- keys and held at the end (Old Souls: a gesture is posed and held, never noodling). Index: library/actions/index.md.
-- Setup once: A.setClip(function(rig, clipName, t) ... end)  -- the driver's Mixamo player (SetRigs.clip)
-- After posing, the driver must still solve() the rig (Edit mode never moves Part1 when a joint changes).
local A = {}
local rad = math.rad
local clipFn
function A.setClip(f) clipFn = f end

-- rest C0s are stamped once per joint (attribute RestC0, shared with Shots.lua), never read back from a posed rig
local function rest(m) local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end; return c end
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function set(r, n, cf) local m = joint(r, n); if m then m.C0 = rest(m) * cf; m.Transform = CFrame.identity end end
local function smooth(u) u = math.clamp(u, 0, 1); return u * u * (3 - 2 * u) end

-- channels: RA/LA = { up, out } (deg: up 0 hanging, 90 forward, 180 straight up; out + = away from the body),
-- RL/LL = hip swing (deg, + = leg forward), BF/BT = upper body lean forward / turn left, HU/HT = head nod up / turn left,
-- DY = body drop (studs x scale, - = down), HOP = body up (studs x scale), BK = shift back along its facing (onto a seat)
local function apply(r, P, walking)
  local s = r:GetScale()
  if walking then P = table.clone(P); P.RL, P.LL = nil, nil end   -- the walk clip owns the legs
  local legsFree = walking or (not P.RL and not P.LL)
  if P.RA then set(r, "Right Shoulder", CFrame.Angles(0, 0, rad(P.RA[1])) * CFrame.Angles(-rad(P.RA[2]), 0, 0)) end
  -- left arm: same "out" sign as the right gives a mirrored pose (Shots.lua arm() flips it, so its left "out" goes the wrong way)
  if P.LA then set(r, "Left Shoulder", CFrame.Angles(0, 0, -rad(P.LA[1])) * CFrame.Angles(-rad(P.LA[2]), 0, 0)) end
  if P.RL then set(r, "Right Hip", CFrame.Angles(0, 0, rad(P.RL))) end
  if P.LL then set(r, "Left Hip", CFrame.Angles(0, 0, -rad(P.LL))) end
  if P.BF or P.BT then
    set(r, "RootJoint", CFrame.Angles(-rad(P.BF or 0), 0, rad(P.BT or 0)))
    -- legs stay under the body while it leans (the torso tips round the root): counter-turn the hips, drop the body
    if (P.BF or 0) ~= 0 and legsFree and not walking then
      set(r, "Right Hip", CFrame.Angles(0, 0, rad(-(P.BF or 0)))); set(r, "Left Hip", CFrame.Angles(0, 0, -rad(-(P.BF or 0))))
    end
  end
  if P.HU or P.HT then set(r, "Neck", CFrame.Angles(-rad(P.HU or 0), 0, rad(P.HT or 0))) end
  if P.BK and P.BK ~= 0 then r:PivotTo(r:GetPivot() * CFrame.new(0, 0, P.BK * s)) end   -- back onto a seat
  local dy = (P.DY or 0) + (P.HOP or 0) - (P.BF and 2 * (1 - math.cos(rad(P.BF))) or 0) * ((legsFree and not walking) and 1 or 0)
  if dy ~= 0 then r:PivotTo(r:GetPivot() + Vector3.new(0, dy * s, 0)) end
end
A.apply = apply

-- interpolate keyed channels: keys = { { t, {channels} }, ... }; a channel missing from a key holds its last value
local function mix(a, b, u)
  if type(a) == "table" then return { a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u } end
  return a + (b - a) * u
end
local function sample(keys, t)
  local cur, t0 = table.clone(keys[1][2]), keys[1][1]
  local u, nxt = 0, cur
  for i = 2, #keys do
    nxt = table.clone(cur); for c, v in keys[i][2] do nxt[c] = v end
    if t <= keys[i][1] then u = smooth((t - t0) / (keys[i][1] - t0)); break end
    cur, t0, nxt = nxt, keys[i][1], nxt
  end
  local P = {}   -- fresh tables: cycles add onto P and must never write into the keys
  for c, b in nxt do P[c] = mix(cur[c] == nil and b or cur[c], b, u) end
  return P
end
A.sample = sample

local S = math.sin
local TAU = 2 * math.pi
-- the library. clip = Mixamo clip under the keys (or alone); keys = key poses; cyc(t, P) = a cycle on top after the keys
-- needs = what the caller must provide (a seat, a ladder, a second actor, a prop to hold)
A.LIST = {
  point = { clip = "breathing_idle", keys = {
      { 0, { RA = { 5, 4 }, BT = 0, HT = 0, HU = 0 } }, { 0.3, { RA = { 96, 14 }, BT = -10, HT = -14, HU = 2 } } } },
  wave = { clip = "breathing_idle", keys = { { 0, { RA = { 5, 4 }, HU = 0 } }, { 0.25, { RA = { 170, 10 }, HU = 6 } } },
    cyc = function(t, P) if t > 0.25 then P.RA[2] += 20 * S((t - 0.25) * TAU * 2.2) end end },
  carry = { clip = "breathing_idle", walkClip = "walk_in_place", keys = { { 0, { RA = { 62, -20 }, LA = { 62, -20 }, BF = -6, HU = -6 } } },
    needs = "a prop: hold() it between the hands at chest height" },
  reach = { clip = "breathing_idle", keys = {
      { 0, { RA = { 5, 4 }, BF = 0, HU = 0 } }, { 0.45, { RA = { 145, -10 }, BF = 24, HU = 16 } } } },
  turnLook = { clip = "breathing_idle", keys = {
      { 0, { HT = 0, BT = 0, HU = 0 } }, { 0.12, { HT = 0, BT = 0 } }, { 0.4, { HT = 62, BT = 24, HU = 6 } } },
    mixamo = "looking_around (longer, searching)" },
  shout = { clip = "yelling", keys = { { 0, { BF = 0 } }, { 0.2, { BF = 10 } } }, mixamo = "yelling" },
  hug = { clip = "breathing_idle", keys = {
      { 0, { RA = { 10, 6 }, LA = { 10, 6 }, BF = 0, HU = 0 } }, { 0.4, { RA = { 82, -40 }, LA = { 82, -40 }, BF = 8, HU = -6 } } },
    needs = "a second actor facing this one, torsos 1.5 x scale apart; both play hug" },
  pull = { clip = "breathing_idle", walkClip = "walk_in_place", keys = { { 0, { RA = { -35, 8 }, BF = 14, HT = -50 } }, { 0.5, { HT = -20 } } },
    needs = "a second actor (pulled) 2.2 x scale behind, walking the same line" },
  pulled = { clip = "breathing_idle", walkClip = "walk_in_place", keys = { { 0, { RA = { 75, 22 }, BF = -8, HU = -4 } } },
    cyc = function(t, P) P.BF += 3 * S(t * TAU * 1.8) end },
  sitDown = { clip = "breathing_idle", keys = {
      { 0, { RL = 0, LL = 0, BF = 0, DY = 0, BK = 0, RA = { 4, 4 }, LA = { 4, 4 } } },
      { 0.35, { RL = 50, LL = 50, BF = 22, DY = -0.9, BK = 0.2, RA = { 30, 8 }, LA = { 30, 8 } } },
      { 0.7, { RL = 90, LL = 90, BF = 0, DY = -1.5, BK = 0.9, RA = { 14, 6 }, LA = { 14, 6 } } } },
    needs = "stand the rig o.back x scale (default 0.9) in front of the seat centre, clear of its front edge, back to it; o.seat = seat top above the floor (studs, 0 = floor)" },
  standUp = { clip = "breathing_idle", keys = {
      { 0, { RL = 90, LL = 90, BF = 0, DY = -1.5, BK = 0.9, RA = { 14, 6 }, LA = { 14, 6 } } },
      { 0.3, { RL = 55, LL = 55, BF = 28, DY = -1.0, BK = 0.5, RA = { 34, 8 }, LA = { 34, 8 } } },
      { 0.65, { RL = 0, LL = 0, BF = 0, DY = 0, BK = 0, RA = { 4, 4 }, LA = { 4, 4 } } } }, needs = "as sitDown" },
  climb = { clip = "breathing_idle", keys = { { 0, { RA = { 150, 8 }, LA = { 150, 8 }, RL = 10, LL = 10, HU = 10 } } },
    cyc = function(t, P) local w = S(t * TAU * 1.1); P.RA[1] += 18 * w; P.LA[1] -= 18 * w; P.RL += 28 * w; P.LL -= 28 * w end,
    needs = "a ladder: put the rig 1.15 x scale off it facing it, raise it 1.3 x scale per second (QA_Air)" },
  kneel = { clip = "breathing_idle", keys = {
      { 0, { RL = 0, LL = 0, DY = 0, BF = 0, HU = 0 } }, { 0.45, { RL = -62, LL = 52, DY = -0.8, BF = 8, HU = -10 } } } },
  knock = { clip = "breathing_idle", keys = { { 0, { RA = { 5, 4 }, BF = 0 } }, { 0.25, { RA = { 110, -15 }, BF = 4 } } },
    cyc = function(t, P) local k = t - 0.3; if k > 0 and k < 0.9 then P.RA[1] += 9 * math.max(0, S(k * TAU * 3.3)) end end,
    needs = "a door 1.6 x scale in front of the rig" },
  drop = { clip = "breathing_idle", keys = {
      { 0, { RA = { 58, -14 }, LA = { 58, -14 }, BF = 0, HU = -4 } }, { 0.4, { RA = { 58, -14 }, LA = { 58, -14 }, BF = 0, HU = -4 } },
      { 0.55, { RA = { 30, 26 }, LA = { 30, 26 }, BF = -10, HU = -20 } }, { 0.9, { RA = { 22, 14 }, LA = { 22, 14 }, BF = 6, HU = -28 } } },
    needs = "a prop held to 0.4 s, then let it fall (the caller drops it)" },
  startled = { clip = "surprised", keys = { { 0, { HOP = 0, BF = 0 } }, { 0.1, { HOP = 0.25, BF = -12 } }, { 0.3, { HOP = 0, BF = -6 } } },
    mixamo = "surprised" },
  cry = { clip = "disappointed", keys = {
      { 0, { RA = { 10, 4 }, LA = { 10, 4 }, HU = 0, BF = 0 } }, { 0.45, { RA = { 14, 6 }, LA = { 140, -40 }, HU = -22, BF = 12 } } },   -- one hand to the eyes: both hands hid the face from a low lens
    cyc = function(t, P) if t > 0.45 then local w = S(t * TAU * 4.2); P.BF += 2.5 * w; P.HU += 3 * w end end,
    mixamo = "disappointed (body) + one hand to the eyes" },
  nod = { clip = "head_nod_yes", mixamo = "head_nod_yes" },
  talk = { clip = "talking_general", mixamo = "talking_general" },
}
A.ORDER = { "point", "wave", "carry", "reach", "turnLook", "shout", "hug", "pull", "pulled", "sitDown", "standUp", "climb",
  "kneel", "knock", "drop", "startled", "cry", "nod", "talk" }

-- play action `name` at second t. o = { walking = true (use the walk clip under it), ph = clip phase }
function A.play(r, name, t, o)
  o = o or {}
  local a = A.LIST[name]; assert(a, "no action " .. tostring(name))
  if clipFn then clipFn(r, (o.walking and a.walkClip) or a.clip, (o.ph or 0) + math.max(t, 0)) end
  if a.keys then
    local P = sample(a.keys, math.max(t, 0))
    if a.cyc then a.cyc(math.max(t, 0), P) end
    -- DY is keyed for a floor sit (-1.5); a higher seat drops the body less (flat legs need the hips at seat + 0.5)
    if o.seat and P.DY then P.DY = P.DY * (1.5 - o.seat / r:GetScale()) / 1.5 end
    if o.back and P.BK then P.BK = P.BK * o.back / 0.9 end   -- stand clear of a deep seat: start further out, slide further back
    apply(r, P, o.walking)
  end
  if name == "climb" then r:SetAttribute("QA_Air", true) end
  if name == "sitDown" or name == "standUp" or name == "kneel" then r:SetAttribute("QA_Air", true) end
  if o.walking then r:SetAttribute("QA_Walk", true) end
end

-- where a carried prop goes: between both hands, turned with the torso (from the joints, so it is right before solve())
function A.handsCF(r, dy)
  local hrp, s = r.HumanoidRootPart, r:GetScale()
  local rj = joint(r, "RootJoint")
  local torso = hrp.CFrame * rj.C0 * rj.Transform * rj.C1:Inverse()
  local function tip(n) local m = r.Torso[n]; return (torso * m.C0 * m.Transform * m.C1:Inverse()) * Vector3.new(0, -1.0 * s, 0) end
  return CFrame.new((tip("Right Shoulder") + tip("Left Shoulder")) / 2 + Vector3.new(0, (dy or 0) * s, 0)) * (torso - torso.Position)
end

-- self-check: keys are in time order and every action names a known clip (run once; cheap)
for n, a in A.LIST do
  assert(a.clip, n .. ": no clip")
  if a.keys then for i = 2, #a.keys do assert(a.keys[i][1] > a.keys[i - 1][1], n .. ": keys out of order") end end
end
return A

end)()
---------------------------------------------------------------- gait: the Old Souls run and walk (zaiyh 2026-12-23)
-- zaiyh rejected the Mixamo run/walk clips ("It's not supposed to walk ... copy Old Souls"). Old Souls (57-60 s the walk
-- away, 102-104 s the morning walk, 158-160 s the guards and Gus running in) moves R6 bodies the classic way, pushed far:
-- straight limbs on big pendulum swings, opposite arm and leg, the body pitched forward, a bounce on every step, the
-- limbs snapping to the ends of the swing and hanging there. Measured off its frames:
--   run : legs about +-60, arms about +-70 and a little out, lean about 20, about 1.5 cycles a second, airborne at full split
--   walk: legs about +-38, arms about +-30, lean about 5, about 0.8 cycles a second, feet stay on the ground
-- gait(r, kind, t, o): t = seconds (a pure function of time), o = { k = 0..1 blend in/out, rate = cycles/s, ph = phase,
--   lean = extra forward lean, armK = arm swing scale (0 when a pose owns the arms), RA / LA = a fixed arm pose }
local GAIT = {
  run  = { leg = 60, arm = 72, out = 10, lean = 20, twist = 10, hop = 0.5, sink = 0.5, rate = 1.5, head = 14, snap = 0.7, kick = 6 },
  jog  = { leg = 46, arm = 52, out = 8,  lean = 12, twist = 8,  hop = 0.3, sink = 0.6, rate = 1.25, head = 8, snap = 0.75, kick = 4 },
  walk = { leg = 38, arm = 32, out = 4,  lean = 5,  twist = 6,  hop = 0.0, sink = 1.0, rate = 0.8, head = 3, snap = 0.85, kick = 0 },
}
local function gait(r, kind, t, o)
  o = o or {}
  local g = GAIT[kind]; local k = o.k or 1
  local ph = (t * (o.rate or g.rate) + (o.ph or hash(r.Name))) * math.pi * 2
  local s = math.sin(ph)
  local sw = (s < 0 and -1 or 1) * math.abs(s) ^ g.snap          -- snaps to the ends of the swing and hangs
  local leg = g.leg * sw * k
  local lean = (g.lean + (o.lean or 0)) * k
  local armK = o.armK or 1
  local Pz = {
    RL = leg + lean + g.kick * k, LL = -leg + lean + g.kick * k,               -- the legs come back under the pitched body
    BF = -lean, BT = g.twist * sw * k,   -- on these rigs a bare BF tips the body BACK (measured 2026-12-23), so the lean goes in negative                            -- shoulders turn against the hips
    HU = g.head * k, HT = -g.twist * sw * k,                     -- the face stays up and forward
    RA = o.RA or { -g.arm * sw * k * armK, g.out * k }, LA = o.LA or { g.arm * sw * k * armK, g.out * k },
    -- the body sinks as the legs split (feet stay down in a walk); a run leaves the ground at full split
    HOP = (g.hop * math.abs(sw) - 2 * (1 - math.cos(rad(g.leg * math.abs(sw)))) * g.sink) * k,
  }
  Act.apply(r, Pz, false)
  r:SetAttribute("QA_Walk", true)
  return sw
end
---------------------------------------------------------------- V1: shots s1-s7 (projects/streetlight/shots.md, plan_yes 2026-12-24), 30 fps
-- Cuts = each row's first word in words.json: s1 0 ("In"), s2 2.11 ("over"), s3 3.97 ("Tonight,"), s4 4.93 ("went"),
-- s5 6.08 ("Only"), s6 7.50 ("Me"), s7 8.38 ("It"), end 9.69 ("Mum" = s8).
-- The door of number 7 on Lamp Street at night. PLAN coordinates everywhere (x east, z north; Wp turns them into world).
-- Marks: door (-16.1, 153.3); their lamp Lamp_7 (-10, 147.2); garden wall along x = -8; the road is x -7..7.
local FPS = 30
local CUTS = { 0, 2.11, 3.97, 4.93, 6.08, 7.50, 8.38, 9.69 }
local END = CUTS[#CUTS]
local SL_V = 4
local G = 9.2                                   -- the road at number 7; their garden path lies at 8.0-8.6, the door step at 8.45
local WK = workspace.Wickham
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local Move = require(SS.SLMove:Clone())
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}
local function after(f) AFTER[#AFTER + 1] = f end
local function face(r, who, emo)   -- who = the head's owner (Eli for the boy, Mom for Mum); a missing key puts the drawn face back
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end   -- R6Actions channels: RA/LA = { up, out }, BF, BT, HU, HT, HOP
-- stand an actor at plan (x, z) facing the plan angle a (degrees: 0 = east, 90 = north), feet on whatever is under them
local function stand(who, x, z, a, y)   -- y = the height of the feet when the ground under them steps (door step, threshold)
  local r = actor(who); local c, s = math.cos(rad(a)), math.sin(rad(a))
  put(r, 52000 - x, 15, z, 52000 - (x + c * 10), z + s * 10, y and { y = y } or nil); return r
end
local function ang(x, z, tx, tz) return math.deg(math.atan2(tz - z, tx - x)) end
local function alerp(a, b, k) local d = (b - a + 180) % 360 - 180; return a + d * k end   -- the short way round

---------------------------------------------------------------- their lamp: stutters, dips on "dies", shakes on "ours", flashes and dies on "out"
local LAMP = WK.Lamps.Lamp_7
local LX, LZ, LY = -10, 147.2, 21.3
local T_FLASH, T_DEAD = CUTS[4] + 0.35, CUTS[4] + 0.45
local function lampF(T)
  if T >= T_DEAD then local k = (T - T_DEAD) / 0.13; return k >= 1 and 0 or 1.9 * (1 - k) ^ 1.6 end   -- dies over four frames like a filament (a one-frame cut to black is a whole-frame jump)
  if T >= T_FLASH then return lerp(1, 1.9, clamp((T - T_FLASH) / 0.05)) end
  local f = 1
  if T < 0.2 then f = 0.3 + 0.7 * (T / 0.2) end                                         -- frame 0: already stuttering
  local function dip(t0, len, low) if T >= t0 and T < t0 + len then local k = (T - t0) / len; f = math.min(f, lerp(low, 1, math.abs(k * 2 - 1) ^ 2)) end end
  dip(0.55, 0.14, 0.45); dip(1.6, 0.12, 0.5); dip(CUTS[2] + 0.5, 0.2, 0.35); dip(CUTS[2] + 1.3, 0.42, 0.2)   -- s2: dips on 'house', longer on 'dies'
  -- the buzz (plan row s2: 'the lamp buzzes and dims on the word'): a small fast flutter from the first third of a second,
  -- growing through s2 into the shaking of s3, so the light on the two of them is never still. Without it the pair
  -- stood in a steady pool between two dips and s2 measured 3.0 of motion against Old Souls' 5.5 (video_check 66%)
  if T >= 0.3 and T < CUTS[3] then
    local a = T < CUTS[2] and 0.08 or lerp(0.12, 0.22, (T - CUTS[2]) / (CUTS[3] - CUTS[2]))
    f = f * (1 - a * clamp(0.5 + math.noise(T * 23, 7.7)))
  end
  if T >= CUTS[3] then f = f * (0.66 + 0.68 * math.noise(T * 19, 4.2)) end                 -- s3: shaking fast
  return math.clamp(f, 0.08, 1.2)
end
local function lamp(T)
  local f = lampF(T)
  local key = P:FindFirstChild("Key7")
  if not key then   -- the pool their lamp throws on the two of them: the only light that is theirs
    key = Instance.new("Part"); key.Name = "Key7"; key.Size = V(0.2, 0.2, 0.2); key.Transparency = 1; key.Anchored = true; key.CanCollide = false; key.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Angle = 84; l.Range = 34; l.Color = Color3.fromRGB(255, 212, 164); l.Shadows = true; l.Parent = key
    key.CFrame = CFrame.lookAt(Wp(LX, LZ, LY - 0.9), Wp(-12.4, 152.4, 10.4)); key.Parent = P
  end
  local wide = T >= CUTS[4] and 1.6 or 1                                                 -- s4, seen from across the road: the pool has to read on the house front
  -- 8 on the house front in s4 (as before). 3.2 on the two of them in s1-s3: at 5, with the street lamps already taken
  -- down to 0.72, Mum's face (she stands nearer the lamp head) graded to near-white in s2 and s3 (luma 0.9, 2026-12-25)
  key.SpotLight.Brightness = (T >= CUTS[4] and 8 or 3.2) * f; key.SpotLight.Enabled = f > 0.02; used[key] = true
  for _, d in LAMP:GetDescendants() do
    if d:IsA("Light") then
      local b = d:GetAttribute("B0"); if not b then b = d.Brightness; d:SetAttribute("B0", b) end
      d.Brightness = b * f * 1.5 * wide; d.Enabled = f > 0.02
    elseif d:IsA("BasePart") and (d.Name == "Glass" or d.Name == "Glow") then
      local c = d:GetAttribute("C0"); if not c then c = d.Color; d:SetAttribute("C0", c); d:SetAttribute("M0", d.Material.Name) end
      d.Color = Color3.fromRGB(26, 26, 30):Lerp(c, math.min(f, 1)); d.Material = f > 0.12 and Enum.Material[d:GetAttribute("M0") or "Neon"] or Enum.Material.Glass
    end
  end
  -- 'Pop': a curl of smoke off the lamp head
  for i = 1, 4 do
    local n = "Smoke" .. i; local q = P:FindFirstChild(n)
    if not q then q = Instance.new("Part"); q.Name = n; q.Shape = Enum.PartType.Ball; q.Material = Enum.Material.SmoothPlastic; q.Color = Color3.fromRGB(150, 150, 156); q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CastShadow = false; q.Parent = P end
    local tt = T - T_DEAD - 0.1 - i * 0.09
    if tt > 0 then
      q.Size = V(1, 1, 1) * (0.5 + 0.9 * tt); q.Transparency = math.min(0.95, 0.45 + 0.5 * tt)
      q.Position = Wp(LX + 0.4 * math.sin(tt * 2.2 + i), LZ + 0.3 * math.cos(tt * 1.7 + i * 2), LY + 2.2 + 1.9 * tt); used[q] = true
    else park(q) end
  end
  return f
end

---------------------------------------------------------------- the door of number 7 and the light behind it
local DOORPARTS = {}
for _, d in WK.Buildings.H7_Boy:GetDescendants() do
  if d:IsA("BasePart") and (d.Name == "Door" or d.Name == "Panel" or d.Name == "Knob") then
    local x, z = 52000 - d.Position.X, d.Position.Z
    -- the front door only. A run that stopped with the door open leaves the leaf outside this box: the Rest stamp finds it
    if d:GetAttribute("Rest") or (x > -17.5 and x < -15.3 and z > 150.5 and z < 156) then DOORPARTS[#DOORPARTS + 1] = d end
  end
end
local T_OPEN = CUTS[5] + 0.3
local function door(T)
  local k = ease((T - T_OPEN) / 0.35)
  local hinge = Wp(-16.05, 151.7, 0)
  local turn = CFrame.new(hinge) * CFrame.Angles(0, rad(100) * k, 0) * CFrame.new(-hinge)
  for _, d in DOORPARTS do
    local rest = d:GetAttribute("Rest"); if not rest then rest = d.CFrame; d:SetAttribute("Rest", rest) end
    d.CFrame = turn * rest
  end
  local s = P:FindFirstChild("Spill")
  if not s then
    s = Instance.new("Part"); s.Name = "Spill"; s.Size = V(0.2, 0.2, 0.2); s.Transparency = 1; s.Anchored = true; s.CanCollide = false; s.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Angle = 70; l.Color = Color3.fromRGB(255, 206, 150); l.Range = 22; l.Shadows = true; l.Parent = s; s.Parent = P
  end
  s.CFrame = CFrame.lookAt(Wp(-18.6, 153.3, 12.6), Wp(-12, 153.3, 10.4)); s.SpotLight.Brightness = 4.5 * k; used[s] = true
  return k
end

---------------------------------------------------------------- the boy and Mum
local B0, B1 = V(-11.6, 0, 152.5), V(-12.1, 0, 152.5)      -- he is pulled half a step back
local M0, M_DOOR, M_IN = V(-12.96, 0, 153.76), V(-14.3, 0, 153.9), V(-15.9, 0, 154.1)
local Y_STEP, Y_SILL = 8.45, 9.4                      -- the door step and the threshold (the house stands on a stone base)
local GM0
local T_PULL = CUTS[2] + 1.6                        -- s2: she pulls him half a step back
local T_GO = CUTS[4] + 0.55                         -- after the pop she turns for the door
local T_STEP = CUTS[5] + 0.8                        -- s5: she steps in
local T_TURN = CUTS[5] + 0.95                       -- and looks back up at the lamp from the doorway
local function boy(T)
  local p = B0:Lerp(B1, ease((T - T_PULL) / 0.3))
  local aL = ang(p.X, p.Z, LX, LZ); local aM = ang(p.X, p.Z, M_IN.X, M_IN.Z)
  -- s6: he turns from the dead lamp to her. His HEAD leads over 19 frames and his shoulders follow a little (the
  -- first take turned his whole body 105 degrees in 9 frames: six whole-frame jumps in video_check)
  local turn = ease((T - (CUTS[6] + 0.04)) / 0.62); local turnB = ease((T - (CUTS[6] + 0.14)) / 0.62)
  local b = stand("Boy", p.X, p.Z, alerp(aL, aM, 0.3 * turnB))
  clip(b, "breathing_idle", T)
  local up = 16 + 8 * ease((T - 1.6) / 0.3) + 6 * ease((T - (CUTS[3] + 0.3)) / 0.12)        -- eyes up at the lamp, further on 'ours'
  local flinch = ease((T - T_FLASH) / 0.08) * (1 - ease((T - T_FLASH - 0.5) / 0.4))
  local sleeve = ease((T - (CUTS[3] + 0.6)) / 0.16) * (1 - ease((T - T_GO) / 0.3))             -- his hand finds her sleeve
  pose(b, { HU = up * (1 - turn) + 2 * turn - 6 * flinch, HT = -70 * turn, BF = 4 * flinch,
    RA = { 6 - 41 * sleeve + 16 * flinch, 4 + 2 * sleeve }, LA = { 6 + 14 * flinch, 4 } })
  local emo = "worry"
  if T >= CUTS[2] + 1.3 then emo = "dread" end
  if T >= T_FLASH and T < CUTS[5] then emo = "alarm" end
  if T >= CUTS[6] then emo = "worry" end
  face(b, "Eli", emo)
  return b
end
local function mum(T)
  local go = ease((T - T_GO) / (CUTS[5] - 0.05 - T_GO)); local step = clamp((T - T_STEP) / 0.4)
  local p = (M0 + (B1 - B0) * ease((T - T_PULL) / 0.3)):Lerp(M_DOOR, go)
  p = p:Lerp(M_IN, ease((step - 0.3) / 0.7))   -- up first, then in
  GM0 = GM0 or ground(52000 - M0.X, M0.Z, 15)
  local y = lerp(lerp(GM0, Y_STEP, ease(go * 1.3)), Y_SILL, ease(step * 1.6))
  local aL = ang(p.X, p.Z, LX, LZ)
  local a = alerp(alerp(aL, 180, ease((T - T_GO) / 0.4)), aL, ease((T - T_TURN) / 0.42))
  local m = stand("Mum", p.X, p.Z, a, y)
  local walking = (go > 0 and go < 1)
  if walking then gait(m, "walk", T, { armK = 0.3 }) else clip(m, "breathing_idle", T + 0.4) end
  local lift = math.sin(math.pi * clamp(step * 1.25))                                           -- the leading leg lifts onto the threshold
  local hand = ease((T - (CUTS[2] + 0.9)) / 0.14) * (1 - ease((T - T_GO) / 0.25))               -- s2: her hand takes his arm from behind
  local push = ease((T - (CUTS[5] - 0.15)) / 0.2) * (1 - ease((T - T_STEP) / 0.25))             -- s5: she pushes the door open
  local grip = ease((T - (CUTS[7] + 0.9)) / 0.22)                                                -- s7: her hand closes on the door frame
  local up = (14 + 8 * ease((T - (CUTS[3] + 0.3)) / 0.12)) * (1 - ease((T - T_GO) / 0.3)) + 20 * ease((T - T_TURN - 0.2) / 0.3)
  -- s7, plan row: 'her eyes stay on the lamp; she swallows': the chin dips and comes back at 0.25 s, and her chest lifts on a held breath
  local swallow = ease((T - (CUTS[7] + 0.2)) / 0.1) * (1 - ease((T - (CUTS[7] + 0.33)) / 0.17))
  local breath = ease((T - (CUTS[7] + 0.45)) / 0.5)
  up = up - 5 * swallow
  pose(m, { HU = up, RA = { 8 + 54 * hand, 4 - 39 * hand }, LA = { 6 + 78 * push - 40 * grip, 4 - 42 * grip }, BF = 3 * hand + 5 * push - 2.5 * breath, RL = (not walking) and 46 * lift or nil, LL = (not walking) and -8 * lift or nil }, walking)
  local emo = "worried2"
  if T >= CUTS[7] + 0.8 then emo = "sad2" end
  face(m, "Mom", emo)
  return m
end

---------------------------------------------------------------- the street: nobody stands idle
local function street(T)
  local list = {}
  local c = actor("Carter")                                           -- walks home up the road and touches his cap to a lamp
  local z = 144 + 3.6 * T                                             -- he passes their lamp (z 147.2) as he touches his cap; 3 studs nearer the lens than the first take, still a wide (0.26 of the frame's height at the shot's middle)
  put(c, 52000 + 3, 15, z, 52000 + 3, z + 30)
  gait(c, "walk", T)
  local cap = ease((T - 0.9) / 0.14) * (1 - ease((T - 1.45) / 0.2))
  if cap > 0 then pose(c, { RA = { 20 + 120 * cap, 10 * cap }, HT = 30 * cap }, true) end
  list[#list + 1] = c
  for i, n in { "LaneKid1", "LaneKid2" } do                              -- two kids run down the road through the nearest pool
    local k = actor(n); local kz = 157 + i * 2.4 - 7.0 * T; local kx = -1.2 + i * 1.8   -- plan row s1: 'the two kids run through the nearest pool'. 9 studs nearer than the first take (which ended 33 studs off, the shot's last third its stillest); they end 18 studs from the lens, a quarter of the frame's height
    put(k, 52000 - kx, 15, kz, 52000 - kx, kz - 30); gait(k, "run", T, { ph = i * 0.37 }); list[#list + 1] = k
  end
  return list
end

---------------------------------------------------------------- cameras: recipe numbers from shots.md; paths fixed by hand around the real garden wall and gate
local function shotCam(p0, p1, l0, l1, u, T, amp, roll)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)) * CFrame.Angles(0, 0, rad((roll or 0) * k)), T, amp)
end

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function scene(T)
  Move.at(T)
  local f = lamp(T); door(T)
  local b = boy(T); local m = mum(T)
  local ns = street(T)
  return b, m, ns, f
end

-- s1 "In this town, the streetlight goes out" WIDE, recipe 1 (lens at the knee 2.6, push 14%): the middle of the road
-- looking up the whole lit street to the works; their lamp stutters on the left with the two of them small under it
shot(1, "s1 the street", function(t, u, d, T)
  scene(T)
  local p0 = Wp(4.5, 121, G + 2.6); local l0 = Wp(-6.4, 165, G + 9.4); local l1 = Wp(-6.9, 165, G + 9.0)
  fireflies(T, p0, Wp(-3, 140, G + 5), 46)
  return shotCam(p0, p0 + (l1 - p0) * 0.14, l0, l1, u, T, 0.3), 46
end)
-- s2 "over the house of whoever dies next." FULL, recipe 2 (chest 3.4, fov 38, push 12%): from inside their garden,
-- south-south-east of them by the foot of their lamp: the two of them on their path, the door of number 7 behind
shot(2, "s2 their door", function(t, u, d, T)
  scene(T)
  local p0 = Wp(-11.0, 141.8, 11.7); local l0 = Wp(-12.2, 152.9, 10.8); local l1 = Wp(-12.3, 152.9, 11.0)
  fireflies(T, p0, l0, 38)
  return shotCam(p0, p0 + (l1 - p0) * 0.12, l0, l1, u, T, 0.3), 38
end)
-- s3 "Tonight, ours" WAIST, recipe 3 (push 13%): from beside the lamp looking down at them: their two faces turned up
-- to it, the light shaking on them (two people side by side do not fit a 9:16 waist frame from eye level: from the
-- lamp's side, Mum behind him sits higher in the frame and their heads are 0.8 apart across it, so both faces are clear)
shot(3, "s3 ours", function(t, u, d, T)
  scene(T)
  local l0 = Wp(-12.75, 153.1, 12.0); local p0 = Wp(-10.8, 147.6, 16.5)
  fireflies(T, p0, l0, 40)
  return shotCam(p0, p0 + (l0 - p0) * 0.13, l0, l0 + V(0, 0.1, 0), u, T, 0.3), 40
end)
-- s4 "went out. Pop." WIDE PULL, recipe 1 (hip 3.0, pull, roll 2): from across the road, through their gate: the lamp
-- head flashes and goes black, their path drops into the dark
shot(4, "s4 pop", function(t, u, d, T)
  scene(T)
  local p1 = Wp(6.4, 153.6, G + 3.0); local l0 = Wp(-11, 150.6, 15.0); local l1 = Wp(-11, 150.6, 15.3)
  local p0 = p1 + (l0 - p1) * 0.14                       -- the pull ends at the far kerb
  fireflies(T, p1, Wp(-5, 151.5, 13), 56)
  return shotCam(p0, p1, l0, l1, u, T, 0.3, 2), 56
end)
-- s5 "Only two people live there." FULL, recipe 2 (chest 3.4, push 12%): through the gate: she opens the door and warm
-- light cuts down the path across him; she steps in, he stays
shot(5, "s5 two people", function(t, u, d, T)
  scene(T)
  local p0 = Wp(-1.5, 153.3, G + 3.4); local l0 = Wp(-13.5, 153.4, 10.9); local l1 = Wp(-13.8, 153.4, 11.0)
  fireflies(T, p0, Wp(-12.4, 153.3, 12), 38, nil, 3.2)   -- over the path, none inside the hall
  return shotCam(p0, p0 + (l1 - p0) * 0.12, l0, l1, u, T, 0.3), 38
end)
-- s6 "Me and my mum." WAIST over Mum's shoulder from inside the hall, recipe 4 (a longer lens, fov 28, from 8 studs
-- back in the hall; push 12%): he turns from the dead lamp to her. At fov 26 from 7 studs his turning head filled the
-- frame and two frames of the turn read as whole-frame jumps (video_check 25.2 against a limit of 25)
shot(6, "s6 me and my mum", function(t, u, d, T)
  local b = scene(T); solve(b)
  local h = b.Head.Position
  local p0 = Wp(-19.9, 151.95, 11.7)
  fireflies(T, p0, Wp(-12.1, 152.5, 12.0), 28)
  return shotCam(p0, p0 + (h - p0) * 0.12, h + V(0, -0.5, 0), h + V(0, -0.4, 0), u, T, 0.25), 28
end)
-- s7 "It doesn't say which one." CLOSE on Mum, recipe 6 (dist 5, push 12%): she does not look back at him
shot(7, "s7 which one", function(t, u, d, T)
  local b, m = scene(T); solve(m)
  local h = m.Head.Position
  local p0 = Wp(-12.5, 150.2, h.Y + 0.1)
  firefliesOff()                                         -- behind her is the hall: no fireflies indoors
  local dir = (h - p0).Unit; p0 = h - dir * 5
  return shotCam(p0, p0 + dir * 5 * 0.12, h + V(0, -0.15, 0), h + V(0, -0.1, 0), u, T, 0.25), 32
end)

---------------------------------------------------------------- driver (the recorder: count / frame / finish; overlap_check: ACTORS/PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  if P:GetAttribute("SL_V") ~= SL_V then P:ClearAllChildren(); P:SetAttribute("SL_V", SL_V) end   -- shot props are rebuilt when their code changes
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.prep = solve
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("wick")
  if not loaded then preFaces(); loaded = true end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=wick", i, s.name:match("^%S+"))   -- set= picks the REC_SETGRADE entry
end
-- where each posed head lands in the 9:16 frame (% from the top, % from the left) and how tall the body is in frame
function M.faces(i)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, r in A:GetChildren() do
    local h = used[r] and r:FindFirstChild("Head")
    if h then
      local p = cf:PointToObjectSpace(h.Position)
      if p.Z < 0 then
        local y, x = 0.5 - p.Y / -p.Z / (2 * tv), 0.5 + p.X / -p.Z / (2 * tv * 9 / 16)
        if x > 0 and x < 1 and y > 0 and y < 1 then o[#o + 1] = string.format("%s %.0f %.0f body %.0f%%", r.Name, y * 100, x * 100, 5 * r:GetScale() / (2 * -p.Z * tv) * 100) end
      end
    end
  end
  return table.concat(o, ", ")
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed
  lamp(0.5); door(0); Move.rest(); firefliesOff()
  for _, d in LAMP:GetDescendants() do if d:IsA("Light") then d.Brightness = d:GetAttribute("B0") or d.Brightness; d.Enabled = true end end   -- back to the built strength: lamp() leaves it 1.5x, and the look stills recorded after a scene then measured a brighter street
  for _, q in P:GetChildren() do if q.Name == "Key7" or q.Name == "Spill" then q:Destroy() end end
end
return M
