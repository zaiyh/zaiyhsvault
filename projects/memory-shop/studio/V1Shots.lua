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
