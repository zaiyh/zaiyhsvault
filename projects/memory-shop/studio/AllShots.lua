-- Memory Shop helpers: rigs, faces and solve, from projects/streetlight/studio/SLGateStills.lua (approved in Streetlight).
local SS = game:GetService("ServerStorage")
local R = require(SS.SetRigs:Clone())
local Moods = require(SS.MSMoods:Clone())
local CAST = SS.MS_Cast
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
local A = workspace:FindFirstChild("MSActors") or Instance.new("Folder"); A.Name = "MSActors"; A.Parent = workspace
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
  local f = workspace:FindFirstChild("MSFacePre"); if f then f:Destroy() end
  f = Instance.new("Part"); f.Name = "MSFacePre"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Size = V(1, 1, 1); f.Transparency = 1
  f.CFrame = CFrame.new(0, -950, 0)
  local list, bad = {}, {}
  for k, v in FACES do local d = Instance.new("Decal"); d.Name = k; d.Texture = v; d.Parent = f; list[#list + 1] = d end
  f.Parent = workspace
  CP:PreloadAsync(list, function(id, st) if st ~= Enum.AssetFetchStatus.Success then bad[#bad + 1] = id .. " " .. st.Name end end)
  local t = os.clock(); while CP.RequestQueueSize > 0 and os.clock() - t < 8 do task.wait() end
  task.wait(1)
  workspace:SetAttribute("MSFaceBad", table.concat(bad, "; "))
  if #bad > 0 then warn("faces not loaded: " .. table.concat(bad, "; ")) end
end
-- seated at a desk: seat top y, facing (tx, tz); hips 90, a breathing upper body (the Mixamo sitting clips slump)
local function sit(r, x, seatY, z, tx, tz, t)
  put(r, x, seatY + 2, z, tx, tz, { y = seatY, dy = -1.5 }); clip(r, "breathing_idle", t or 0); hips(r, 90)
end


---------------------------------------------------------------- sets
local function Wp(x, z, y) return V(60000 - x, y or 0, z) end
FACEACC.Boy = FACEACC.Eli; FACEACC.Mum = FACEACC.Mom
local function bface(r, emo) local a = r:FindFirstChild(FACEACC.Eli); local id = FACES["Eli_" .. emo]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
FACEACC.Pike = "Accessory (Meshes/nladeAccessory)"
local function pface(r, emo) local a = r:FindFirstChild(FACEACC.Pike); local id = FACES["Pike_" .. (emo or "")]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
local function mface(r, emo) local a = r:FindFirstChild(FACEACC.Mom); local id = FACES["Mom_" .. emo]; local h = a and a:FindFirstChild("Handle"); if h and id and h:IsA("MeshPart") then h.TextureID = id; table.insert(PRE, id) end end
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

---------------------------------------------------------------- V1: shots s1-s5 (projects/memory-shop/shots.md), 30 fps
-- Cuts = each row's first word (words.json). s4 cuts in 0.2 s before "Clink" so the marble LANDS on the word (2.96).
-- PLAN coordinates (x east, z north); the room: door side x -11, jar wall x -34, counter front x -25.95, floor y 12.37.
local FPS, CUTS = 30, { 0.0, 0.88, 2.13, 2.75, 3.49, 5.66, 6.5, 7.91, 9.28, 10.25, 11.82, 13.44, 14.96, 16.22, 17.45, 18.88, 19.94, 20.99, 21.76, 22.49, 23.41, 24.21, 25.66, 26.55, 27.39, 28.41, 29.12, 29.86, 30.74, 31.48, 32.26, 32.99, 34.16, 35.26, 36.76, 38.21, 39.52, 40.41, 41.43, 42.3, 42.88, 43.67, 44.29, 46.17, 47.65, 48.53, 49.73, 51.41, 53.17, 54.05, 54.85, 55.93, 57.17, 58.01, 59.01, 59.77, 60.67, 62.05, 62.87, 64.47, 65.37, 66.35, 67.69, 69.9 }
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

---------------------------------------------------------------- s6-s63 (projects/memory-shop/shots.md). zaiyh on V1, 2026-12-26: "I do want
-- more movement": in every shot the main person moves the whole body, someone or something big moves too, and the world moves
-- (signs, washing, boats, tags, gulls, steam). Heights: ST street, QY quay, KF kitchen floor, GR garden, SH shed floor.
local ST, QY, KF, GR, SH = 13.2, 5.2, 18.66, 18.0, 18.45
local TB = workspace.TernBay
-- s1-s5 were approved with only the land and the shop standing (the town came later and showed through the window in s5):
-- those five shots are recorded without it; it waits in ServerStorage.MS_Away and comes back for every other shot
local function away(on)
  local f = SS:FindFirstChild("MS_Away"); if not f then f = Instance.new("Folder"); f.Name = "MS_Away"; f.Parent = SS end
  local v = f:FindFirstChild("V1Blocks") or TB:FindFirstChild("V1Blocks")
  if not v then                                          -- the plain stand-in houses that stood across the street then (library/sets/tern_bay/layout.luau)
    v = Instance.new("Model"); v.Name = "V1Blocks"; v.Parent = f
    for i, z in { 98, 116, 134, 152, 170, 188 } do local h = i % 2 == 0 and 12 or 11
      for j, q in { { Vector3.new(16, h, 14), CFrame.new(0, h / 2, 0), Color3.fromRGB(224, 196, 140), "Part" }, { Vector3.new(14, 1.7, 0.3), CFrame.new(0, 8.85, -7.15), Color3.fromRGB(84, 60, 42), "Part" }, { Vector3.new(2.6, 6.2, 0.3), CFrame.new(0, 3.1, -7.1), Color3.fromRGB(84, 60, 42), "Part" },
        { Vector3.new(17, 4.2, 7.5), CFrame.new(0, h + 2.1, -3.75), Color3.fromRGB(84, 90, 102), "WedgePart" }, { Vector3.new(17, 4.2, 7.5), CFrame.new(0, h + 2.1, 3.75) * CFrame.Angles(0, math.pi, 0), Color3.fromRGB(84, 90, 102), "WedgePart" } } do
        local d = Instance.new(q[4]); d.Anchored = true; d.CanCollide = false; d.Material = j > 3 and Enum.Material.Slate or Enum.Material.SmoothPlastic; d.Size = q[1]; d.Color = q[3]
        d.CFrame = CFrame.lookAt(Vector3.new(60000 - 18, 13.0, z), Vector3.new(60000, 13.0, z)) * q[2]; d.Parent = v end end
  end
  v.Parent = on and TB or f
  if on then for _, n in { "Town", "Dock", "Shed", "Home" } do local m = TB:FindFirstChild(n); if m then m.Parent = f end end
  else for _, m in f:GetChildren() do if m ~= v then m.Parent = TB end end end
end
away(false)                                              -- a run that stopped inside s1-s5 left it away
local CFn, ANG = CFrame.new, CFrame.Angles
local sin, cos, abs, max, min = math.sin, math.cos, math.abs, math.max, math.min
local function rgb(a, b, c) return Color3.fromRGB(a, b, c) end
local function ang(x0, z0, x1, z1) return math.deg(math.atan2(z1 - z0, x1 - x0)) end
local function k01(t, a, b) return ease((t - a) / (b - a)) end
-- set pieces changed for a shot go back by themselves: at the start of every frame and in finish()
local DIRTY = {}
local function setp(i, p, v) if not i then return end; if i:GetAttribute("O_" .. p) == nil then i:SetAttribute("O_" .. p, i[p]) end; DIRTY[i] = DIRTY[i] or {}; DIRTY[i][p] = true; i[p] = v end
local function movem(m, cf) if not m:GetAttribute("O_Piv") then m:SetAttribute("O_Piv", m:GetPivot()) end; DIRTY[m] = DIRTY[m] or {}; DIRTY[m].Piv = true; m:PivotTo(cf) end
local function putBack() for i, t in DIRTY do if t.Piv then i:PivotTo(i:GetAttribute("O_Piv")); i:SetAttribute("O_Piv", nil); t.Piv = nil end end; for i, t in DIRTY do for p in t do i[p] = i:GetAttribute("O_" .. p); i:SetAttribute("O_" .. p, nil) end end; table.clear(DIRTY) end
-- a run that ended without finish() (overlap_check never calls it) leaves its props standing and its set changes in place,
-- and this fresh module knows of neither (a bike hung in V1's s1, 2026-12-26): the first frame puts it all back
local function heal() local l, n = {}, 0
  for _, d in TB:GetDescendants() do for a, v in d:GetAttributes() do if a:sub(1, 2) == "O_" then l[#l + 1] = { d, a, v } end end end
  for pass = 1, 2 do for _, q in l do local d, a, v = q[1], q[2], q[3]; if (a == "O_Piv") == (pass == 1) then if a == "O_Piv" then d:PivotTo(v) else d[a:sub(3)] = v end; d:SetAttribute(a, nil); n = n + 1 end end end
  return n
end
local HOLD = {}                                          -- props of this file: parked unless a shot places them
local function prop(id, make) local m = P:FindFirstChild(id); if not m then m = make(); m.Name = id; m.Parent = P end; HOLD[m] = true; return m end
local function part(par, sz, cf, col, shape, mat) local q = Instance.new("Part"); q.Anchored = true; q.CanCollide = false; q.CanQuery = false; if shape then q.Shape = shape end; q.Size = sz; q.CFrame = cf; q.Color = col; q.Material = mat or Enum.Material.SmoothPlastic; q.Parent = par; return q end
local BALL, CYL = Enum.PartType.Ball, Enum.PartType.Cylinder
local function newM() local m = Instance.new("Model"); m.WorldPivot = CFn(); return m end
local function lookP(x, z, y, a) return CFn(60000 - x, y, z) * ANG(0, math.atan2(-cos(rad(a)), sin(rad(a))), 0) end   -- +Z of the result looks along plan angle a

---------------------------------------------------------------- the moving world
local SWAY = {}
local function sways(set, amp, T, sp)
  local f = TB:FindFirstChild(set); if not f then return end
  if not SWAY[set] then SWAY[set] = {}; for _, m in f:GetDescendants() do if m:IsA("Model") and m.Name:find("^Sway_") and m:GetAttribute("Hinge") then local h = m:GetAttribute("Hinge"); table.insert(SWAY[set], { m, h, hash(m:GetFullName() .. tostring(h.Position)) * 6.28, m.Name }) end end end
  for _, q in SWAY[set] do local n = q[4]; local k = amp
    if n == "Sway_KettleLid" then q[1]:PivotTo(q[2] * CFn(0, 0.07 * abs(sin(T * 21)), 0) * ANG(0, 0, 0.12 * sin(T * 17)))
    elseif n == "Sway_Bulb" then
    else if n == "Sway_Cloth" or n == "Sway_Flag" then k = amp * 2.6 elseif n == "Sway_Bell" then k = 2 end
      q[1]:PivotTo(q[2] * ANG(rad(k) * sin(T * (sp or 2.6) + q[3]), 0, rad(k * 0.5) * sin(T * (sp or 2.6) * 0.8 + q[3] * 2))) end
  end
end
local function boats(T) for _, m in TB.Dock:GetChildren() do local h = m:GetAttribute("Home"); if h then local p = hash(m.Name) * 6.28; m:PivotTo(h * CFn(0, 0.22 * sin(T * 1.9 + p), 0) * ANG(rad(2.4) * sin(T * 1.5 + p), 0, rad(4.5) * sin(T * 1.8 + p * 2))) end end end
local function clock(hr) for _, f in TB.Dock.HarbourClock:GetChildren() do local c = f:GetAttribute("Face"); if c then setp(f.HandH, "CFrame", c * ANG(0, 0, rad(hr * 30)) * CFn(0, 0.6, 0.02)); setp(f.HandM, "CFrame", c * ANG(0, 0, rad((hr % 1) * 360)) * CFn(0, 1.1, -0.04)) end end end
local function gull(i, x, z, y, a, T, sit_)
  local m = prop("Gull" .. i, function() local m = newM(); part(m, V(0.55, 0.5, 1.3), CFn(), rgb(246, 246, 242), BALL).Name = "B"; part(m, V(0.46, 0.46, 0.46), CFn(0, 0.28, 0.6), rgb(250, 250, 246), BALL).Name = "H"; part(m, V(0.12, 0.1, 0.34), CFn(0, 0.24, 0.92), rgb(240, 176, 70)).Name = "K"; part(m, V(0.4, 0.12, 0.6), CFn(0, 0.02, -0.75), rgb(238, 238, 236)).Name = "T"; for _, n in { "L", "R" } do part(m, V(1.6, 0.09, 0.56), CFn(), rgb(176, 188, 200)).Name = n end; return m end)
  local b = lookP(x, z, y, a); local fl = sit_ and 1.35 or 0.7 * sin(T * 13 + i)
  for n, o in { B = CFn(), H = CFn(0, 0.28, 0.6), K = CFn(0, 0.24, 0.92), T = CFn(0, 0.02, -0.75) } do m[n].CFrame = b * o end
  for n, s in { L = 1, R = -1 } do m[n].Size = sit_ and V(0.1, 0.4, 1.15) or V(1.6, 0.09, 0.56); m[n].CFrame = sit_ and b * CFn(s * 0.27, 0.06, -0.2) * ANG(rad(6), 0, 0) or b * CFn(s * 0.22, 0.1, 0) * ANG(0, 0, s * (sit_ and -fl or fl)) * CFn(s * (sit_ and 0.2 or 0.8), 0, sit_ and -0.2 or 0) end
end
local function gulls(T, x, z, y) for i = 1, 3 do local p = T * 0.9 + i * 2.1; gull(i, x + 7 * cos(p) + i, z + 6 * sin(p), y + i * 0.9 + 0.5 * sin(T * 2 + i), math.deg(p) + 90, T) end end
local function steam(id, p, T, col) for i = 1, 5 do local q = prop("Steam" .. id .. i, function() return part(nil, V(0.3, 0.3, 0.3), CFn(), col or rgb(246, 246, 246), BALL) end); q.CastShadow = false; local u = (T * 0.8 + i / 5) % 1; q.Material = Enum.Material.Neon; local s = 0.1 + 0.34 * u; q.Size = V(s, s, s); q.Transparency = 0.86 + 0.13 * u; q.CFrame = CFn(p + V(0.16 * sin(T * 3 + i), 1.5 * u, 0.12 * cos(T * 2 + i * 2))) end end
local function clearPanes() for _, q in { TB.Dunns.Window.Glass, TB.Dunns.Door.DoorGlass } do setp(q, "Material", Enum.Material.SmoothPlastic); setp(q, "Transparency", 0.93) end end
local function town(T, amp) clearPanes(); sways("Town", amp or 5, T, 3) end

---------------------------------------------------------------- props that act
local function marble(id, p, col, size)
  local q = prop("M_" .. id, function() local m = part(nil, V(1, 1, 1), CFn(), col, BALL, Enum.Material.Glass); m.Reflectance = 0.05; local l = Instance.new("PointLight"); l.Color = col; l.Range = 3.6; l.Brightness = 1.2; l.Parent = m; return m end)
  q.CastShadow = false; q.Size = V(size, size, size); q.CFrame = CFn(p); return q
end
local GOLD, BLUEM = rgb(255, 178, 64), rgb(56, 96, 235)
local function tip(r, side) hand(r, side); local a = r[side == "R" and "Right Arm" or "Left Arm"]; return (a.CFrame * CFn(0, -1.2 * r:GetScale(), 0)).Position end
local function jarAt(cf) JAR:PivotTo(cf); for _, q in PILE do q.CFrame = cf * q:GetAttribute("Rel") end end
local function ladyJar(cf)
  local m = prop("LadyJar", function() local j = JAR:Clone(); for _, d in j:GetDescendants() do if d:IsA("TextLabel") then d.Text = "ROSE" end end; local keep = 0; for _, d in j.Marbles:GetChildren() do if d:IsA("BasePart") then keep += 1; if keep > 1 then d:Destroy() else d.Color = GOLD; d.Transparency = 0; d.CFrame = j.WorldPivot * CFn(0.12, 0.24, -0.1); for _, l in d:GetChildren() do l:Destroy() end end end end; return j end)
  m:PivotTo(cf); return m
end
local function loaf(cf) local m = prop("HandLoaf", function() return SS.MS_Kit.Loaf:Clone() end); m:PivotTo(cf); return m end
local BK = {}
local function bk(id, x, z, y, a, o)                      -- any number of red bikes; same turning parts as bike()
  o = o or {}
  local m = prop("Bk_" .. id, function() local m = newM(); for _, d in KB:GetChildren() do local c = d:Clone(); c.CastShadow = true; c.Parent = m end; return m end)
  local base = lookP(x, z, y, a) * ANG(rad(o.pitch or 0), 0, rad(o.lean or 0))
  local function turn(p, q) local at, ax = KB:GetAttribute(p .. "_at"), KB:GetAttribute(p .. "_axis").Unit; return CFn(at) * CFrame.fromAxisAngle(ax, q) * CFn(-at) end
  local st = turn("steer", rad(o.steer or 0)); local w = o.roll or 0
  local T_ = { body = CFn(), steer = st, wheelF = st * turn("wheelF", w), wheelR = turn("wheelR", w), crank = turn("crank", o.crank or w * 0.4) }
  for _, d in m:GetChildren() do if d:IsA("BasePart") then d.CFrame = base * T_[d.Name:match("^(%w-)__")] * KB[d.Name].CFrame end end
  return base, st
end
local function grip(base, st, s) return (base * st * CFn(s * GRIP.X, GRIP.Y, GRIP.Z)).Position end
-- the boy wheels the bike at his side: he faces a, the bike rolls the same way on his R or L; run gait / pose first
local function wheelBy(b, id, x, z, y, a, side, dist, o)
  o = o or {}; local s = side == "R" and 1 or -1; local c, n = cos(rad(a)), sin(rad(a)); local off, fw = o.off or 1.75, o.fw or 0.72
  local base, st = bk(id, x + s * off * n + fw * c, z - s * off * c + fw * n, y, a + (o.turn or 0), { roll = dist / 0.92, steer = o.steer or 0, lean = o.lean or 0 })
  reach(b, side, grip(base, st, s), 1); return base, st
end
local function ride(b, x, z, y, a, T, o)                  -- on the saddle (or up on the pedals), both hands on the bars
  o = o or {}; local c, n = cos(rad(a)), sin(rad(a)); local base, st = bk(1, x, z, y, a, { roll = o.roll, crank = o.crank, pitch = o.pitch, lean = o.lean, steer = o.steer })
  local sd = (base * CFn(0, 2.6, -0.62 + (o.sh or 0))).Position; put(b, sd.X, 16, sd.Z, sd.X - 10 * c, sd.Z + 10 * n, { y = sd.Y - 1.72 + (o.up or 0.85) - 0.85 }); clip(b, "breathing_idle", T)
  pose(b, { BF = -(o.fwd or 14), HU = o.HU or 8, HT = o.HT or 0, RL = o.RL or 40, LL = o.LL or 40, RA = { 60, 0 }, LA = { 60, 0 } })
  if not o.freeR then reach(b, "R", grip(base, st, -1), 1) end; reach(b, "L", grip(base, st, 1), 1); return base, st
end
local function walk(who, x0, z0, x1, z1, u, T, y, o)      -- a straight walk, feet in step with the ground
  o = o or {}; local r = stand(who, lerp(x0, x1, u), lerp(z0, z1, u), o.a or ang(x0, z0, x1, z1), y); gait(r, o.kind or "walk", T, { rate = o.rate, armK = o.armK }); return r
end
local function idle(who, x, z, a, y, T, Pz) local r = stand(who, x, z, a, y); clip(r, "breathing_idle", T); pose(r, Pz or {}); return r end
local function seat(who, x, z, a, sy, T, Pz) local r = actor(who); put(r, 60000 - x, sy + 2, z, 60000 - (x + 10 * cos(rad(a))), z + 10 * sin(rad(a)), { y = sy, dy = -2 }); clip(r, "breathing_idle", T); Pz = Pz or {}; Pz.RL = Pz.RL or 90; Pz.LL = Pz.LL or 90; pose(r, Pz); return r end
local function tex(r, acc, id) local a = r:FindFirstChild(acc); local h = a and a:FindFirstChild("Handle"); if h and id and h.TextureID ~= id then h.TextureID = id end end
local TF = { F1_pity = "rbxassetid://103199512978475", F1_down = "rbxassetid://97135570888895", F2_pity = "rbxassetid://73457015870162", F2_down = "rbxassetid://134469563881828", F3_pity = "rbxassetid://93806909798329", F3_down = "rbxassetid://119808248498772", Husband_glad = "rbxassetid://98616603794804", Husband_lost = "rbxassetid://113337502384354" }
for k, v in TF do FACES["TF_" .. k] = v end               -- loaded with the rest before frame 1
local function tface(r, n) tex(r, "TownFace", TF[n]) end
local function dface(r, talk) tex(r, FACEACC.Pike, FACES[talk and "Pike_relief_talk" or "Pike_relief"]) end
local function talks(T) return math.floor(T * 8) % 2 == 0 end
for _, q in { { "Mom_weep", "rbxassetid://125056189652261" }, { "Mom_weep_talk_0", "rbxassetid://107613085623915" }, { "Mom_weep_talk_1", "rbxassetid://85197388075783" }, { "Mom_weep_shut", "rbxassetid://127079856649344" }, { "Mom_weep_shut_talk_0", "rbxassetid://115132215923105" }, { "Mom_low", "rbxassetid://126397026702168" }, { "Mom_low_talk", "rbxassetid://73814149834696" }, { "Mom_uneasy", "rbxassetid://90450779779199" } } do FACES[q[1]] = q[2] end
local function weep(m, T, shut, on) mface(m, (shut and "weep_shut" or "weep") .. (on and math.floor(T * 9) % 2 == 0 and "_talk_0" or on and not shut and "_talk_1" or "")) end
local function mumTalk(m, emo, T, on) if emo == "sad" then mface(m, on and math.floor(T * 9) % 2 == 0 and "low_talk" or "low") else mface(m, on and (emo .. "_talk_" .. (math.floor(T * 9) % 3)) or emo) end end   -- her half-shut "sad" set reads as scornful
local function headP(r) solve(r); return r.Head.Position end
-- `reach` only aims an arm: a body too far away leaves the hand in the air (34 of 58 shots, 2026-12-26). hold() walks the body to
-- where the hands land on their targets (at most `cap` studs), then aims both; carryAt() keeps a thing at arm's length in front
local function hold(r, tR, tL, cap)
  local s = r:GetScale(); local left = cap or 1.6
  for _ = 1, 5 do
    solve(r); local add, n = V(0, 0, 0), 0
    for sg, tg in { [1] = tR or false, [-1] = tL or false } do if tg then
      local W = (r.Torso.CFrame * CFn(1.5 * sg * s, 0.5 * s, 0)).Position; local d = tg - W; local h = V(d.X, 0, d.Z); n += 1
      if h.Magnitude > 0.01 then add += h.Unit * (h.Magnitude - math.sqrt(max(0.02, (1.45 * s) ^ 2 - d.Y ^ 2))) end
    end end
    add = add / max(1, n); if add.Magnitude < 0.03 or left <= 0 then break end
    if add.Magnitude > left then add = add.Unit * left end
    left -= add.Magnitude; r:PivotTo(r:GetPivot() + add)
  end
  if tR then reach(r, "R", tR, 1) end; if tL then reach(r, "L", tL, 1) end
end
local function hold2(r, p, q, cap)                       -- two points, each to the hand on its own side
  solve(r); local c = r.HumanoidRootPart.CFrame; if c:PointToObjectSpace(p).X >= c:PointToObjectSpace(q).X then hold(r, p, q, cap) else hold(r, q, p, cap) end
end
local function carryAt(r, dist, dy, hw, hy)
  solve(r); local c = r.HumanoidRootPart.CFrame; local p = (c * CFn(0, dy, -dist)).Position
  reach(r, "R", p + c.RightVector * hw + V(0, hy or 0, 0), 1); reach(r, "L", p - c.RightVector * hw + V(0, hy or 0, 0), 1); return p, c
end
local function glare(z, y, k)                            -- two soft diagonal streaks: the shop window reads as glass
  for i = 1, 2 do local q = prop("Glare" .. i, function() local q = part(nil, V(0.01, 9, 0.5), CFn(), rgb(236, 246, 255), nil, Enum.Material.Neon); q.CastShadow = false; return q end); q.Size = V(0.01, 9, i == 1 and 0.55 or 0.2); q.Transparency = k or 0.86; q.CFrame = CFn(V(60011.2, y, z + i * 0.75)) * ANG(rad(32), 0, 0) end
end
local TAGT = SS.MS_Kit.Tag
local LINES = { "DAD'S BOAT", "SANK IN", "MARCH.", "DON'T SELL", "TODAY." }
local function tag(id, cf, k, age, blank, lines)                 -- the bikes' own luggage tag, loose: cf = middle of the paper, writing on -Z and +Z
  local m = prop("Tag_" .. id, function()
    local m = newM(); local src = TB.Shed.Bikes.Bike_08.Sway_Tag; local pp; for _, d in src.Tag:GetDescendants() do if d:IsA("BasePart") and d.Name == "paper" then pp = d end end
    local o = CFn(pp.Position) * src.Writing.CFrame.Rotation; local pc = rgb(250 - 44 * age, 242 - 54 * age, 218 - 78 * age)
    for _, d in src.Tag:GetDescendants() do if d:IsA("BasePart") then local c = d:Clone(); c.CFrame = o:Inverse() * d.CFrame; c.Anchored = true; if c.Name == "paper" then c.Color = pc end; c.Parent = m end end
    for _, f in { Enum.NormalId.Front, Enum.NormalId.Back } do local w = part(m, V(0.5, 0.68, 0.004), CFn(0, -0.115, f == Enum.NormalId.Front and -0.042 or 0.042), pc); w.Name = "Ink"; w.Transparency = 1; w.CastShadow = false; local g = Instance.new("SurfaceGui"); g.Face = f; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 520; g.LightInfluence = 0.3; g.Parent = w
      for i, s in LINES do local l = Instance.new("TextLabel"); l.Name = "L" .. i; l.BackgroundTransparency = 1; l.Size = UDim2.fromScale(1, 0.2); l.Position = UDim2.fromScale(0, (i - 1) * 0.2); l.Text = s; l.TextScaled = true; l.Font = Enum.Font.PatrickHand; l.TextColor3 = rgb(50 + 30 * age, 48 + 30 * age, 56 + 24 * age); l.Parent = g end end
    return m end)
  if abs(m:GetScale() - k) > 1e-3 then m:ScaleTo(k) end; m:PivotTo(cf); for _, c in m:GetChildren() do if c.Name == "Ink" then c.SurfaceGui.Enabled = not blank; for i = 1, 5 do c.SurfaceGui["L" .. i].Visible = i <= (lines or 5) end end end; return m
end
local function xz(x, z, y) return V(60000 - x, y, z) end
local function C(ex, ez, ey, tx, tz, ty, f, u, T, amp, dx, dz) return shotCam(xz(ex, ez, ey), xz(ex, ez, ey):Lerp(xz(tx, tz, ty), f) + V(-(dx or 0), 0, dz or 0), xz(tx, tz, ty), xz(tx, tz, ty), u, T, amp or 0.45) end
local MOOD = {}
local function sh(n, name, mood, fn) MOOD[n] = mood; shot(n, "s" .. n .. " " .. name, fn) end
local function onH(r, side) return tip(r, side) end
local function openCard() local c = SHOP.Door.Card; setp(c, "CFrame", c.CFrame * ANG(0, math.pi, 0)) end   -- the shop is open: the card shows OPEN to the street
local TOBYSHELF = CFn(xz(-33.5, 132.35, 17.32)) * JP0.Rotation

---------------------------------------------------------------- the shop: s6-s9
do
  local function Q5(T, x)                                 -- the queue on its line, stepping up together
    local st = min(1, max(0, (T - CUTS[6]) / 0.7)); local names = { "Lady", "QOldMan", "QGirl", "QWoman", "QMan" }; local o = {}
    for i, n in names do local px = x + (i - 1) * 1.85 - 1.9 * st; o[n] = stand(n, px, 130.6 + (i % 2) * 1.5, 180, FL); gait(o[n], "walk", T + i * 0.13, { k = st < 1 and 0.6 or 0.12, rate = 1.1 }) end
    return o
  end
  sh(6, "my town", "shop", function(t, u, d, T)
    Q5(T, -23.6)
    local bx = -23.6 + 3.6 * u; local b = stand("Boy", bx, 135.9, 4, FL); gait(b, "walk", T, { rate = 1.1 }); wheelBy(b, 1, bx, 135.9, FL, 4, "R", 3.6 * u); boyFace(b, "glad")
    local dn = idle("Dunn", -29.6, 132.6, lerp(20, 175, k01(t, 0.1, 0.55)), FL, T, { BF = 0, HU = 14, RA = { lerp(40, 150, k01(t, 0.35, 0.8)), 4 }, LA = { 20, 6 } }); dface(dn)
    return C(-6.4, 134.6, FL + 4.4, -31, 133.9, FL + 6.8, 0.06, u, T), 88
  end)
  sh(7, "pay with memories", "shop", function(t, u, d, T)
    -- the near hand (R) holds each marble up beside the face, towards the lens
    local q = { { "Lady", -21.4, GOLD, 0 }, { "QMan", -18.9, rgb(96, 206, 150), 0.12 }, { "QGirl", -16.4, rgb(255, 128, 196), 0.24 } }
    for i, w in q do
      local step = (i == 1 and k01(t, 0.85, 1.35) or 0) * 0.9; local r = stand(w[1], w[2] - step, 129.6 + (i - 1) * 0.95, 166, FL)
      if i == 1 and t > 0.85 then gait(r, "walk", T, { rate = 1.2, k = 1 - k01(t, 1.2, 1.4) }) else clip(r, "breathing_idle", T + i); end
      local up = k01(t, w[4] - 0.2, w[4] + 0.3); pose(r, { HU = 4 + 8 * up, HT = 8 * sin(T * 3 + i), HOP = i == 3 and 0.22 * abs(sin(T * 7)) or 0, BT = 5 * sin(T * 2.4 + i) })
      reach(r, "R", headP(r) + V(0.75, -1.1 + 0.75 * up + 0.08 * sin(T * 5 + i), 1.95), 1)
      marble("q" .. i, onH(r, "R") + V(0, 0.3, 0), w[3], 0.6)
    end
    jarAt(TOBYSHELF); local dn = idle("Dunn", -29.2, 131.5 + 0.8 * u, 0, FL, T); dface(dn)
    return C(-27.4, 135.4, FL + 4.2, -19.6, 130.4, FL + 3.5, 0.1, u, T, 0.5, 0.3, -0.3), 66
  end)
  sh(8, "lady paid bread", "shop", function(t, u, d, T)
    local g = k01(t, 0, 0.42); local L = idle("Lady", -24.45, 132.5, lerp(165, 120, k01(t, 0.35, 0.95)), FL, T, { BF = 6 - 6 * g, HU = 2, HT = 16 * (1 - g), BT = 5 * sin(T * 3) })
    local dn = stand("Dunn", -29.0, 133.0, -8, FL); clip(dn, "breathing_idle", T); pose(dn, { BF = -12 * (1 - g), HU = 2 }); dface(dn)
    local lp = xz(lerp(-27.2, -26.3, g), 133.7, FL + lerp(3.7, 3.35, g)); hold(L, lp + V(-0.55, -0.25, 0), nil, 0.25); if g < 0.7 then hold(dn, nil, lp + V(0.6, -0.1, 0), 0.9) end
    lp = onH(L, "R") + V(0.2, 0.42, 0); loaf(CFn(lp) * ANG(0, rad(30), rad(6 * sin(T * 4)))); steam("l", lp + V(0, 0.3, 0), T)
    local m = k01(t, 0.4, 0.85); reach(L, "L", xz(-26.6, 131.4, FL + lerp(4.6, 3.1, m)), 1); marble("gold", onH(L, "L") + V(0.1, 0.12, 0), GOLD, 0.42)
    ladyJar(CFn(xz(-26.8, 130.3 + 0.5 * k01(t, 0.5, 1.1), TOP)) * ANG(0, rad(200), 0))
    local b = idle("Boy", -22.2, 135.7, 248 + 8 * sin(T * 2), FL, T, { HT = -8, HU = 2, HOP = 0.1 * abs(sin(T * 6)) }); boyFace(b, "glad")
    return C(-22.0, 138.9, FL + 5.5, -26.0, 132.4, FL + 3.6, 0.13, u, T), 50
  end)

  sh(9, "wedding day", "shop", function(t, u, d, T)
    local jc = CFn(xz(-26.3, 131.9, TOP)) * ANG(0, rad(180), 0); ladyJar(jc * CFn()); local slot = (jc * CFn(0, 1.5, 0)).Position
    local L = idle("Lady", -24.0, 131.8, 178, FL, T, { BF = -4, HU = -6, HT = 6 * sin(T * 4) })
    local k = k01(t, 0.32, 0.72); hold(L, slot + V(-0.45, 0.55 - 0.2 * k, 0.1), nil, 0.55)
    local p = (onH(L, "R") + V(0.25, 0, 0)):Lerp(slot + V(0, 0.2, 0), k01(t, 0.05, 0.36)); if t > 0.36 then p = (slot + V(0, 0.2, 0)):Lerp((jc * CFn(0.02, 0.42, 0)).Position, min(1, ((t - 0.36) / 0.26) ^ 2)) end
    local g = marble("gold", p, GOLD, 0.36); g.Transparency = 0.35
    for i = 1, 7 do local q = prop("Conf" .. i, function() return part(nil, V(0.05, 0.05, 0.02), CFn(), rgb(255, 255, 255), nil, Enum.Material.Neon) end); local a = T * 3 + i * 0.9; q.CFrame = CFn(p + V(0.11 * cos(a), 0.11 * sin(a * 1.3 + i), 0.1 * sin(a))) end
    return C(-30.6, 131.6, FL + 5.5, -25.6, 131.85, FL + 3.85, 0.13, u, T, 0.3), 44
  end)
end

---------------------------------------------------------------- the street: s10-s16
do
  sh(10, "past her husband", "street", function(t, u, d, T)
    town(T); gulls(T, -2, 120, 30); openCard()
    local up, op, dr = k01(t, -0.35, 0.3), k01(t, 0.15, 0.45), k01(t, 0.95, 1.3)
    local h = stand("Husband", lerp(-9.6, -8.2, up), lerp(138, 135.6, up), lerp(0, 285, up), 12.4); clip(h, "breathing_idle", T); local arms = op * (1 - dr)
    pose(h, { BF = -10 * (1 - up) - 8 * dr, HU = 6 - 26 * dr, HT = lerp(0, 30, k01(t, 0.7, 1.1)), RA = { 20 + 65 * arms, 10 + 40 * arms }, LA = { 20 + 65 * arms, 10 + 40 * arms }, RL = 60 * (1 - up), LL = 60 * (1 - up), DY = -0.9 * (1 - up) })
    tface(h, t > 0.95 and "Husband_lost" or "Husband_glad")
    local L = walk("Lady", -7.6, 129.3, -0.6, 134.6, u, T, 12.9, { rate = 1.25, armK = 0.4 }); local lp, lc = carryAt(L, 1.05, 0.25, 0.55); loaf(CFn(lp) * lc.Rotation)
    walk("BasketWoman", 1.5, 112, -1.5, 119, u, T, ST); walk("StreetBoy", 5, 124, 3, 110, u, T, ST, { kind = "jog" })
    return C(4.8, 145.4, ST + 2.9, -5.4, 133.0, ST + 4.4, 0.12, u, T, 0.45, -0.8, 0.4), 70
  end)
  sh(11, "smarter than her", "street", function(t, u, d, T)
    setp(TB.Dunns.Window.LedgeCloth, "Color", rgb(112, 76, 46)); town(T); glare(135.4, FL + 4.6, 0.93); local sr = k01(t, 0.4, 0.62) * (1 - k01(t, 0.95, 1.15)); local tn = k01(t, 1.2, 1.6)
    local b = idle("Boy", -15.1, 134.2 + 0.2 * sin(T * 1.6), lerp(24, -4, u) + 60 * tn, FL, T, { BT = 7 * sr + 4 * sin(T * 2), HT = lerp(26, -4, k01(t, 0, 0.6)), HU = 2 + 5 * sr, HOP = 0.16 * sr, RA = { 6 + 10 * sr, 0 }, LA = { 6 + 10 * sr, 0 } }); boyFace(b, t > 0.75 and "grin" or "smile")
    walk("QWoman", -19.5, 130.8, -20.5, 138.5, u, T, FL)
    local gl = prop("Gold", function() local q = part(nil, V(0.02, 0.62, 2.2), CFn(), rgb(255, 255, 255)); q.Transparency = 1; q.CastShadow = false; local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Left; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 220; g.LightInfluence = 0.2; g.Parent = q; local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.Size = UDim2.fromScale(1, 1); l.Text = "DUNN'S"; l.TextScaled = true; l.Font = Enum.Font.Garamond; l.TextColor3 = rgb(196, 134, 40); l.Parent = g; return q end); gl.CFrame = CFn(xz(-11.0, 133.75, FL + 2.0))
    return C(-4.4, 133.7, FL + 4.2, -14.6, 133.8, FL + 3.5, 0.13, u, T), 43
  end)

  sh(12, "only the bad ones", "shop", function(t, u, d, T)
    -- the bike stands side on between him and the counter: a hand on the saddle, a hand on the bars
    local rk = k01(t, 0.6, 0.9) * sin(T * 11); local base, st = bk(1, -23.7, 136.2, FL, 270, { lean = 3 * rk, steer = 9 * rk, roll = 0.5 * rk })
    local b = idle("Boy", -22.2, 136.2, 184 + 5 * sin(T * 3), FL, T, { BF = -14, HU = 4, HT = 14 * (1 - k01(t, 0.45, 0.7)), BT = 5 * sin(T * 4) })
    local pat = t < 0.5 and abs(sin(t * 12.6)) or 0
    hold2(b, (base * CFn(0, 2.68 + 0.5 * pat, -0.64)).Position, (base * st * CFn(0, 3.05, 0.45)).Position, 0.5)
    boyFace(b, t > 0.8 and "grin" or "glad"); local bk_ = JP0.Rotation * ANG(0, rad(180), 0); jarAt(CFn(xz(-27.0, 134.5, TOP)) * bk_); ladyJar(CFn(xz(-27.0, 133.2, TOP)) * bk_)
    marble("pulse", xz(-27.0, 134.5, TOP + 0.6 + 0.04 * sin(T * 6)), BLUEM, 0.3)
    walk("QMan", -13.5, 130, -17.5, 130.4, u, T, FL); walk("QWoman", -18.6, 130.4, -21.6, 130.2, u, T, FL)
    return C(-31.2, 134.2, FL + 5.7, -23.6, 135.7, FL + 3.0, 0.09, u, T, 0.5, 0, 0.3), 60
  end)
  local function displayBike() return bk("disp", -12.75, 137.5, FL + 1.37, 262, { steer = -14 }) end
  sh(13, "promised me", "early", function(t, u, d, T)
    setp(TB.Dunns.Window.LedgeCloth, "Color", rgb(112, 76, 46)); town(T); bk("disp", -13.0, 136.1, FL + 1.37, 262, { steer = -14 }); glare(130.4, FL + 4.6); local w = k01(t, 0.75, 0.9); local hp = 0.12 * abs(sin(T * 8.5))
    local b = idle("Boy", -10.1, 133.9, 178, 12.4, T, { BF = -9, HU = 8 + 3 * sin(T * 4), HT = lerp(-26, -12, k01(t, 0.2, 0.7)), HOP = hp }); boyFace(b, t > 0.45 and "awe" or "glad")
    reach(b, "R", xz(-11.35, 135.25 + (w * 0.3) * sin(T * 16), FL + 2.95 + hp), 1); reach(b, "L", xz(-11.35, 132.55, FL + 2.95 + hp), 1)
    local f = prop("Fog", function() local q = part(nil, V(0.02, 1, 1), CFn(), rgb(240, 246, 250), CYL); q.CastShadow = false; return q end); local s = 0.14 + 0.3 * k01(t, 0.1, 0.55); f.Size = V(0.02, s, s); f.Transparency = 0.6 + 0.35 * w; f.CFrame = CFn(xz(-11.22, 134.0, FL + 3.2))
    walk("Shopkeeper", 7, 141, 6, 132, u, T, ST); walk("QMan", 1, 128, -1, 137, u, T, ST)
    return C(-19.0, 135.6, FL + 4.9, -10.6, 134.7, FL + 3.3, 0.11, u, T, 0.45, 0, -0.4), 52
  end)

  local function oval(par, sz, cf, tr) local q = part(par, sz, cf, rgb(240, 248, 252)); local m = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = q; q.Transparency = tr; q.CastShadow = false; return q end
  local function handprint(id, y, z, k)                   -- a palm, four fingers and a thumb faint, with the gaps a real print has, flat on the pane
    local q = prop("Print" .. id, function() local q = part(nil, V(0.02, 1.3, 1.1), CFn(), rgb(255, 255, 255)); q.Transparency = 1; q.CastShadow = false
      for _, face in { Enum.NormalId.Left, Enum.NormalId.Right } do
        local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 300; g.LightInfluence = 0.6; g.Parent = q
        local c = Instance.new("Frame"); c.Size = UDim2.fromScale(1, 1); c.BackgroundTransparency = 1;  c.Parent = g; local fl = face == Enum.NormalId.Left and 1 or -1
        local function f(x, yy, w, h, r) local e = Instance.new("Frame"); e.AnchorPoint = Vector2.new(0.5, 0.5); e.Position = UDim2.fromScale(0.5 + fl * x, yy); e.Size = UDim2.fromScale(w, h); e.Rotation = fl * (r or 0); e.BorderSizePixel = 0; e.BackgroundColor3 = rgb(244, 248, 250); e.BackgroundTransparency = 0.74; e.Parent = c; local u = Instance.new("UICorner"); u.CornerRadius = UDim.new(0.45, 0); u.Parent = e end
        f(0, 0.74, 0.46, 0.3); f(-0.2, 0.42, 0.11, 0.28, -9); f(-0.07, 0.36, 0.115, 0.36, -3); f(0.065, 0.37, 0.115, 0.35, 3); f(0.195, 0.44, 0.1, 0.25, 9); f(0.35, 0.64, 0.12, 0.27, 48) end
      return q end)
    q.Size = V(0.02, 1.3 * k, 1.1 * k); q.CFrame = CFn(xz(-11.06, z, y))
  end
  sh(14, "boat got back", "early", function(t, u, d, T)
    setp(TB.Dunns.Window.LedgeCloth, "Color", rgb(112, 76, 46)); town(T); displayBike(); glare(131.0, FL + 4.6); handprint(1, FL + 3.35, 133.9, 0.85); handprint(2, FL + 4.05, 132.9, 1.1)
    local b = idle("Boy", -9.75, 134.85, 190, 12.4, T, { BF = -4, HT = lerp(30, 50, k01(t, 0.55, 0.95)), HU = lerp(-4, 6, k01(t, 0.6, 0.95)), BT = lerp(-4, 5, u), RA = { 14, 4 } }); reach(b, "L", xz(-11.0, lerp(134.6, 134.0, k01(t, 0.15, 0.6)), FL + lerp(2.2, 2.75, k01(t, 0.15, 0.6))), 1); boyFace(b, t > 0.8 and "worry" or "glad")
    walk("QMan", 2, 142, 1, 134, u, T, ST)
    return C(-5.6, 130.6, FL + 4.3, -10.7, 134.15, FL + 3.75, 0.1, u, T, 0.45, -0.2, 0), 58
  end)

  sh(15, "due at six", "early", function(t, u, d, T)
    town(T, 7); boats(T); gulls(T, 8, 70, 27); clock(t > 0.8 and 8.95 or 8.93)
    local tn = k01(t, -0.1, 0.35); local b = stand("Boy", -4.6 + 1.2 * u, 134.0, lerp(200, 285, tn) + 130 * k01(t, 1.08, 1.4), ST); clip(b, "breathing_idle", T); pose(b, { HOP = 0.4 * abs(sin(T * 7)) * tn, HU = 10, RA = { 20 + 115 * k01(t, 0.35, 0.6), 6 }, LA = { 20, 14 }, BT = 6 * sin(T * 4) }); boyFace(b, "glad")
    local s = walk("Shopkeeper", 8.4, 118, 5.8, 114, u, T, ST - 0.4); walk("BasketWoman", 3, 86, 0.5, 96, u, T, ST); walk("StreetBoy", -5, 92, -4, 76, u, T, ST - 0.2, { kind = "jog" })
    return C(-7.4, 151.6, ST + 4.4, 4.4, 96, ST + 5.6, 0.05, u, T, 0.45), 64
  end)
  sh(16, "couldn't wait", "early", function(t, u, d, T)
    town(T); local fl, go = k01(t, 0.24, 0.42), k01(t, 0.42, 0.98); local D = SHOP.Door; local hg = D:GetAttribute("Hinge")
    if not D:GetAttribute("O_Piv") then D.WorldPivot = hg end
    local bx = -7.5 - 6.2 * go; local b = stand("Boy", bx, 129.15, 180, bx < -11 and FL or 12.4 + 0.2); if t < 0.42 then clip(b, "breathing_idle", T); pose(b, { HOP = 0.5 * abs(sin(t * 15)), RA = { 30, 8 }, LA = { 30, 8 }, HU = 4 }) else gait(b, "run", T); pose(b, { RA = { 92, -8 }, LA = { 92, -8 } }) end
    boyFace(b, "grin")
    local open = k01(t, 0.55, 0.85)
    local card = D.Card; local cc = card.CFrame; setp(card, "CFrame", cc * ANG(0, rad(180 * fl), rad(10 * sin(T * 18) * (1 - open))))
    movem(D, hg * ANG(0, rad(96 * open), 0))
    SHOP.ShopBell:SetAttribute("Ring", t); walk("QOldMan", -6.6, 137, -6.8, 133.6, u, T, ST); walk("QWoman", -5, 142, -4.6, 138, u, T, ST)
    return C(-0.6, 124.6, ST + 3.0, -10.2, 129.6, FL + 3.7, 0.13, u, T), 52
  end)
end

---------------------------------------------------------------- the shop: s17-s22
do
  sh(17, "Mr. Dunn said", "shop", function(t, u, d, T)
    local bx = -20.6 + 4.6 * u; local b = stand("Boy", bx, 131.4 - 0.7 * u, -8, FL); gait(b, "walk", T, { rate = 1.15 }); wheelBy(b, 1, bx, 131.4 - 0.7 * u, FL, -8, "L", 4.6 * u); pose(b, { HT = 34 * k01(t, 0.7, 1.0), HU = 4 }); boyFace(b, "grin")
    local dn = idle("Dunn", -29.0, 135.6, -8, FL, T, { RA = { 30 + 130 * k01(t, 0.3, 0.65), 12 + 14 * sin(T * 14) }, HU = 2, BT = 5 * sin(T * 3) }); dface(dn)
    walk("QGirl", -23.4, 129.8, -24.8, 131.6, u, T, FL)
    return C(-12.7, 130.6, FL + 4.2, -20.5, 132.2, FL + 3.7, 0.1, u, T), 50
  end)
  sh(18, "see you tomorrow", "shop", function(t, u, d, T)
    local dn = idle("Dunn", -28.8, JP0.Position.Z + 1.55, -6 + 5 * sin(T * 3), FL, T, { BF = -10, BT = 6 * sin(T * 5), HU = 5 + 3 * sin(T * 6), HT = 5 * sin(T * 4), LA = { 128, 18 + 24 * sin(T * 15) }, RA = { 60, 0 } }); reach(dn, "R", (JP0 * CFn(0, 1.5, 0)).Position + V(0.2, 0, 0.1), 1); jarAt(JP0); dface(dn, t > 0.06 and t < 0.7 and talks(T))
    local bx = -24.6 + 3.4 * u; local b = stand("Boy", bx, 137.2, 10, FL); gait(b, "walk", T, { rate = 1.1 }); boyFace(b, "grin")
    local g = idle("QGirl", -24.4, 131.4, 170, FL, T, { HOP = 0.25 * abs(sin(T * 7)), RA = { 100, 8 }, HU = 12 }); marble("q3", onH(g, "R"), rgb(255, 128, 196), 0.34)
    return C(-21.0, 134.9, FL + 4.4, -29.0, 134.5, FL + 3.9, 0.13, u, T, 0.4, 0, 0.5), 58
  end)
  local function carry(dn, y) solve(dn); local c = dn.HumanoidRootPart.CFrame * CFn(0, 0, -1.3); local p = V(c.X, y, c.Z); jarAt(CFn(p) * c.Rotation * ANG(0, 0, rad(3 * sin(os.clock() * 0)))); reach(dn, "R", p + c.RightVector * 0.5 + V(0, 0.5, 0), 1); reach(dn, "L", p - c.RightVector * 0.5 + V(0, 0.5, 0), 1) end
  sh(19, "the memory jar", "shop", function(t, u, d, T)
    local a = lerp(20, 62, k01(t, 0.22, 0.72)); local w = k01(t, 0.4, 0.85); local dn = stand("Dunn", lerp(-29.4, -30.7, w), lerp(134.6, 133.3, w), a, FL); gait(dn, "walk", T, { rate = 1.2, k = 0.8 }); carry(dn, FL + lerp(2.5, 2.8, k01(t, 0.3, 0.8))); dface(dn)
    walk("QGirl", -23.6, 131.6, -24.6, 132, u, T, FL)
    return C(-23.2, 137.2, FL + 4.7, -29.3, 134.4, FL + 3.9, 0.16, u, T, 0.45, 0, 0), 50
  end)
  sh(20, "my name on it", "shop", function(t, u, d, T)
    local k = k01(t, 0, 0.45); jarAt(TOBYSHELF * ANG(0, rad(lerp(105, 0, k) + 5 * sin(max(0, t - 0.5) * 16) * (t > 0.5 and 1 or 0)), 0))
    local dn = idle("Dunn", -31.6, 134.9, 236, FL, T, { HU = 4 }); dface(dn); hold(dn, nil, TOBYSHELF.Position + V(-0.55, 0.72 + 0.1 * sin(T * 8), 0.95 - 0.3 * k), 1.0)
    local fg = prop("DunnHand", function() return part(nil, V(0.8, 0.8, 1.5), CFn(), rgb(255, 226, 205)) end); fg.Color = dn["Left Arm"].Color; fg.CFrame = CFn(TOBYSHELF.Position + V(-0.95, 0.72 + 0.07 * sin(T * 8), 1.75 - 0.42 * k)) * ANG(rad(6 * sin(T * 6)), rad(-8), rad(5))
    marble("pulse", TOBYSHELF.Position + V(0, 0.7, 0), BLUEM, 0.2)
    return C(-29.9, 131.7, 18.3, -33.3, 132.4, 18.02, 0.13, u, T, 0.3), 38
  end)
  sh(21, "nearly full", "shop", function(t, u, d, T)
    jarAt(TOBYSHELF); local g = marble("pulse", TOBYSHELF.Position + V(-0.7, 0.7, 0), BLUEM, 0.05); g.PointLight.Range = 6; g.PointLight.Brightness = 1.6 + 0.8 * sin(T * 6)
    local dn = stand("Dunn", lerp(-31.4, -29.2, u), 134.6 + 0.6 * u, 190, FL); gait(dn, "walk", -T, { rate = 1.0 }); pose(dn, { RA = { -34, -22 }, LA = { -34, -22 }, HU = 10, HT = 14 })
    return C(-14.6, 138.0, FL + 3.6, -33.4, 133.0, FL + 5.4, 0.13, u, T), 72
  end)
  sh(22, "didn't ask", "shop", function(t, u, d, T)
    local D = SHOP.Door; local hg = D:GetAttribute("Hinge"); if not D:GetAttribute("O_Piv") then D.WorldPivot = hg end; openCard(); movem(D, hg * ANG(0, rad(98), 0))
    local tn, go = k01(t, 0.8, 1.1), k01(t, 0.95, 1.6); local bx = -13.6 + 3.2 * go; local a = lerp(168, 0, tn); local b = stand("Boy", bx, 129.15, a, FL); if go > 0 then gait(b, "walk", T, { k = go, rate = 1.2 }) else clip(b, "breathing_idle", T); pose(b, { BF = -4 * k01(t, 0.2, 0.45), HU = 6, HT = 8 * sin(T * 3), HOP = 0.1 * abs(sin(T * 4)) }) end
    local base, st = bk(1, bx + 2.7, 129.15, 12.5, 0, { roll = 4 * go, steer = 6 * sin(T * 4) }); reach(b, "R", grip(base, st, -1), tn); reach(b, "L", grip(base, st, 1), tn)
    boyFace(b, t < 0.38 and "worry" or t < 0.7 and "worry_talk" or t < 1.0 and "worry" or "glad"); jarAt(TOBYSHELF); town(T)
    local dn = idle("Dunn", -17.0, 133.1 + 0.25 * sin(T * 2), -35, FL, T, { BT = 6 * sin(T * 2.2), HT = 6 }); dface(dn); walk("QWoman", -4, 134, -3, 124, u, T, ST)
    return C(-20.3, 131.9, FL + 4.5, -13.4, 129.2, FL + 4.0, 0.12, u, T), 46
  end)
end

---------------------------------------------------------------- the ride, gold: s23-s24
local gp = RaycastParams.new(); gp.FilterType = Enum.RaycastFilterType.Exclude
local function road(x, z) gp.FilterDescendantsInstances = { A, P, TB.Town }; local r = workspace:Raycast(xz(x, z, 15.2), V(0, -14, 0), gp); return r and r.Position.Y or 13 end
local function slope(x, z, dz) return math.deg(math.atan2(road(x, z) - road(x, z + dz), abs(dz))) end
do
  sh(23, "rode down", "gold", function(t, u, d, T)
    town(T, 9); boats(T); clock(5.85); local z = 60 - 25 * u; local x = 0.4 + 1.6 * sin(t * 2.6); local off = k01(t, 0.15, 0.45); local w = sin(T * 9)
    local b = stand("Boy", x, z, 270, 0); ride(b, x, z, road(x, z), 270 + 9 * cos(t * 2.6), T, { roll = -t * 27, crank = -t * 11, pitch = slope(x, z, -1.2), lean = -9 * cos(t * 2.6), fwd = 8, up = 0.85, RL = lerp(30, 66, off) + 4 * w, LL = lerp(50, 70, off) - 4 * w, HU = 12 }); boyFace(b, "grin")
    for i = 1, 3 do gull(i, -5 + i * 3.4 + u * 6, 40 - i * 3 - u * 8, 14 + i * 1.4 + 7 * u, 300, T) end
    walk("BasketWoman", -6.6, 40, -6.2, 46, u, T, road(-6.4, 43))
    local lz = 70 - 15 * u; return shotCam(xz(1.6, 70, road(1.6, 70) + 3.0), xz(-1.4, 57, road(-1.4, 57) + 3.4), xz(1.2, 44, road(1, 44) + 3.6), xz(1.6, 22, 9.4), u, T, 0.9) * ANG(0, 0, rad(1.4 * sin(t * 4))), 72
  end)
  sh(24, "to show Dad", "gold", function(t, u, d, T)
    town(T, 9); boats(T); local z = 54 - 17.5 * u; local x = 0.6 * sin(t * 5); local w = sin(T * 15)
    local b = stand("Boy", x, z, 270, 0); ride(b, x, z, road(x, z), 270, T, { roll = -t * 24, crank = -t * 15, pitch = slope(x, z, -1.2), lean = 6 * w, steer = 4 * w, fwd = 20, sh = 0.12, up = 0.93 + 0.08 * abs(w), RL = 14 + 13 * w, LL = 14 - 13 * w, HU = 24, HT = 8 * sin(T * 4) }); boyFace(b, t > 0.3 and "grin" or "glad")
    gulls(T, 2, 72, 22); walk("QWoman", 6.4, 60, 6.4, 54, u, T, road(6.4, 57)); walk("StreetBoy", -5.8, 64, -4.4, 50, u, T, road(-5, 57), { kind = "run" })
    return shotCam(xz(1.9, 40, road(1.9, 40) + 2.7), xz(2.1, 32, road(2.1, 32) + 2.6), xz(0.3, 54, road(0, 54) + 3.0), xz(0.1, 38, road(0, 38) + 3.1), u, T, 0.9) * ANG(0, 0, rad(-1.4 * sin(t * 5))), 60
  end)
end

---------------------------------------------------------------- the dock: s25-s29
local function lamp(i, on) local m = TB.Dock.Pier["PierLamp_" .. i]; setp(m.Glass.PointLight, "Enabled", on); if on then setp(m.Glass, "Color", rgb(255, 224, 158)) end end
local function corner(on) local m = TB.Dock.Corner.Sway_CornerLamp; setp(m.Glass.PointLight, "Enabled", on); setp(m.Glass, "Color", rgb(255, 224, 158)) end
local function netlap(id, r, T)
  local m = prop("Lap" .. id, function() local m = newM(); for i = -3, 3 do for s = -1, 1, 2 do part(m, V(0.06, 0.06, 2.5), CFn(i * 0.3, 0, 0) * ANG(0, rad(45 * s), 0), rgb(64, 128, 126)) end end; for i = -1, 1 do part(m, V(0.4, 0.4, 0.4), CFn(i * 0.8, 0.05, 0.9), rgb(236, 176, 84), BALL) end; return m end)
  solve(r); m:PivotTo(r.HumanoidRootPart.CFrame * CFn(0, -0.75, -1.7) * ANG(rad(-14 + 4 * sin(T * 6)), 0, rad(5 * sin(T * 5))))
end
do
  sh(25, "six o'clock", "gold", function(t, u, d, T)
    boats(T); sways("Dock", 5, T); gulls(T, 32, -30, 16); clock(t < 0.36 and 5.97 or 6.0)
    -- feet planted; the bike is held up over and just behind his head, a hand on each end of the frame
    local up = k01(t, -0.3, 0.45); local a = 262 + 6 * sin(T * 3); local b = stand("Boy", 42.9, -59.5, a, QY); clip(b, "breathing_idle", T); pose(b, { RA = { 160, 6 }, LA = { 160, 6 }, HU = 10, BT = 4 * sin(T * 4) }); boyFace(b, "glad")
    local base = bk(1, 42.9 - 0.8 * cos(rad(a)), -59.5 - 0.8 * sin(rad(a)), QY + lerp(2.5, 3.2, up) + 0.07 * sin(T * 6), a + 88, { lean = 3 * sin(T * 5), roll = -T * 3, steer = 12 * sin(T * 4) })
    hold2(b, (base * CFn(0, 0.95, 1.3)).Position, (base * CFn(0, 0.95, -1.28)).Position, 0.15)
    return C(45.0, -77.6, QY + 2.5, 37.4, -42, QY + 7.2, 0.07, u, T, 0.5), 62
  end)
  sh(26, "no boat", "gold", function(t, u, d, T)
    -- his dad's own berth, named, with nothing in it and no other boat in the picture; he is beside it, face to the lens
    boats(T); clock(6.1); sways("Dock", 7, T); local dn = k01(t, 0.1, 0.5)
    for i = 1, 6 do TB.Dock["Boat_" .. i]:PivotTo(CFn(0, -900, 0)) end
    for _, d in TB.Dock.EmptyMooring:GetDescendants() do if d:IsA("BasePart") and d.Name:find("Rope") then setp(d, "Transparency", 1) end end
    local eye = xz(29.4, -47.4, QY + 3.4); local bp = xz(35.0, -37.7, QY + 1.35)
    local bd = prop("Berth", function() local m = newM(); part(m, V(2.1, 1.25, 0.14), CFn(), rgb(238, 230, 206), nil, Enum.Material.Wood).Name = "Bd"; local w = part(m, V(1.95, 1.1, 0.01), CFn(0, 0, -0.08), rgb(238, 230, 206)); w.Transparency = 1; local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 90; g.LightInfluence = 0.5; g.Parent = w
      for i, q in { "DAD'S", "BOAT" } do local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.Size = UDim2.fromScale(1, 0.62); l.Position = UDim2.fromScale(0, (i - 1) * 0.42 - 0.02); l.Text = q; l.TextScaled = true; l.Font = Enum.Font.PatrickHand; l.TextColor3 = rgb(44, 60, 92); l.Parent = g end; return m end)
    bd:PivotTo(CFrame.lookAt(bp, V(eye.X, bp.Y, eye.Z)) * ANG(0, 0, rad(-3)))
    local b = idle("Boy", 37.6, -39.0, 212 - 14 * dn, QY, T, { BF = -7 * dn, HU = lerp(6, -9, dn), HT = lerp(-10, 8, dn) }); boyFace(b, t > 0.3 and "worry" or "glad")
    local base, st = bk(1, 38.8, -40.6, QY, 215, { roll = T * 2, steer = 8 * dn, lean = 3 * sin(T * 3) }); hold(b, nil, grip(base, st, 1), 0.3)
    return C(28.6, -47.6, QY + 3.5, 36.0, -38.4, QY + 1.2, 0.12, u, T, 0.5, 0, 0), 56
  end)



  local sitX, sitZ = 36.5, -45
  sh(27, "by seven", "blue", function(t, u, d, T)
    boats(T); sways("Dock", 5, T); clock(7.0); lamp(1, true); lamp(2, t > 0.12); lamp(3, true); do local q = TB.Dock.Pier.PierLamp_3.Glass.PointLight; setp(q, "Brightness", q.Brightness * k01(t, 0.2, 0.62)) end; lamp(4, false)
    local b = seat("Boy", sitX - 0.5, sitZ, 184, QY + 0.95, T, { BF = -10, HU = -4 - 6 * u, HT = -24 + 14 * u, RL = 74 + 18 * sin(T * 5), LL = 74 - 18 * sin(T * 5), RA = { 26, 14 }, LA = { 26, 14 } }); boyFace(b, "worry")
    bk(1, 40.0, sitZ + 1.0, QY + 0.45, 100, { lean = 84, roll = T * 2.2 }); local F = walk("Fisher2", 42.5, -20, 42.8, -14, u, T, QY)
    gulls(T, 30, -22, 15); return C(42.2, -61.5, QY + 3.4, 36.7, -28, QY + 4.4, 0.07, u, T, 0.45, -0.6, 0), 64
  end)
  local function fishers(T, t, down)
    local f1 = { "Fisher1", 84.0, "F1", 0 }; local out = {}
    for i, q in { { "Fisher2", 87.9, "F2" }, { "Fisher1", 84.0, "F1" }, { "Fisher3", 80.1, "F3" } } do
      local rise = (q[3] == "F1" and not down) and k01(t, -0.1, 0.32) * (1 - k01(t, 0.55, 0.82)) or 0; local a = down and 300 or 284; local r = seat(q[1], q[2], 8.4 - 0.8 * rise, a, QY + 2.24 + 0.9 * rise, T, { RL = 90 - 45 * rise, LL = 90 - 45 * rise, BF = -8 - 14 * rise + 2 * sin(T * 3 + i) })
      local e = down and k01(t, 0.18, 0.36) or 0; local w = sin(T * 11 + i * 2)
      pose(r, { HU = down and lerp(4, -12, e) or (q[3] == "F3" and -8 or 8 + 14 * rise), HT = down and lerp(24, 0, e) or (q[3] == "F2" and -26 or 16), RA = { 58 + 16 * w, -12 }, LA = { 58 - 10 * w, -12 } })
      if q[3] == "F2" and not down then local k = k01(t, 0.22, 0.46); solve(r); reach(r, "R", xz(85.1, 8.0, QY + 4.1), k) end
      tface(r, q[3] .. ((down and t > 0.26 or q[3] == "F3" and not down) and "_down" or "_pity")); netlap(q[3], r, T); out[q[3]] = r
    end
    return out
  end
  sh(28, "wouldn't", "blue", function(t, u, d, T)
    boats(T); sways("Dock", 9, T); corner(true); fishers(T, t, false); gulls(T, 92, -14, 14)
    return C(82.4, -5.2, QY + 5.3, 84.1, 8.4, QY + 3.2, 0.13, u, T, 0.45, 0.8, 0), 60
  end)
  sh(29, "look at me", "blue", function(t, u, d, T)
    boats(T); sways("Dock", 9, T); corner(true); fishers(T, t, true)
    local b = idle("Boy", 87.9, 2.4, lerp(136, 220, k01(t, 0.42, 0.75)), QY, T, { HT = lerp(6, 30, k01(t, 0.4, 0.7)), HU = lerp(4, -14, k01(t, 0.4, 0.7)), BT = 5 * sin(T * 4) }); boyFace(b, "worry")
    return C(88.4, -4.0, QY + 5.6, 84.2, 8.4, QY + 3.5, 0.1, u, T), 54
  end)
end

---------------------------------------------------------------- the kitchen and the garden: s30-s36
local KIT = TB.Home
local function lateClock()                                -- the kitchen clock was built at five; this is after seven
  local c = CFn(KIT.Walls.ClockFace.Position + V(-0.17, 0, 0)); setp(KIT.Walls.HandH, "CFrame", c * ANG(rad(215), 0, 0) * CFn(0, 0.2, 0)); setp(KIT.Walls.HandM, "CFrame", c * CFn(-0.02, 0, 0) * ANG(rad(60), 0, 0) * CFn(0, 0.3, 0))
end
local function kitchen(T, door) lateClock(); setp(TB.Home.Sway_TableLamp.Bulb.Lamp, "Color", rgb(255, 194, 120))
  for _, d in TB.Home:GetDescendants() do if d.Name == "Dado" and d:IsA("BasePart") then setp(d, "Color", rgb(70, 92, 74)) elseif d.Name == "Ceiling" and d:IsA("BasePart") then setp(d, "Color", rgb(214, 190, 150)) elseif (d.Name == "InS" or d.Name == "InE" or d.Name == "InW" or door and d.Name == "InN") and d:IsA("BasePart") then setp(d, "Color", rgb(206, 164, 108)) end end   -- dark green lower wall, as in Old Souls' birthday room
  sways("Home", 3.5, T); steam("k", xz(112.4, 249.9, KF + 4.6), T); local D = KIT.BackDoor; local h = D:GetAttribute("Hinge"); if door then movem(D, h * ANG(0, rad(-door), 0)) end end
local function smallLight(id, pos, col, range, B)
  local q = prop("L_" .. id, function() local p = part(nil, V(0.1, 0.1, 0.1), CFn(), col); p.Transparency = 1; p.CastShadow = false; local l = Instance.new("PointLight"); l.Shadows = false; l.Parent = p; return p end)
  q.Position = pos; q.PointLight.Color = col; q.PointLight.Range = range; q.PointLight.Brightness = B
end
local function noCloth() for _, q in SWAY.Home do if q[4] == "Sway_Cloth" then q[1]:PivotTo(CFn(0, -900, 0)) end end end   -- the washing is in: it hung across the window
local function plate(cf) local m = prop("Plate", function() local m = newM(); part(m, V(0.09, 1.25, 1.25), ANG(0, 0, rad(90)), rgb(246, 244, 236), CYL); for i = 0, 2 do part(m, V(0.42, 0.34, 0.42), CFn(0.24 * cos(i * 2.1), 0.16, 0.24 * sin(i * 2.1)), ({ rgb(226, 176, 92), rgb(120, 166, 92), rgb(196, 132, 80) })[i + 1], BALL) end; return m end); m:PivotTo(cf); return m end
do
  local MX, MZ = 113.7, 251.75
  sh(30, "at home", "kitchen", function(t, u, d, T)
    kitchen(T, 140); noCloth(); local m = stand("Mum", 118.7, MZ - 0.35, lerp(268, 420, k01(t, 0.4, 0.95)), KF); clip(m, "breathing_idle", T); pose(m, { BT = 8 * sin(T * 4), HU = -4, HT = 18 * k01(t, 0.35, 0.7) }); mface(m, "happy")
    plate(CFn((carryAt(m, 1.12, lerp(-0.4, 0.3, k01(t, -0.1, 0.4)), 0.6))))
    -- he wheels it up to the door at his side, front wheel over the step
    local z = 265.5 - 2.1 * u; local b = stand("Boy", 117.0, z, 268, GR + 0.35); gait(b, "walk", T, { rate = 1.1 }); wheelBy(b, 1, 117.0, z, GR + 0.35 + 0.3 * k01(t, 0.3, 0.6), 268, "L", 2.1 * u, { steer = 5 * sin(T * 5) }); boyFace(b, "worry")
    return C(118.9, 277.3, KF + 3.6, 117.7, 260.0, KF + 3.8, 0.07, u, T), 74
  end)
  sh(31, "Mum saw the bike", "kitchen", function(t, u, d, T)
    kitchen(T, 96); local tn, stp = k01(t, -0.15, 0.32), k01(t, 0.42, 0.54); local m = stand("Mum", MX - 0.3 + 0.1 * tn, MZ, lerp(330, 412, tn), KF); clip(m, "breathing_idle", T); pose(m, { BF = lerp(-7, 5, stp), HU = 2 - 4 * stp, HT = 14 * stp, BT = 7 * sin(T * 5) * (1 - stp) }); mface(m, t < 0.4 and "happy" or "uneasy")
    solve(m); local c = m.HumanoidRootPart.CFrame; local p = carryAt(m, 1.12, lerp(0.35, 0.15, stp) + 0.05 * sin(T * 24) * stp, 0.42, -0.12); plate(CFn(p) * ANG(0, 0, rad(7 * stp * sin(T * 15))));
    bk(1, 119.2 - 0.5 * u, 257.2 - 0.6 * u, KF, 236, { roll = 1.5 * u + T, steer = 8 })
    return C(120.9, 258.8, KF + 4.0, 114.4, 251.9, KF + 3.2, 0.11, u, T), 58
  end)
  sh(32, "didn't smile", "kitchen", function(t, u, d, T)
    kitchen(T, 96); local m = idle("Mum", MX + 0.5, MZ, 52, KF, T, { HU = lerp(3, -11, k01(t, 0.3, 1.0)), HT = lerp(4, -14, k01(t, 0.45, 1.05)) + 2 * sin(T * 5), BF = -5 * u, BT = 4 * sin(T * 2.6), RA = { 62, -10 }, LA = { 62, -10 } }); mface(m, t < 0.36 and "happy" or t < 0.72 and "uneasy" or "low")
    local h = headP(m); local a = rad(44); return push(h + V(-cos(a) * 5.6, 0.1, sin(a) * 5.6), h + V(0, 0.05, 0), 0.12, u, T, 0.6), 32
  end)
  sh(33, "looked at the shed", "blue", function(t, u, d, T)
    kitchen(T); local m = idle("Mum", 112.55, 256.65, 78, KF, T, { HT = lerp(-62, -34, k01(t, 0.05, 0.5)), HU = 2 - 5 * k01(t, 0.6, 1.0), BT = lerp(-16, 4, k01(t, 0, 0.5)), RA = { 14, 4 }, LA = { 12, 4 } }); mface(m, "low")
    for _, q in SWAY.Home do if q[4] == "Sway_Cloth" then q[1]:PivotTo(CFn(0, -900, 0)) end end   -- the washing is in: it hung in front of the window
    for _, d in TB.Home.Window:GetDescendants() do if d:IsA("BasePart") and d.Position.Y > 21.75 and d.Size.Magnitude < 1.6 then setp(d, "Transparency", 1) end end   -- no herb pots in front of her
    movem(TB.Shed.Door, TB.Shed.Door:GetAttribute("Hinge") * ANG(0, rad(3.5 + 3 * sin(T * 5)), 0)); bk(1, 101.4, 273.6, GR, 110, { lean = -9, roll = T * 1.6, steer = 10 * sin(T * 2) })
    gulls(T, 118, 246, 40); for _, d in TB.Home.Window:GetDescendants() do if d.Name == "Fold" and d.Position.X < 59986 then setp(d, "Transparency", 1) end end
    return C(116.0, 253.25, KF + 5.3, 112.3, 260.2, KF + 4.9, 0.1, u, T, 0.45, 0.2, 0), 60
  end)

  sh(34, "oh not again", "kitchen", function(t, u, d, T)
    kitchen(T, 140); local s = k01(t, -0.2, 0.42); local m = stand("Mum", lerp(113.1, 112.35, k01(t, 0, 0.42)), 253.9, 14 + 3 * sin(T * 2), KF + lerp(0, 0.10, s)); clip(m, "breathing_idle", T); local sh_ = k01(t, 0.8, 1.2)
    pose(m, { RL = 82 * s, LL = 82 * s, DY = 0.24 * s, BF = -2 - 5 * sh_, HU = lerp(4, -16, sh_), HT = 8 * sin(T * 3.5), BT = 5 * sin(T * 3), RA = { 60, 0 }, LA = { 60, 0 } }); local on = t > 0.02 and t < 1.35; mumTalk(m, "sad", T, on)
    local pd = k01(t, 0.4, 0.72); local p = xz(lerp(113.75, 113.65, pd), 253.9, KF + lerp(3.6, 3.0, pd)); plate(CFn(p)); reach(m, "R", p + V(0.3, 0.1, -0.6), 1); reach(m, "L", p + V(0.3, 0.1, 0.6) , 1); steam("p", p, T)
    bk(1, 119.2, 258.0, KF, 250, { roll = T })
    return C(118.6, 258.3, KF + 4.0, 112.9, 253.9, KF + 3.5, 0.16, u, T, 0.45, -0.6, 0.3), 46
  end)
  sh(35, "walked you to school", "kitchen", function(t, u, d, T)
    kitchen(T, 140); steam("k", xz(112.4, 246.5, KF + 4.6), T); local m = seat("Mum", 112.85, 253.9, 14, KF + 2.3, T, { BF = -2, HU = -4 + 4 * sin(T * 6), HT = lerp(-66, -61, k01(t, 0.3, 0.8)), BT = 5 * sin(T * 3), RL = 70, LL = 70, RA = { 16, 0 }, LA = { 16, 0 } }); mface(m, t < 1.35 and talks(T) and "low_talk" or "low")
    local l1, l2 = k01(t, 0.42, 0.62), k01(t, 0.86, 1.05); local b = idle("Boy", 119.2, 257.5, 226, KF, T, { HT = lerp(lerp(0, 34, l1), -6, l2), HU = lerp(lerp(2, -14, l1), 2, l2), BF = -6 * k01(t, 1.1, 1.3), BT = 7 * sin(T * 3), HOP = 0.08 * abs(sin(T * 5)) }); boyFace(b, t > 0.9 and "dread" or "worry")
    local base, st = bk(1, 117.5, 258.2, KF, 226, { roll = T * 0.9, steer = 8 * sin(T * 4), lean = 3 * sin(T * 4) }); hold(b, grip(base, st, -1), nil, 0.6)
    smallLight("Fill35", headP(m) + V(-1.3, 0.5, -2.2), rgb(255, 214, 170), 6, 1.5)
    return C(112.3, 249.7, KF + 5.0, 115.0, 255.0, KF + 3.9, 0.02, u, T, 0.45, 0, 0.1), 80
  end)

  sh(36, "opened the shed door", "blue", function(t, u, d, T)
    kitchen(T); sways("Home", 6, T); local pl = k01(t, 0.82, 1.32); local D = TB.Shed.Door; local h = D:GetAttribute("Hinge"); movem(D, h * ANG(0, rad(46 * pl), 0))
    local br = k01(t, 0.35, 0.75); local b = stand("Boy", lerp(101.3, 101.6, k01(t, -0.2, 0.3)) - 1.7 * pl, 281.6 + 0.9 * pl, 4, GR); clip(b, "breathing_idle", T); pose(b, { BF = lerp(-6, 3, br) + 14 * pl, HU = lerp(-6, 5, br), HT = 6 * sin(T * 3), HOP = 0.12 * br * (1 - pl), LA = { 12, 8 }, BT = -10 * pl }); boyFace(b, t > 0.75 and "dread" or "worry")
    solve(D == nil and b or b); hold(b, (D:GetPivot() * CFn(-0.25, 3.3, 2.75)).Position, nil, 1.6); bk(1, 97.4, 272.4, GR, 110, { lean = -9, roll = T * 1.6 }); gulls(T, 104, 250, 34)
    return C(99.4, 291.6, GR + 3.7, 102.1, 281.6, GR + 3.3, 0.15, u, T), 52
  end)
end

---------------------------------------------------------------- the shed: s37-s59
local SD = TB.Shed
local function bulb(T, amp, on, rows, k)
  local m = SD.Sway_Bulb; movem(m, m:GetAttribute("Hinge") * ANG(rad(amp) * sin(T * 3.4), 0, rad(amp * 0.7) * sin(T * 2.9 + 1)))
  setp(m.BulbGlass, "Color", on and rgb(255, 214, 140) or rgb(40, 38, 40)); setp(m.BulbGlass.Lamp, "Enabled", on); setp(m.BulbGlass.Lamp, "Brightness", 1.35); setp(m.BulbGlass.Lamp, "Color", rgb(255, 196, 124))
  for i = 1, 4 do local l = SD["RowLight_" .. i].Lamp; setp(l, "Enabled", on and rows >= i); setp(l, "Color", rgb(255, 184, 110)); setp(l, "Brightness", (k or 1.0) * (0.6 + 0.12 * sin(T * 3.4 + i))) end
end
local function benchLamp(on) setp(SD.Bench.LampBulb.Lamp, "Enabled", on); setp(SD.Bench.LampBulb, "Color", on and rgb(255, 230, 180) or rgb(60, 56, 50)) end
local INKS
local function noInk() if not INKS then INKS = {}; for _, d in SD.Bikes:GetDescendants() do if d:IsA("SurfaceGui") and d.Parent.Name == "Writing" then INKS[#INKS + 1] = d end end end; for _, g in INKS do setp(g, "Enabled", false) end end
local function shed(T, o) o = o or {}; for _, n in { "InLong", "InE", "InW" } do for _, d in SD.Shell:GetChildren() do if d.Name == n then setp(d, "Color", rgb(140, 104, 70)) end end end; if o.blank then noInk() end; sways("Shed", o.tag or 9, T, 4); bulb(T, o.amp or 9, not o.dark, o.rows or 4, o.k); benchLamp(o.bench or false); if o.door then movem(SD.Door, SD.Door:GetAttribute("Hinge") * ANG(0, rad(o.door), 0)) end end
local WESTW
local function westFlat()                                 -- film flat: the door wall steps out while the lens stands back through it (s38, s58)
  if not WESTW then WESTW = {}; for _, m in SD:GetDescendants() do if m:IsA("BasePart") and (60000 - m.Position.X < 105 or 60000 - m.Position.X < 107.2 and not m:IsDescendantOf(SD.Bikes) and not m:IsDescendantOf(SD.Bench) and not m:IsDescendantOf(SD.Shell)) and not m.Name:find("Floor") and not m.Name:find("Roof") then WESTW[#WESTW + 1] = m end end end
  for _, m in SD.Bench:GetChildren() do if m.Name == "HangFloat" then setp(m, "Transparency", 1) end end
  for _, m in WESTW do setp(m, "Transparency", 1) end
end
local function spin(n, q) local m = SD.Bikes[("Bike_%02d"):format(n)]; local b = m:GetAttribute("Base"); for _, d in m:GetChildren() do if d.Name:find("^wheelF__") then local at, ax = KB:GetAttribute("wheelF_at"), KB:GetAttribute("wheelF_axis").Unit; setp(d, "CFrame", b * CFn(at) * CFrame.fromAxisAngle(ax, q) * CFn(-at) * KB[d.Name].CFrame) end end end
local function sidx(i) return 111.6 + i * 2.05 end        -- x of south-row bike i (0..14)
local function hookOf(n) return SD.Bikes[("Bike_%02d"):format(n)].Sway_Tag end
local function dusk(k) local q = prop("DuskSpot", function() local p = part(nil, V(0.2, 0.2, 0.2), CFn(), rgb(150, 180, 255)); p.Transparency = 1; local s = Instance.new("SpotLight"); s.Color = rgb(150, 182, 255); s.Range = 46; s.Angle = 42; s.Face = Enum.NormalId.Front; s.Shadows = true; s.Parent = p; return p end); q.CFrame = CFrame.lookAt(xz(95.5, 281, SH + 6.5), xz(110, 282.6, SH)); q.SpotLight.Brightness = k end
local function bike41(o) return bk(1, 109.0, 283.0, SH - 0.02, 90, o) end   -- nose out of the row: he can get his hands to it
do
  sh(37, "creak", "sheddark", function(t, u, d, T)
    local op = k01(t, -0.1, 0.62); shed(T, { dark = true, door = 8 + 96 * op, tag = 4 }); dusk(9 * op); local w = k01(t, 0.35, 0.95); local x = lerp(101.0, 105.6, w)
    local b = stand("Boy", x, 281, 0, x > 103.2 and SH or GR + 0.3); gait(b, "walk", T, { k = 0.8, rate = 1 }); pose(b, { RA = { 20 + 120 * k01(t, 0.55, 0.88), -4 }, LA = { 40, 10 }, HU = 4 }); boyFace(b, "worry")
    return C(115.6, 286.4, SH + 3.0, 104.2, 281.2, SH + 3.5, 0.13, u, T), 54
  end)
  sh(38, "red bikes", "shed", function(t, u, d, T)
    local rows = t < 0.03 and 1 or t < 0.26 and 2 or t < 0.5 and 3 or 4; shed(T, { amp = 24 * math.exp(-t * 0.6), rows = rows, tag = 14 }); westFlat()
    setp(SD.Sway_Bulb.Pull, "Transparency", 1); setp(SD.Sway_Bulb.PullKnob, "Transparency", 1); local st = k01(t, 0.35, 0.95); local b = stand("Boy", 113.0 + 2.6 * st, 285.8, 6, SH); if st > 0 and st < 1 then gait(b, "walk", T, { k = 0.7 }) else clip(b, "breathing_idle", T) end; local dn = k01(t, 0.16, 0.42); pose(b, { RA = { lerp(168, 10, dn), 6 }, LA = { 12, 6 }, HU = 10, HT = 30 * sin(t * 4.2) }); boyFace(b, "awe")
    return shotCam(xz(101.6, 287.4, SH + 3.4), xz(98.8, 287.5, SH + 3.4), xz(126, 286.9, SH + 5.0), xz(126, 286.9, SH + 6.4), u, T, 0.6) * ANG(0, 0, rad(1.4 * sin(t * 3))), 68
  end)
  sh(39, "forty of them", "shed", function(t, u, d, T)
    -- along the south row, his hand running over the handlebars
    shed(T, { amp = 16, tag = 12, blank = true }); local x = 124.6 + 4.4 * u; local b = stand("Boy", x, 285.45, 0, SH); gait(b, "walk", T, { rate = 1.2 }); pose(b, { LA = { 24, 6 }, HU = 4 + 16 * k01(t, 0.55, 0.85), HT = 22 * sin(t * 6) }); boyFace(b, "awe")
    local g = (SD.Bikes.Bike_08:GetAttribute("Base") * CFn(GRIP.X, GRIP.Y, GRIP.Z)).Position; hold(b, V(60000 - (x + 0.5), g.Y + 0.1 + 0.1 * abs(sin(T * 9)) - 0.15, g.Z + 0.85), nil, 0.5)
    return shotCam(xz(137.6, 286.7, SH + 3.6), xz(139.4, 286.5, SH + 3.5), xz(125.0, 284.7, SH + 3.4), xz(129.4, 284.7, SH + 3.5), u, T, 0.7), 40
  end)

  sh(40, "all the same", "shed", function(t, u, d, T)
    -- down the line of handlebars: bell after bell after bell, and one hand that flicks the nearest
    shed(T, { amp = 12, tag = 15, blank = true }); local bell = (SD.Bikes.Bike_08:GetAttribute("Base") * CFn(0.36, 3.05, 0.84)).Position
    local b = idle("Boy", 60000 - bell.X + 2.7, 285.2, 200, SH, T, { HU = -6 }); boyFace(b, "worry"); hold(b, bell + V(-0.25, 0.04 + 0.22 * abs(sin(t * 9)), 0.3), nil, 0.9)
    return push(bell + V(0.2, 1.3, 6.6), bell + V(0.1, -0.7, 0), 0.26, u, T, 0.35), 58
  end)

  sh(41, "every one", "shed", function(t, u, d, T)
    shed(T, { amp = 10, tag = 17, blank = true }); local c = k01(t, 0.05, 0.42); local b = stand("Boy", 123.4, 285.3, 200, SH); clip(b, "breathing_idle", T); pose(b, { RL = -64 * c, LL = -64 * c, DY = -0.72 * c, BF = -8 * c, HT = 12 * sin(T * 4), HU = 4 }); boyFace(b, "worry"); hold(b, nil, (SD.Bikes.Bike_06:GetAttribute("Base") * CFn(0, 2.7, 1.0)).Position, 0.6)
    return C(106.8, 285.9, SH + 1.9, 121.5, 284.2, SH + 3.0, 0.1, u, T), 62
  end)

  local function freeTag(b, k, y, T, shake, age, r, dist) solve(b); local c = b.HumanoidRootPart.CFrame; local p = (c * CFn(0, 0, -(dist or 1.2))).Position; local cf = CFn(V(p.X, y, p.Z)) * c.Rotation * ANG(rad(-6 + (r or 0)), rad(shake * sin(T * 31)), rad(shake * sin(T * 27))); tag("big", cf, k, age or 0); reach(b, "R", (cf * CFn(0.36 * k, -0.2 * k, 0.24)).Position, 1); reach(b, "L", (cf * CFn(-0.36 * k, -0.2 * k, 0.24)).Position, 1); return cf end
  sh(42, "had a note", "shed", function(t, u, d, T)
    shed(T, { amp = 10, tag = 12, blank = true }); local b = idle("Boy", 128.2, 285.4, 90, SH, T, { BF = -2, HU = -6, HT = 6 * sin(T * 5) }); boyFace(b, "worry")
    local tr = k01(t, -0.05, 0.5); local cf = freeTag(b, 1.1, SH + 2.4 + 0.12 * tr, T, 2); tag("big", cf * ANG(0, rad(lerp(100, 134, tr)), 0), 1.1, 0)   -- still turning: a few letters show, the words are read in s44
    return C(128.9, 290.4, SH + 3.6, 128.2, 286.4, SH + 3.1, 0.12, u, T, 0.35, -0.4, 0), 36
  end)

  sh(43, "my handwriting", "shed", function(t, u, d, T)
    shed(T, { amp = 13, tag = 20 }); local rn = k01(t, 0.45, 1.3); local x = t < 0.45 and lerp(128.2, 126.6, k01(t, 0, 0.45)) or lerp(126.6, 114.6, clamp((t - 0.45) / 0.85)); local stop = k01(t, 1.2, 1.4)
    local b = stand("Boy", x, 285.05, 184 + 70 * (1 - k01(t, 0.16, 0.5)) - 80 * k01(t, 1.08, 1.4), SH); if t > 0.3 and t < 1.42 then gait(b, "run", T, { rate = 1.8, RA = { 70, 20 }, k = k01(t, 0.3, 0.56) * (1 - k01(t, 1.12, 1.42)) }) else clip(b, "breathing_idle", T); pose(b, { BF = -10, HU = -8 }) end; boyFace(b, t > 1.2 and "alarm" or "worry")
    -- one tag all the way: held in both hands, carried in the right one while he runs, back in both hands when he stops
    local w = clamp(1 - k01(t, 0.32, 0.54) + k01(t, 1.08, 1.34)); b:PivotTo(b:GetPivot() + V(0, 0, -0.5 * (1 - w))); solve(b); local c = b.HumanoidRootPart.CFrame; local hp = (c * CFn(0, 0, -1.2)).Position
    local held = CFn(V(hp.X, SH + 2.8, hp.Z)) * c.Rotation * ANG(rad(-6), rad(5 * sin(T * 13)), rad(5 * sin(T * 11)))
    if w < 1 then local n = clamp(math.floor((x - 0.9 - 111.6) / 2.05 + 0.5), 0, 14); reach(b, "L", hookOf(n + 1):GetPivot().Position + V(0, -0.35, 0.3), 1 - w) end
    reach(b, "R", (held * CFn(0.4, -0.22, 0.24)).Position, w); if w > 0 then reach(b, "L", (held * CFn(-0.4, -0.22, 0.24)).Position, w) end
    tag("big", (CFn(hand(b, "R") + V(0, -0.5, 0)) * c.Rotation * ANG(0, 0, rad(14 * sin(T * 12)))):Lerp(held, w), 1.1, 0)
    for i = 0, 14 do if sidx(i) - 0.8 > x - 0.5 and sidx(i) < 129.5 then local g = hookOf(i + 1); g:PivotTo(g:GetAttribute("Hinge") * ANG(rad(38) * sin(T * 13 + i), T * 9 + i, 0)) end end
    local lx = x - 5.2; return shotCam(xz(122.6, 289.4, SH + 3.5), xz(109.3, 289.0, SH + 3.4), xz(128.0, 285.0, SH + 3.1), xz(114.6, 285.0, SH + 3.1), clamp((t - 0.25) / 1.15), T, 0.9), 60
  end)
  local RX, RZ = 114.6, 285.4                             -- where he stops, reads and goes down
  sh(44, "sank in March", "shed", function(t, u, d, T)
    -- the tall frame stacked: his eyes above, the note below them, nothing in front of the paper; the hands hold its edges from behind
    shed(T, { amp = 9, tag = 9, k = 0.45 }); local b = idle("Boy", RX, RZ, 90, SH, T, { BF = -5, HU = lerp(-17, -4, k01(t, 0.9, 1.15)) + 3 * sin(T * 2), HT = 9 * sin(T * 2.6) }); boyFace(b, t > 1.0 and "alarm" or "worry"); solve(b)
    local c = b.HumanoidRootPart.CFrame; local cf = CFn((c * CFn(0.03, -0.42 + 0.02 * sin(T * 9), -1.5)).Position) * ANG(rad(-6), 0, rad(-3 + 1.5 * sin(T * 7))); local tg = tag("big", cf, 1.85, 0); for _, d in P.Tag_big:GetDescendants() do if d:IsA("BasePart") and d.Name:find("twine") then setp(d, "Transparency", 1) end end
    reach(b, "R", (cf * CFn(-0.42, -0.6, -0.12)).Position, 1); reach(b, "L", (cf * CFn(0.42, -0.6, -0.12)).Position, 1)
    local e = xz(RX, 291.3, SH + 3.5); return push(e, xz(RX, 286.6, SH + 2.8), t < 0.45 and 0 or 0.08 * k01(t, 0.45, 1.48), 1, T, 0.3), 50
  end)


  sh(45, "don't", "shed", function(t, u, d, T)
    shed(T, { amp = 9, tag = 9 }); local b = idle("Boy", RX, RZ, 90, SH, T, { BF = -5, HU = -8 }); boyFace(b, "alarm"); local cf = freeTag(b, 1.15, SH + 2.8, T, 3.2 + 3 * u, 0, nil, 1.12)
    reach(b, "R", (cf * CFn(lerp(0.75, 0.5, k01(t, 0, 0.35)), -0.62, 0.12)).Position, 1)
    local sl = prop("Slit", function() return part(nil, V(0.34, 0.016, 0.01), CFn(), rgb(84, 66, 52)) end); sl.CFrame = cf * CFn(0.1, -0.375, -0.05) * ANG(0, 0, rad(-3))
    smallLight("Fill45", xz(RX, 290.2, SH + 3.4), rgb(255, 214, 170), 9, 0.8)
    return push(xz(RX - 0.2, 289.9, SH + 3.0), (cf * CFn(0, -0.2, 0)).Position, 0.24, u, T, 0.3), 25
  end)

  sh(46, "sell today", "shed", function(t, u, d, T)
    shed(T, { amp = 15, tag = 9 }); local up, bk_ = k01(t, 0.18, 0.38), k01(t, 0.92, 1.12); local b = idle("Boy", RX, RZ, 90 + 4 * sin(T * 3), SH, T, { HU = lerp(-16, 7, up) - 18 * bk_, HT = lerp(0, 16, up) - 14 * bk_, BF = lerp(-7, 5, up), BT = 5 * sin(T * 4) }); boyFace(b, t < 0.24 and "worry" or t < 0.95 and "alarm" or "dread"); freeTag(b, 1.0, SH + 2.65, T, 3)
    local h = xz(RX, RZ, SH + 4.5 * 0.86); local a = rad(76); return push(h + V(-cos(a) * 5.7, 0.0, sin(a) * 5.7), h + V(0, -0.12, 0), 0.12, u, T, 0.6), 33
  end)
  local function sat(T, Pz, a, x, z) local b = seat("Boy", x or RX, z or 284.3, a or 90, SH + 0.5, T, Pz); return b end
  sh(47, "my worst day", "shed", function(t, u, d, T)
    shed(T, { amp = 10, tag = 16 }); local bkk, s = k01(t, -0.1, 0.42), k01(t, 0.42, 1.25); local b = stand("Boy", RX, lerp(285.4, 284.42, bkk), 78, SH); clip(b, "breathing_idle", T); pose(b, { RL = 88 * s, LL = 78 * s, DY = -1.5 * s, BF = lerp(6, 10, bkk) - 6 * s, HU = -12 * s, HT = 14 * sin(T * 3), RA = { lerp(60, 34, s), 10 + 20 * (1 - s) }, LA = { lerp(40, 20, s), 24 } }); boyFace(b, t > 0.75 and "hurt" or "alarm"); tag("sm", CFn(onH(b, "R")) * ANG(rad(60), T, 0), 1, 0)
    spin(1, -T * 5); spin(2, T * 7); spin(3, -T * 4)
    return shotCam(xz(110.4, 291.6, SH + 3.6), xz(111.4, 290.6, SH + 2.5), xz(RX, 284.6, SH + 3.2), xz(RX, 284.6, SH + 1.9), u, T, 0.5), 60
  end)
  sh(48, "about Dad", "shed", function(t, u, d, T)
    -- the whole coat hangs beside and above him, empty sleeves, lit from the front; he looks up at it, then closes his own
    shed(T, { amp = 9, tag = 8 }); spin(2, T * 5); spin(3, -T * 3); local up, pull, dn = k01(t, -0.1, 0.35), k01(t, 0.75, 1.15), k01(t, 1.25, 1.65)
    local b = sat(T, { BF = -6 - 8 * dn, HU = lerp(-10, 24, up) - 40 * dn, HT = lerp(-6, 34, up) * (1 - dn), BT = 5 * sin(T * 3), RA = { lerp(24, 78, pull), lerp(12, -34, pull) }, LA = { lerp(24, 78, pull), lerp(12, -34, pull) } }, 84); boyFace(b, t > 0.55 and "tear" or "hurt")
    -- his coat on a hanger from the roof beam: hook, cord and bar in the picture, folds in the cloth
    local ok = SD.Bench.Sway_Oilskin; movem(ok, CFn(0, -900, 0)); local hc = CFn(xz(112.75, 284.3, SH + 6.3)) * ANG(rad(4 * sin(T * 2.8)), rad(162), rad(5 * sin(T * 2.4)))
    local co = prop("Coat", function() local m = ok:Clone(); m:SetAttribute("O_Piv", nil); m:ScaleTo(0.76); local body; for _, d in m:GetDescendants() do if d:IsA("BasePart") and d.Name ~= "Button" then if d.Name == "Body" then body = d end; d.Color = (d.Name == "Body" or d.Name == "Sleeve" or d.Name == "Shoulders") and rgb(214, 172, 22) or rgb(186, 142, 18) end end
      for _, sd in { -1, 1 } do for i, q in { { 0.62, 1.9, 4 }, { 0.36, 1.3, -5 } } do for _, fz in { -1, 1 } do local w = part(m, V(0.07, q[2], 0.05), body.CFrame * CFn(sd * q[1], -body.Size.Y / 2 + q[2] / 2, fz * body.Size.Z / 2) * ANG(0, 0, rad(sd * q[3])), rgb(176, 134, 18)) end end end; return m end); co:PivotTo(hc)
    local hg = prop("Hanger", function() local m = newM(); part(m, V(1.7, 0.12, 0.12), CFn(0, 0.12, 0), rgb(120, 82, 50)); part(m, V(0.07, 0.5, 0.07), CFn(0, 0.4, 0), rgb(60, 62, 70)); part(m, V(0.05, 9, 0.05), CFn(0, 5.1, 0), rgb(206, 182, 134)); return m end); hg:PivotTo(hc)
    return C(114.0, 293.4, SH + 3.6, 113.75, 284.6, SH + 3.55, 0.17, u, T, 0.45, 0.5, 0), 49
  end)
  sh(49, "and I'd sold it", "shed", function(t, u, d, T)
    shed(T, { amp = 4, tag = 16 }); local b = sat(T, { BF = -10, HU = lerp(-26, 8, k01(t, 0.1, 0.5)), HT = lerp(-10, -56, k01(t, 0.4, 0.88)), RA = { 40, -10 }, LA = { 40, -10 } }, 60, 116.6, 285.6); boyFace(b, "hurt"); for i = 1, 15 do if i % 2 == 0 then spin(i, T * (3 + i % 3)) end end
    return C(142.4, 288.4, SH + 3.0, 120, 286.2, SH + 3.0, 0.27, u, T, 0.45), 54
  end)
  sh(50, "every single", "shed", function(t, u, d, T)
    shed(T, { amp = 9, tag = 12 }); local k = t < 0.27 and 0 or t < 0.54 and 1 or 2; local i = ({ 0, 7, 13 })[k + 1]; local tt = t - k * 0.27; local x = sidx(i); local up = k01(tt, -0.08, 0.14); local age = ({ 0, 0.55, 1 })[k + 1]
    local cf = CFn(xz(x + 0.1 * up, 285.7, SH + 3.2)) * ANG(rad(lerp(16, 4, up)), rad(6 * sin(T * 12)), rad(lerp(24, 0, up))); tag("s" .. k, cf, 1.15, age)
    if k == 2 then local w = prop("Web", function() local m = newM(); for i = 0, 5 do part(m, V(0.012, 0.6, 0.012), ANG(0, 0, rad(i * 18)) * CFn(0, 0.3, 0), rgb(236, 236, 240)) end; for r = 1, 3 do for i = 0, 4 do local a, b = rad(i * 18), rad(i * 18 + 18); local p, q = V(-sin(a), cos(a), 0) * r * 0.17, V(-sin(b), cos(b), 0) * r * 0.17; part(m, V(0.012, (q - p).Magnitude, 0.012), CFrame.lookAt((p + q) / 2, q) * ANG(rad(90), 0, 0), rgb(236, 236, 240)) end end; for _, w_ in m:GetChildren() do w_.Transparency = 0.5 end; return m end); w:PivotTo(cf * CFn(0.3, -0.5, 0.05)) end
    local b = idle("Boy", x + 2.5, 285.1, 200, SH, T, { HU = -6 }); boyFace(b, "hurt"); hold(b, (cf * CFn(-0.55, -0.7, 0.16)).Position, nil, 0.9)
    smallLight("Fill50", xz(x - 0.4, 288.2, SH + 3.6), rgb(255, 214, 170), 5, 0.5)
    return shotCam(xz(x - 0.6, 289.0, SH + 3.4), xz(x - 0.3, 288.5, SH + 3.35), xz(x, 285.7, SH + 3.15), xz(x + 0.1, 285.7, SH + 3.15), tt / 0.27, T, 0.4), 34
  end)

  sh(51, "time", "shed", function(t, u, d, T)
    shed(T, { amp = 16, tag = 9 }); spin(2, T * 6); local s = sin(T * 23) * 1.6; local b = sat(T, { BF = -6 - 4 * u + s * 0.7, HU = lerp(12, 2, k01(t, 0.3, 0.7)) + s, HT = lerp(6, -6, u), HOP = 0.05 * sin(T * 19), RA = { 60, -30 }, LA = { 60, -30 } }, 90); boyFace(b, t < 0.36 and "hurt" or "tear")
    local h = xz(RX, 284.3, SH + 0.5 + 2.5 * 0.86); local a = rad(80); return push(h + V(-cos(a) * 5.7, 0.35, sin(a) * 5.7), h + V(0, 0.0, 0), 0.08, u, T, 0.6), 32
  end)
  -- the hug: he has turned to the door, she comes in from it. x axis, faces past each other's shoulders
  -- side by side offset: each face shows past the other's shoulder (his from behind her, hers from behind him); arms round the sides
  local HX, HZ = 114.4, 286.2
  -- she kneels behind him, both facing the lens: her arms come round both his sides onto his chest, her face above his.
  -- straight arms, no elbows needed, and nothing in front of either face
  local function hug(T, k, hold_)
    local r = sin(T * 3) * 1.5; local bz = 286.6
    local b = seat("Boy", HX, bz, 90, SH + 0.5, T, { BF = 3 * k + 7 * hold_, HU = -9 * k + 15 * hold_, HT = 5 * k + r + 9 * hold_, BT = r })
    local m = seat("Mum", HX, bz - 0.9 - 0.8 * (1 - k), 90, SH + lerp(1.9, 1.42, k), T, { RL = 0, LL = 0, BF = -5 * k, HU = -8 * k, HT = -6 * k, BT = -r * 0.6 }); solve(m); solve(b)
    local bt = b.Torso.CFrame
    reach(m, "R", (bt * CFn(0.45, -0.3, -1.0)).Position, k); reach(m, "L", (bt * CFn(-0.45, -0.3, -1.0)).Position, k); solve(m)
    return b, m
  end
  -- V2: one real lamp that casts shadows, hung low and in the picture; the shadowless row lights and the lens light are off
  local Lg = game:GetService("Lighting")
  local function oneLamp(T, x, z, y, B, amb)
    for i = 1, 4 do setp(SD["RowLight_" .. i].Lamp, "Enabled", false) end
    local m = SD.Sway_Bulb; local h = m:GetAttribute("Hinge"); local d = xz(x, z, y) - xz(110.5, 287.0, SH + 7.65)
    movem(m, (h + d) * ANG(rad(2.5) * sin(T * 3.4), 0, rad(2) * sin(T * 2.9 + 1)))
    local l = m.BulbGlass.Lamp; setp(l, "Brightness", B); setp(l, "Range", 20); setp(l, "Shadows", true); setp(l, "Color", rgb(255, 206, 142)); for _, e in m:GetDescendants() do if e:IsA("BasePart") then setp(e, "CastShadow", false) end end   -- the shade caught its own shadow as black blocks
    Lg.Ambient = rgb(amb[1], amb[2], amb[3]); Lg.OutdoorAmbient = Lg.Ambient; setp(Lg, "EnvironmentDiffuseScale", 0.15); setp(Lg, "EnvironmentSpecularScale", 0.3)
  end
  -- a PointLight: a SpotLight here left a ragged weave along the shadow edge on flat cloth
  local function shadowKey(id, pos, col, range, B) smallLight(id, pos, col, range, B); prop("L_" .. id).PointLight.Shadows = true end
  -- seen from behind: the only side where a straight arm round somebody shows whole. her arm lies across his back, he tips into her
  local function roll(r, deg, y) local pv = r:GetPivot(); local c = CFn(pv.X, y, pv.Z); r:PivotTo(c * ANG(0, 0, rad(deg)) * c:Inverse() * pv); solve(r) end   -- tips a seated body sideways about its hips (+ = towards greater plan x)
  local function backHug(T, k, lean)
    local bx, z = 113.95, 286.2; local mx = bx + 2.2; local r = sin(T * 3)
    local b = seat("Boy", bx, z, 270, SH + 0.45, T, { BT = r, HU = -10 * lean, HT = 0, BF = -4 * lean, RA = { 24, 0 }, LA = { 24, 0 } })
    local m = seat("Mum", mx, z + 0.3, 268 - 16 * k, SH + 0.5, T, { BF = -3, HU = -12 * k, HT = -80 * k, LA = { 24, 0 } })
    solve(b); solve(m); roll(b, 1 + 13.5 * lean, SH + 0.45); roll(m, -5 * k, SH + 0.5); local bt = b.Torso.CFrame
    reach(m, "R", (bt * CFn(0.8, 0.6 + 0.05 * sin(T * 9), 0.8)).Position, k); solve(m); return b, m
  end
  local NEARS = {}
  local function clearNear(x0, x1, z0, z1)                -- film flat: the parked bikes between the lens and the actors step out
    local key = x0 .. "_" .. x1 .. "_" .. z0; local L = NEARS[key]
    if not L then L = {}; NEARS[key] = L; for _, m in SD.Bikes:GetChildren() do if m:IsA("Model") then local q = m:GetBoundingBox().Position; if 60000 - q.X > x0 and 60000 - q.X < x1 and q.Z > z0 and q.Z < (z1 or 1e9) then for _, e in m:GetDescendants() do L[#L + 1] = e end end end end end
    for _, e in L do if e:IsA("BasePart") or e:IsA("Decal") then setp(e, "Transparency", 1) elseif e:IsA("SurfaceGui") then setp(e, "Enabled", false) end; if e:IsA("BasePart") then setp(e, "CastShadow", false) end end
  end
  sh(52, "Mum hugged me", "shed", function(t, u, d, T)
    shed(T, { amp = 4, tag = 12 }); oneLamp(T, 115.6, 283.9, SH + 5.6, 1.9, { 38, 34, 42 }); for _, c in SD.Sway_Bulb:GetChildren() do if c:IsA("BasePart") and c.Name:find("^Pull") then setp(c, "Transparency", 1) end end
    for _, n in { "InLong", "InE", "InW" } do for _, d_ in SD.Shell:GetChildren() do if d_.Name == n then setp(d_, "Color", rgb(96, 68, 50)) end end end
    clearNear(104, 121, 288); for _, d_ in SD.Bikes:GetDescendants() do if d_.Name == "Sway_Tag" then for _, e in d_:GetDescendants() do if e:IsA("BasePart") or e:IsA("Decal") then setp(e, "Transparency", 1) elseif e:IsA("SurfaceGui") then setp(e, "Enabled", false) end end end end; local _, m = backHug(T, k01(t, -0.45, 0.28), k01(t, 0.1, 0.75)); weep(m, T, true, false); setp(SD.Sway_Bulb.BulbGlass.Lamp, "Shadows", false); setp(SD.Sway_Bulb.BulbGlass.Lamp, "Range", 7.5); for _, e in m:GetDescendants() do if e:IsA("BasePart") and e:FindFirstAncestorOfClass("Accessory") then setp(e, "CastShadow", false) end end; shadowKey("Key52", xz(111.4, 292.8, SH + 6.4), rgb(255, 228, 192), 15, 1.6); smallLight("Fill", xz(115.5, 292.0, SH + 2.4), rgb(255, 214, 180), 9, 0.45)
    return C(112.2, 293.7, SH + 3.6, 114.72, 286.2, SH + 2.65, 0.08, u, T, 0.4, 0, 0), 50
  end)

  -- s53, s54: the same hug from his side, where her turned face looks past his hair and his own face is in profile
  local function sideHug(T, lean, bh)
    shed(T, { amp = 4, tag = 9, k = 0.6 }); local b, m = backHug(T, 1, lean); pose(b, { HT = bh }); pose(m, { HT = 2 + 4 * sin(T * 2.2), HU = 2 }); solve(b); solve(m); boyFace(b, "tear"); clearNear(104, 119, 270, 286); return b, m
  end
  sh(53, "never let me", "shed", function(t, u, d, T)
    local b, m = sideHug(T, 0.8, 0); weep(m, T, t < 0.3, t > 0.2)
    local h = headP(m); smallLight("Fill53", h + V(-1.5, 0.2, -2.4), rgb(255, 214, 170), 5, 0.75); return push(h + V(0.9, 0.35, -3.7), h + V(0.15, -0.3, 0), 0.12, u, T, 0.6), 44
  end)

  sh(54, "before", "shed", function(t, u, d, T)
    local b, m = sideHug(T, 0.98 + 0.12 * k01(t, 0.0, 0.45), 4); weep(m, T, true, t < 0.38)
    local h = headP(b); smallLight("Fill54", h + V(1.3, 0.1, -2.6), rgb(255, 214, 170), 5, 0.7); return push(h + V(0.35, 0.55, -3.9), h + V(-0.5, 0.05, 0), 0.12, u, T, 0.45), 60
  end)




  local OUTW
  local function northFlat()                              -- film flat: the wall behind the bench steps out while the lens stands there (s56)
    if not OUTW then OUTW = {}; for _, m in SD.Shell:GetChildren() do if m:IsA("BasePart") and m.Position.Z > 295.2 then OUTW[#OUTW + 1] = m end end; for _, m in SD.Bench:GetChildren() do if m:IsA("BasePart") and (m.Name == "PegBoard" or m.Name:find("^Tool")) then OUTW[#OUTW + 1] = m end end end
    for _, m in OUTW do setp(m, "Transparency", 1) end
  end
  local function writer(T, t, up, sy) local b = seat("Boy", 107.6, 292.55, 90, SH + (sy or 2.34) + 0.3 * (1 - up), T, { RL = 90, LL = 90, BF = -16 * up, HU = -16, HT = 5 * sin(T * 6) }); return b end
  local function pencil(p, a, len)
    local m = prop("Pencil", function() local m = newM(); part(m, V(1, 0.11, 0.11), CFn(), rgb(236, 186, 60), CYL).Name = "B"; part(m, V(0.12, 0.085, 0.085), CFn(), rgb(226, 190, 140), CYL).Name = "W"; part(m, V(0.06, 0.05, 0.05), CFn(), rgb(40, 38, 42), CYL).Name = "N"; return m end)
    local c = CFn(p) * ANG(rad(a), 0, rad(24)); local z = ANG(0, 0, rad(90)); m.B.Size = V(len - 0.18, 0.11, 0.11); m.B.CFrame = c * CFn(0, 0.18 + (len - 0.18) / 2, 0) * z; m.W.CFrame = c * CFn(0, 0.12, 0) * z; m.N.CFrame = c * CFn(0, 0.03, 0) * z
  end
  local BT_ = SH + 3.09
  sh(55, "I wrote note", "shed", function(t, u, d, T)
    northFlat(); shed(T, { amp = 6, tag = 7, k = 0.8, bench = true }); local up = k01(t, -0.35, 0.32); local b = writer(T, t, up); pose(b, { HU = 8 }); boyFace(b, "strain"); local s = k01(t, 0.1, 0.3); local p = xz(107.6, lerp(294.6, 294.2, s), BT_ + 0.04)
    tag("new", CFn(p) * ANG(rad(90), 0, 0), 2, 0, false, 0); reach(b, "L", p + V(0.62, 0.05, -0.3), 1); local pp = p + V(-0.1 + 0.2 * sin(T * 7) * s, 0.02 + 0.5 * (1 - k01(t, 0.18, 0.36)), -0.25); reach(b, "R", pp + V(-0.12, 0.42, -0.14), 1); pencil(pp, -20, 0.9)
    local m = stand("Mum", lerp(107.8, 108.3, u), lerp(286.0, 286.9, u), 95, SH); gait(m, "walk", T, { k = 0.8 }); weep(m, T, false); wheelBy(m, 1, lerp(107.8, 108.3, u), lerp(286.0, 286.9, u), SH, 95, "R", u)
    return C(103.7, 298.3, SH + 4.3, 107.6, 292.5, SH + 3.5, 0.12, u, T, 0.45, 0.3, 0), 60
  end)

  sh(56, "forty-one", "shed", function(t, u, d, T)
    -- straight down on the note, as Old Souls does its magazine cover: the words the right way up, his fist and pencil coming in from the side
    shed(T, { amp = 6, tag = 7, k = 0.6, bench = true }); local b = writer(T, t, 1); boyFace(b, "hurt"); local w = T * 17; local ln = math.floor(clamp(u, 0, 0.99) * 4) + 1; local lf = 1 + k01(u, 0.17, 0.33) + k01(u, 0.42, 0.58) + k01(u, 0.67, 0.83); local p = xz(106.9, 294.35 - 0.2 * (4 - lf), BT_ + 0.04); tag("new", CFn(p) * ANG(0, rad(180), 0) * ANG(rad(-90), 0, 0), 2, 0, false, ln)
    b:PivotTo(b:GetPivot() + V(0.55, 0, -0.35)); pose(b, { BF = 0, BT = 3 * sin(w * 0.5), HU = 0 })
    local pp = p + V(-0.25 + 0.3 * sin(w * 0.5), 0.03 + 0.03 * abs(sin(w)), 0.55 - 0.26 * lf); hold(b, xz(107.5, 293.62, BT_ + 0.5), nil, 1.4); reach(b, "R", pp + V(-0.3, 0.62, -0.32), 1); reach(b, "L", p + V(0.8, 0.05, -0.2), 1); pencil(pp, -28, 1.05)
    return C(107.0, 293.75, BT_ + 3.3, 107.0, 294.17, BT_, 0.1, u, T, 0.35, 0, 0), 48
  end)



  local function bigTag(base, st, sw, T, hold) local g = grip(base, st, 1) + V(0.1, -0.15, 0.14); return CFn(g) * ANG(0, rad(sw * 0.6), rad(sw)) * CFn(0, -1.05, 0) end
  sh(57, "bigger this time", "shed", function(t, u, d, T)
    setp(SD.Sway_Bulb.Pull, "Transparency", 1); setp(SD.Sway_Bulb.PullKnob, "Transparency", 1)   -- the cord hung across his face
    shed(T, { amp = 6, tag = 9, k = 0.85, bench = true }); local base, st = bike41({ steer = 3 * sin(T * 5), lean = 1.5 * sin(T * 5) }); local pull = k01(t, 0.35, 0.65); local go = k01(t, 0.82, 1.0)
    -- the tag hangs in front of the bar on the free side, facing us; he stands behind that grip with both hands on the knot, she has the saddle
    local g1, g2 = grip(base, st, 1), grip(base, st, -1); local g = g1.X > g2.X and g1 or g2; local sw = go > 0 and 20 * sin((t - 0.8) * 9) * math.exp(-(t - 0.8) * 1.5) or 3 * sin(T * 9)
    tag("new", CFn(g + V(0.25, -0.05, 0.42)) * ANG(0, rad(-14), rad(sw)) * CFn(0, -1.0, 0), 2, 0)
    local b = stand("Boy", 60000 - g.X + 0.35, 282.3, 82, SH); clip(b, "breathing_idle", T); pose(b, { BF = -8 + 6 * pull, HU = 2, HT = 6 * sin(T * 4), BT = 5 * sin(T * 5) }); boyFace(b, "hurt"); local q = 0.12 + 0.4 * pull; local dn = 1 - k01(t, 0.86, 1.22); hold(b, g + V(-q, 0.1, 0.1), g + V(q, 0.1, 0.1), 0.6); if dn < 1 then pose(b, { BF = -2, HU = 2, HT = 6 * sin(T * 4), BT = 5 * sin(T * 5), RA = { 8, 4 }, LA = { 8, 4 } }); reach(b, "R", g + V(-q, 0.1, 0.1), dn); reach(b, "L", g + V(q, 0.1, 0.1), dn) end; local tw = prop("Knot", function() return part(nil, V(1, 0.06, 0.06), CFn(), rgb(206, 182, 134)) end); tw.Size = V(2 * q + 0.3, 0.06, 0.06); tw.CFrame = CFn(g + V(0, 0.12, 0.3)); if go >= 1 then tw.CFrame = CFn(0, -900, 0) end
    local m = idle("Mum", 106.1, 281.0, 40, SH, T, { HU = -8, BT = 5 * sin(T * 2.6), LA = { 12, 4 } }); weep(m, T, false); reach(m, "R", (b.Torso.CFrame * CFn(-1.0, 1.0, 0.1)).Position, 1)
    return C(106.0, 290.6, SH + 4.4, 108.7, 283.4, SH + 2.6, 0.1, u, T, 0.45, 0, -0.3), 54
  end)

  sh(58, "so now I've got", "shed", function(t, u, d, T)
    shed(T, { amp = 12, tag = 13, k = 0.95, bench = true }); westFlat(); setp(SD.Sway_Bulb.Pull, "Transparency", 1); setp(SD.Sway_Bulb.PullKnob, "Transparency", 1); local base, st = bike41({ steer = 6 * sin(T * 3) }); tag("new", bigTag(base, st, 16 * sin(T * 6), T), 1.7, 0)
    local b = stand("Boy", lerp(113.6, 114.8, u), 286.6, 0, SH); gait(b, "walk", T, { k = 0.8 }); pose(b, { HT = 26 * sin(t * 5) }); boyFace(b, "numb"); local m = stand("Mum", lerp(112.8, 114.0, u), 288.7, 350, SH); gait(m, "walk", T, { k = 0.8 }); reach(m, "R", headP(b) + V(0.1, -0.7, 0.7), k01(t, -0.1, 0.3))
    return C(98.4, 287.4, SH + 3.2, 126, 286.7, SH + 9.6, 0.06, u, T, 0.5), 70
  end)
  sh(59, "a new worst day", "shed", function(t, u, d, T)
    shed(T, { amp = 9, tag = 9, k = 0.95, bench = true }); bike41({ steer = 3 * sin(T * 3) }); local tn, go = k01(t, 0.4, 0.75), k01(t, 0.95, 1.1); local b = idle("Boy", 111.2, 285.4, 172, SH, T, { BF = -7, HU = -7 + 2 * sin(T * 2.6), HT = 4 * sin(T * 2), BT = 5 * sin(T * 2.4) }); boyFace(b, "tear"); solve(b)
    -- head and eyes on the big tag between his hands; he turns it once and lets it go
    local h = b.HumanoidRootPart.CFrame * CFn(0, -0.75, -1.3); tag("new", h * CFn(0.3 * go, -0.9 * go * go, 0) * ANG(rad(-16 + 9 * go * sin((t - 0.95) * 9)), rad(180 * tn), rad(16 * go * sin((t - 0.95) * 8))), 2, 0)
    reach(b, "R", (h * CFn(0.55, 0.62, 0.3)).Position, 1 - go * 0.5); reach(b, "L", (h * CFn(-0.55, 0.62, 0.3)).Position, 1 - go * 0.5)
    local m = idle("Mum", 114.2, 287.8, 190, SH, T, { HU = -8, HT = 8 * sin(T * 1.8), BT = 6 * sin(T * 2) }); weep(m, T, false)
    smallLight("Fill59", xz(106.4, 288.6, SH + 3.4), rgb(255, 214, 170), 8, 0.75); smallLight("Fill59b", xz(106.4, 283.6, SH + 3.2), rgb(255, 214, 170), 8, 0.6)
    setp(SD.Sway_Bulb.Pull, "Transparency", 1); setp(SD.Sway_Bulb.PullKnob, "Transparency", 1)
    return C(104.6, 286.9, SH + 3.7, 111.0, 285.5, SH + 2.75, 0.15, u, T, 0.45, 0, -0.3), 46
  end)

end

---------------------------------------------------------------- dawn: s60-s63
do
  local function tracks() for i = 1, 6 do for j = 0, 7 do local q = prop("Trk" .. i .. "_" .. j, function() local q = part(nil, V(0.14, 0.04, 2.6), CFn(), rgb(70, 82, 92)); q.Transparency = 0.35; q.CastShadow = false; return q end); local s = function(v) return -10.2 + (5 + i * 1.7) * (1 - (1 - v) ^ 2), 129.1 + (i - 3.5) * 0.25 + (4 + i * 2.6) * v * v end; local x0, z0 = s(j / 8); local x1, z1 = s((j + 1) / 8); local y0, y1 = road(x0, z0), road(x1, z1); local a, b = xz(x0, z0, (x0 < -8 and 12.42 or y0) + 0.05), xz(x1, z1, (x1 < -8 and 12.42 or y1) + 0.05); q.Size = V(0.14, 0.04, (b - a).Magnitude + 0.05); q.CFrame = CFrame.lookAt((a + b) / 2, b) end end end
  sh(60, "Mr. Dunn opens", "dawn", function(t, u, d, T)
    town(T, 6); tracks(); local up = k01(t, 0.05, 0.75); local dn = idle("Dunn", -16.4, 136.6, 0, FL, T, { BF = -10 + 12 * up, HU = 4, BT = 6 * sin(T * 3), RA = { 60, 0 }, LA = { 60, 0 } }); dface(dn)
    local y = FL + lerp(0.6, 1.95, up) - 0.58 * k01(t, 0.72, 0.88); bk("disp", lerp(-13.9, -12.75, up), 135.9, y, 262, { roll = T * 5, steer = -10 + 8 * sin(T * 4), lean = 4 * sin(T * 4) }); local bx = lerp(-13.9, -12.75, up); hold2(dn, xz(bx - 0.25, 135.4, y + 1.9), xz(bx - 0.25, 136.8, y + 1.9), 1.2)
    local hop = k01(t, 0.3, 0.8); gull(1, lerp(-9.6, -5.5, hop), 133.6 - 2 * hop, FL + 4.0 + 5 * hop, 40, T, t < 0.3); gulls(T + 4, 4, 112, 28); if t < 0.3 then gull(1, -9.6, 133.6, FL + 4.0, 0, T, true) end
    walk("StreetBoy", -2, 112, -2.5, 118, u, T, ST)
    return C(3.4, 142.6, ST + 3.8, -10.4, 134.7, ST + 4.0, 0.14, u, T, 0.45, -0.9, 0.4), 58
  end)
  sh(61, "at nine", "dawn", function(t, u, d, T)
    town(T, 6); local D = SHOP.Door; local card = D.Card; local sq = k01(t, 0.18, 0.55); local cc = card.CFrame; setp(card, "CFrame", cc * ANG(0, 0, rad(lerp(-14, 0, sq) + 1.5 * sin(T * 7) * (1 - sq))))
    local dn = idle("Dunn", -13.1, 130.7, 4, FL, T, { HU = -4, HT = 8 * sin(T * 3), BF = -6, BT = 5 * sin(T * 4) }); dface(dn); local p = card.Position; hold2(dn, p + V(0.3, 0.1 - 0.1 * sq, -0.72), p + V(0.3, -0.3 + 0.2 * sq, 0.72), 0.9)
    walk("StreetBoy", -5.2, 124.6, -5.4, 126.2, u, T, ST - 0.2)
    return C(-5.7, 128.2, FL + 5.0, -11.1, 129.15, FL + 4.6, 0.13, u, T, 0.35, 0, -0.3), 40
  end)
  local function dawnLamps() for _, l in SHOP.Life:GetChildren() do if l.Name == "Bulb" then setp(l, "Color", rgb(120, 112, 98)); local q = l:FindFirstChildOfClass("PointLight"); if q then setp(q, "Brightness", 0.15) end end end end
  sh(62, "still room", "shopdawn", function(t, u, d, T)
    dawnLamps(); local tk, tn, pd = k01(t, -0.1, 0.25), k01(t, 0.22, 0.7), k01(t, 0.68, 1.05); local dn = stand("Dunn", lerp(-31.5, -29.4, tn), lerp(132.8, 134.2, tn), lerp(178, 2, tn), FL); gait(dn, "walk", T, { k = 1 - pd, rate = 1.1 }); solve(dn); local c = dn.HumanoidRootPart.CFrame * CFn(0, 0, -1.3)
    local p = TOBYSHELF.Position:Lerp(V(c.X, FL + 3.05, c.Z), k01(t, 0.05, 0.34)):Lerp(JP0.Position, pd); jarAt(CFn(p)); local rv = c.RightVector; hold2(dn, p + rv * 0.5 + V(0, 0.6, 0), p - rv * 0.5 + V(0, 0.6, 0), 1.1); local px = 60000 - dn:GetPivot().Position.X; local cx = math.clamp(px, -31.4, -28.65); if cx ~= px then dn:PivotTo(dn:GetPivot() + V(px - cx, 0, 0)); solve(dn); hold2(dn, p + rv * 0.5 + V(0, 0.6, 0), p - rv * 0.5 + V(0, 0.6, 0), 0) end; dface(dn)
    local g = marble("pulse", p + V(0, 0.6, 0), BLUEM, 0.2); g.PointLight.Range = 6; g.PointLight.Brightness = 1.6
    return C(-15.2, 139.0, FL + 3.8, -30.6, 133.8, FL + 4.6, 0.13, u, T), 72
  end)
  sh(63, "in my jar", "shopdawn", function(t, u, d, T)
    if t >= 0.70 then local q = prop("Black", function() return part(nil, V(4, 4, 4), CFn(), rgb(0, 0, 0), nil, Enum.Material.Neon) end); q.CastShadow = false; local e = xz(-24, 134, 420); q.CFrame = CFn(e + V(0, 0, 4)); return CFrame.lookAt(e, e + V(0, 0, 1)), 30 end
    dawnLamps(); jarAt(JP0 * ANG(0, math.pi, 0)); local D = SHOP.Door; local hg = D:GetAttribute("Hinge"); if not D:GetAttribute("O_Piv") then D.WorldPivot = hg end; local op = k01(t, 0.3, 0.75); movem(D, hg * ANG(0, rad(74 * op), 0))
    local r = max(0, t - 0.36); local B = SHOP.ShopBell; local bc = B:GetPivot(); movem(B, bc * CFn(0, r > 0 and 0.16 * abs(sin(r * 26)) or 0, 0) * ANG(r > 0 and rad(20) * sin(r * 30) or 0, 0, 0))
    local g = marble("pulse", (JP0 * CFn(0, 0.6, 0)).Position, BLUEM, 0.2); g.PointLight.Range = 5; g.PointLight.Brightness = 1.4
    local q = prop("DoorSun", function() local p = part(nil, V(0.2, 0.2, 0.2), CFn(), rgb(255, 240, 214)); p.Transparency = 1; local s = Instance.new("SpotLight"); s.Color = rgb(255, 232, 196); s.Range = 40; s.Angle = 40; s.Face = Enum.NormalId.Front; s.Parent = p; return p end); q.CFrame = CFrame.lookAt(xz(-9.5, 129.1, FL + 6), xz(-27, 134.6 + 5 * (1 - op), FL + 3)); q.SpotLight.Brightness = 7 * op
    return C(-31.2, 135.9, FL + 4.0, -26.4, 134.25, FL + 3.75, 0.12, u, T, 0.3), 40
  end)
end

---------------------------------------------------------------- driver (recorder: count / frame / finish; overlap_check: ACTORS / PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4) + 0) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local CLOTHES
local KEY = 0.8
local FACELIT = { [39] = 1.0, [43] = 0.7, [55] = 1, [40] = 0.6, [2] = 1, [5] = 1, [8] = 0.6, [11] = 0.8, [13] = 0.8, [17] = 0.7, [18] = 0.7, [22] = 0.7, [24] = 0.8, [25] = 0.6, [26] = 0.8, [28] = 0.9, [29] = 0.9, [31] = 0.6, [32] = 0.8, [34] = 0.7, [35] = 0.6, [36] = 0.9, [42] = 0.7, [44] = 0.8, [45] = 0.6, [46] = 0.9, [47] = 0.8, [48] = 1, [50] = 0.6, [51] = 1, [53] = 0.8, [54] = 0.8, [56] = 0.6, [57] = 0.8, [61] = 0.7, [59] = 0.9 }
function M.frame(i)
  if not loaded then P:ClearAllChildren(); P:SetAttribute("MS_V", VER); away(false); M.healed = heal() end
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.prep = solve
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  putBack(); if not CLOTHES then CLOTHES = {}; for _, d in TB.Dunns:GetDescendants() do if d.Name == "Flag" and d:IsA("BasePart") and d.Color.R > 0.7 and d.Color.G < 0.35 then CLOTHES[#CLOTHES + 1] = d end end; for _, d in OFF:GetDescendants() do if d.Name == "Flag" and d:IsA("BasePart") and d.Color.R > 0.7 and d.Color.G < 0.35 then CLOTHES[#CLOTHES + 1] = d end end end
  if i >= math.ceil(CUTS[6] * FPS) then for _, d in CLOTHES do setp(d, "Color", rgb(236, 192, 92)) end end   -- red is only on the bikes (V1's own frames stay as approved)
  for m in HOLD do if m.Parent then if m:IsA("Model") then m:PivotTo(CFn(0, -900, 0)) else m.CFrame = CFn(0, -900, 0) end end end
  local T = i / FPS; local k = shotAt(T); local s = S[k]; local t = T - s.t0
  away(k <= 5); Moods.apply(k <= 5 and "shop" or MOOD[k])
  if not loaded then preFaces(); loaded = true end
  local ff = P:FindFirstChild("FlatFloor"); if ff then ff.Position = V(0, -900, 0) end
  if k > 5 then if BIKE then for _, d in BIKE:GetChildren() do d.CFrame = CFn(0, -900, 0) end end; for _, n in { "Marble", "JarFlash" } do local q = P:FindFirstChild(n); if q then q.Position = V(0, -900, 0) end end; jarAt(JP0) end
  table.clear(used); for _, r in A:GetChildren() do park(r) end
  flat(k == 1 or k == 6)
  if k <= 5 then local dn = A:FindFirstChild("Dunn"); if dn then tex(dn, FACEACC.Pike, FACES.Pike_) end end
  local cf, vf = s.fn(t, t / s.d, s.d, T)
  for r in used do if r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  do -- soft key at 3/4 from above on faces in the near shots: dark hair keeps its strands
    local q = P:FindFirstChild("FaceKey"); if not q then q = mk("FaceKey", 0.1, 16); q.Transparency = 1; q.PointLight.Shadows = false end; q.PointLight.Color = (MOOD[k] == "shed" or MOOD[k] == "kitchen") and Color3.fromRGB(255, 212, 164) or Color3.fromRGB(255, 238, 214)
    q.Position = (cf * CFn(-2.4, 2.6, -0.5)).Position; q.PointLight.Enabled = FACELIT[k] ~= nil; q.PointLight.Brightness = KEY * (FACELIT[k] or 0)
  end
  if (MOOD[k] == "shed" or MOOD[k] == "kitchen") and k ~= 52 and k > 5 then   -- real shadows in the lamp rooms (zaiyh 2026-12-26: "there's no shadows")
    local LG = game:GetService("Lighting"); setp(LG, "EnvironmentDiffuseScale", 0.35); setp(LG, "EnvironmentSpecularScale", 0.4)
    local a = LG.Ambient; LG.Ambient = Color3.new(a.R * 0.62, a.G * 0.6, a.B * 0.66)
    local lampM = MOOD[k] == "shed" and SD.Sway_Bulb or TB.Home.Sway_TableLamp
    for _, d in lampM:GetDescendants() do if d:IsA("BasePart") then setp(d, "CastShadow", false) elseif d:IsA("Light") then setp(d, "Shadows", true); setp(d, "Brightness", d.Brightness * 1.7) end end
    if MOOD[k] == "shed" then for i = 1, 4 do local l = SD["RowLight_" .. i].Lamp; setp(l, "Brightness", l.Brightness * 0.5) end
      for _, d in SD.Shell:GetChildren() do if d:IsA("BasePart") and ({ Ceiling = 1, FloorBoard = 1, InE = 1, InLong = 1, InW = 1, Joint = 1, Tie = 1, Stud = 1, Rail = 1, HangRail = 1 })[d.Name] then setp(d, "CastShadow", false) end end
      if ({ [42] = 1, [44] = 1, [45] = 1, [46] = 1, [48] = 1, [51] = 1, [53] = 1, [54] = 1, [57] = 1, [59] = 1 })[k] then for r in used do for _, d in r:GetChildren() do if d:IsA("BasePart") then setp(d, "CastShadow", false) end end end end
      if k == 49 then for _, d in SD.Shell:GetChildren() do if d.Name == "FloorBoard" then setp(d, "Material", Enum.Material.WoodPlanks); setp(d, "Color", d.Color:Lerp(rgb(40, 22, 12), 0.4)) end end end   -- the gloss of Wood flashed at this low angle
      -- s43, s47: the slab under the boards and his own clothes drew ridged shadow lines; only his legs keep a shadow on the floor
      if k == 43 or k == 47 then setp(SD.Shell.Footing, "CastShadow", false); for r in used do for _, d in r:GetDescendants() do if d:IsA("BasePart") and d.Name ~= "Left Leg" and d.Name ~= "Right Leg" then setp(d, "CastShadow", false) end end end end end
    local q = P.FaceKey; q.PointLight.Shadows = not ({ [34] = 1, [35] = 1, [38] = 1, [39] = 1, [41] = 1, [49] = 1, [58] = 1, [42] = 1, [45] = 1, [46] = 1, [50] = 1, [53] = 1, [54] = 1, [59] = 1 })[k]; q.PointLight.Brightness = q.PointLight.Brightness * 1.35; q.Position = (cf * CFn(-3.0, 3.2, -0.6)).Position
    for r in used do for _, d in r:GetDescendants() do if d:IsA("BasePart") and d:FindFirstAncestorOfClass("Accessory") then setp(d, "CastShadow", false) end end end
  else P.FaceKey.PointLight.Shadows = false end
  cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf * ANG(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16)); M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), k <= 5 and "shop" or MOOD[k])
end
function M.tile(p, fov) cam.CFrame = M.view.cf * ANG(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed; away(false); putBack(); JAR:PivotTo(JP0); flat(false)
  for set, l in SWAY do for _, q in l do q[1]:PivotTo(q[2]) end end; for _, m in TB.Dock:GetChildren() do local h = m:GetAttribute("Home"); if h then m:PivotTo(h) end end
  for _, r in A:GetChildren() do park(r) end; P:ClearAllChildren(); table.clear(HOLD); BIKE = nil
end
return M
