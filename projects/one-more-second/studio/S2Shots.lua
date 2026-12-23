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
---------------------------------------------------------------- Scene 2: the school corridor, shots s4-s11 (projects/one-more-second/shots.md, plan_yes 2026-12-22), 30 fps
-- Video time 3.769-15.57 s (frame 0 here = video frame 113). Cuts = each row's first word in words.json:
-- s4 3.769 "Three", s5 5.42 "in", s6 7.12 "Three", s7 9.36 "The", s8 10.22 "My", s9 11.64 "I", s10 12.61 "The", s11 14.05 "and", s12 15.57.
-- Set-local coordinates (x, z), origin 49000: corridor along Z (-48 south, lost-and-found; +48 north, stairs), lockers on
-- the west wall (-X), windows east (+X), Room 12 door in the west wall at z 32.85-37.15, opening INTO the classroom.
-- NOT approved yet: zaiyh has not seen V1 (v1_yes empty) and none of this is recorded; built ahead as stills only.
local FPS = 30
local CUTS = { 3.769, 5.42, 7.12, 9.36, 10.22, 11.64, 12.61, 14.05, 15.57 }
local T0, END = CUTS[1], CUTS[#CUTS]
local O = V(49000, 0, 0)
local SET = workspace.SetSchoolOMS
local P = workspace:FindFirstChild("ShotProps2") or Instance.new("Folder"); P.Name = "ShotProps2"; P.Parent = workspace
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function W(x, y, z) return O + V(x, y, z) end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}
local function after(f) AFTER[#AFTER + 1] = f end
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end
local function stand(who, x, z, fx, fz, cl, t, opt, key)   -- an actor on the floor at (x, z) facing (fx, fz)
  local r = actor(who, key); put(r, O.X + x, 3, z, O.X + fx, fz, opt); clip(r, cl or "breathing_idle", t or 0); return r
end
local function home(i)   -- a set piece's resting place, taken the first time it is touched
  local c = i:GetAttribute("Home0"); if not c then c = i:IsA("Model") and i:GetPivot() or i.CFrame; i:SetAttribute("Home0", c) end; return c
end
local function move(i, cf) if i:IsA("Model") then i:PivotTo(cf) else i.CFrame = cf end end

---------------------------------------------------------------- props (ShotProps2). Bump S2_V when they change.
local S2_V = 4
local DEV_S = 0.65
local function relStore(model)
  local pv = model:GetPivot()
  for _, c in model:GetChildren() do if c:IsA("Model") then c:SetAttribute("Rel", pv:ToObjectSpace(c:GetPivot())) end end
end
local function ensureProps()
  if P:GetAttribute("S2_V") == S2_V then return end
  P:ClearAllChildren()
  local dev = workspace.OMS_Props.OMS_Button:Clone(); dev.Name = "Device"; dev:ScaleTo(DEV_S); relStore(dev); dev.Parent = P
  local btn = dev:FindFirstChild("button"); local bp = btn and btn:FindFirstChildWhichIsA("BasePart", true)
  local host = Instance.new("Part"); host.Name = "FX"; host.Size = V(0.2, 0.2, 0.2); host.Transparency = 1; host.Anchored = true; host.CanCollide = false; host.CanQuery = false; host.Parent = P
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(235, 242, 255); pl.Brightness = 0; pl.Range = 8; pl.Shadows = false; pl.Parent = host
  -- the press: one frame of white spikes, then a thin pale ring that grows (zaiyh's own press flash, shots.md s9)
  local bb = Instance.new("BillboardGui"); bb.Name = "Ring"; bb.Size = UDim2.fromScale(1, 1); bb.LightInfluence = 0; bb.Brightness = 2; bb.AlwaysOnTop = false; bb.Parent = host
  local f = Instance.new("Frame"); f.Name = "Circle"; f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(0.5, 0.5); f.Size = UDim2.fromScale(0.92, 0.92); f.BackgroundTransparency = 1; f.Parent = bb
  local c = Instance.new("UICorner"); c.CornerRadius = UDim.new(0.5, 0); c.Parent = f
  local st = Instance.new("UIStroke"); st.Name = "Stroke"; st.Color = Color3.fromRGB(236, 244, 255); st.Thickness = 3; st.Parent = f
  local sp = Instance.new("BillboardGui"); sp.Name = "Spikes"; sp.Size = UDim2.fromScale(1.5, 1.5); sp.LightInfluence = 0; sp.Brightness = 3; sp.Parent = host
  local im = Instance.new("ImageLabel"); im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1; im.Image = "rbxasset://textures/particles/sparkles_main.dds"; im.ImageColor3 = Color3.fromRGB(255, 255, 255); im.Parent = sp
  -- loose sheets: the paper girl's eight, and two that Eli's run carries up to Room 12
  for k = 1, 10 do
    local s = Instance.new("Part"); s.Name = "Sheet" .. k; s.Size = V(0.9, 0.03, 1.2); s.Color = ({ Color3.fromRGB(250, 246, 232), Color3.fromRGB(236, 240, 250), Color3.fromRGB(250, 240, 214) })[k % 3 + 1]
    s.Material = Enum.Material.SmoothPlastic; s.Anchored = true; s.CanCollide = false; s.CanQuery = false; s.CastShadow = false; s.Parent = P
  end
  local ball = Instance.new("Part"); ball.Name = "Ball"; ball.Shape = Enum.PartType.Ball; ball.Size = V(1, 1, 1); ball.Color = Color3.fromRGB(226, 110, 50); ball.Material = Enum.Material.SmoothPlastic
  ball.Anchored = true; ball.CanCollide = false; ball.CanQuery = false; ball.Parent = P
  -- a second wall bell by Room 12 (the set's own hangs at z 12, 23 studs from the door: s10 needs "the bell over his head")
  local wb = SET.Dressing.WallBell:Clone(); wb.Name = "Bell2"; wb:PivotTo(wb:GetPivot() + V(0, -0.8, 15.5)); wb.Parent = P
  wb:SetAttribute("Keep", true); wb.Hammer:SetAttribute("Home0", wb.Hammer:GetPivot())
  P:SetAttribute("S2_V", S2_V)
end
-- the device in a fist: its up along the arm's front, its face back toward his eyes; sq = plunger, spin = rings (degrees), flip = turned over
local function devIn(armPart, s, sq, spin, flip, tilt)
  local dev = P.Device; used[dev] = true
  local cf = armPart.CFrame * CFrame.new(0, -0.98 * s, -0.12) * CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, -1), V(0, -1, 0)) * CFrame.new(0, -0.55 * DEV_S, 0)
  if flip and flip ~= 0 then cf = cf * CFrame.new(0, 1.1 * DEV_S, 0) * CFrame.Angles(0, rad(180) * flip, 0) * CFrame.new(0, -1.1 * DEV_S, 0) end
  if tilt and tilt ~= 0 then cf = cf * CFrame.new(0, 1.1 * DEV_S, 0) * CFrame.Angles(rad(tilt), 0, 0) * CFrame.new(0, -1.1 * DEV_S, 0) end
  dev:PivotTo(cf)
  for _, c in dev:GetChildren() do
    local rel = c:GetAttribute("Rel")
    if rel then
      if c.Name == "button" then c:PivotTo(cf * rel * CFrame.new(0, 0, 0.1 * DEV_S * (sq or 0)))
      elseif c.Name:find("ring") then c:PivotTo(cf * rel * CFrame.Angles(0, 0, rad(spin or 0) * (c.Name == "ring2" and -1 or 1)))
      else c:PivotTo(cf * rel) end
    end
  end
  return cf
end
local function devAt(cf)
  local dev = P.Device; used[dev] = true; dev:PivotTo(cf)
  for _, c in dev:GetChildren() do local rel = c:GetAttribute("Rel"); if rel then c:PivotTo(cf * rel) end end
end
-- press light: a = 0..1 pulse strength, ring = 0..1 growth
local function pressFX(pos, a, ring, spikes)
  local h = P.FX; used[h] = true; h.CFrame = CFrame.new(pos)
  h.Pulse.Brightness = 6 * a; h.Pulse.Range = 6 + 8 * a
  h.Ring.Enabled = ring > 0 and ring < 1; h.Ring.Size = UDim2.fromScale(0.6 + 5.4 * ring, 0.6 + 5.4 * ring); h.Ring.Circle.Stroke.Transparency = 0.15 + 0.85 * ring
  h.Spikes.Enabled = spikes == true
end

---------------------------------------------------------------- the corridor's own life (C1 tube, C2 dust, C3 clock; w = the world's clock, which runs BACKWARD in the rewind)
local DUST, TUBES
local function world(w)
  if not DUST then
    DUST, TUBES = {}, {}
    for _, d in SET:GetDescendants() do
      if d.Name == "Mote" and d:GetAttribute("Home") then DUST[#DUST + 1] = d
      elseif d.Name == "TubeLight" and d:GetAttribute("Flicker") then TUBES[#TUBES + 1] = d end
    end
  end
  for i, d in DUST do local h = d:GetAttribute("Home"); d.Position = h + V(math.sin(w * 0.8 + i) * 0.5, math.sin(w * 0.5 + i * 1.7) * 0.4, math.cos(w * 0.6 + i * 2.1) * 0.5) end
  for i, t in TUBES do local on = math.noise(w * 9, i) > -0.25; t.Transparency = on and 0 or 0.5; local s = t:FindFirstChildOfClass("SurfaceLight"); if s then s.Brightness = on and 0.7 or 0.15 end end
  local ck = SET.Dressing.Clock.SecondHand
  ck:PivotTo(home(ck) * CFrame.Angles(-rad(6) * math.floor(w), 0, 0))
end
-- the bell: ringing from wb (seconds since the first strike); in the rewind the hammer lifts OFF the gong
local function bells(wb)
  for _, b in { SET.Dressing.WallBell, P.Bell2 } do
    used[b] = true
    local hm = b.Hammer; local ring = wb > 0 and wb < 3.4
    local a = ring and math.abs(math.sin(wb * math.pi / 0.11)) or 0
    hm:PivotTo(home(hm) * CFrame.Angles(rad(-22) * (1 - a), 0, 0))
  end
end
-- Room 12 door: a = degrees open into the classroom; shake = the slam
local function door(a, shake)
  local d = SET.Room12Door
  d:PivotTo(home(d) * CFrame.Angles(0, -rad(a) + rad(shake or 0), 0))
  return d:GetPivot()
end
local function mopAt(headPos, yaw)   -- the set's mop, its head on the floor at headPos, handle leaning back along -Z turned by yaw
  local mop = SET.Dressing.Mop; local h0 = CFrame.new(W(0.6, 0, 19)); local rel = h0:ToObjectSpace(home(mop))
  mop:PivotTo(CFrame.new(headPos) * CFrame.Angles(0, yaw, 0) * rel)
end
local function harlan(a, T, mode)   -- at the leaf's free edge, right hand out to it; mode "tie" = straightens his tie and turns away
  local h = actor("Harlan"); local k = clamp(a / 80)
  local ar = rad(a); local x, z = -8.3 - math.sin(ar) * 5.0 - 1.9 * (1 - 0.6 * k), 32.85 + math.cos(ar) * 5.0
  local e = home(SET.Room12Door) * CFrame.Angles(0, -rad(a), 0) * CFrame.new(0, 3.9, 3.7)
  local turn = mode == "tie" and ease((T - (CUTS[5] + 1.1)) / 0.3) or 0
  local fx, fz = lerp(e.X - O.X, x - 6, turn), lerp(e.Z, z + 2, turn)
  put(h, O.X + x, 3, z, O.X + fx, fz); clip(h, "breathing_idle", T)
  if turn > 0 then pose(h, { RA = { 62, 34 }, LA = { 58, -34 }, HU = -8 }) else pose(h, { RA = { 74, 6 }, HT = k > 0.2 and 40 or 0, BF = 6 }) end
  return h
end

---------------------------------------------------------------- the crowd on the bell (wb = seconds since the first strike; it also plays backward)
local SHEET0 = {}   -- where each sheet lies once dropped
local GX = -0.4
for k = 1, 8 do SHEET0[k] = V(GX + math.sin(k * 2.4) * 1.5, 0.03, 13.5 + math.cos(k * 1.7) * 1.4 + 1) end
local function sheets(wb)   -- the paper girl's eight sheets: in her arms, flung at wb 0.3, on the floor by 0.9
  for k = 1, 8 do
    local s = P["Sheet" .. k]; used[s] = true
    local u = clamp((wb - 0.3 - k * 0.03) / 0.55); local a = W(GX, 3.1, 13.2); local b = O + SHEET0[k]
    local p = a:Lerp(b, u) + V(0, math.sin(u * math.pi) * (0.9 + k * 0.12), 0)
    s.CFrame = CFrame.new(p) * CFrame.Angles(u * (1 - u) * 4 * math.sin(k), k * 0.8 + u * 3, u * (1 - u) * 4 * math.cos(k * 1.3)) * CFrame.Angles(wb < 0.3 and rad(80) or 0, 0, 0)
  end
end
local function crowd(wb, T, near)
  bells(wb)
  sheets(wb)
  -- the paper girl: walking north with a stack, jumps at the bell, then on her knees scooping
  local g = actor("P4")
  if wb < 0.3 then put(g, O.X + GX, 3, 13.2 - 5 * (0.3 - wb), O.X + GX, 40); gait(g, "walk", wb, { RA = { 70, -20 }, LA = { 70, -20 } })
  else local k = ease((wb - 0.5) / 0.5); put(g, O.X + GX, 3, 13.2, O.X + GX + 0.4, 40); clip(g, "breathing_idle", wb)
    pose(g, { BF = 50 * k, RL = 80 * k, LL = 20 * k, DY = -1.5 * k, RA = { 50 + 30 * math.sin(wb * 7), 10 }, LA = { 40 - 20 * math.sin(wb * 7), 10 }, HU = -10 * k }) end
  -- two kids break into a run for the stairs (11 studs/s): they pass Room 12 at wb 1.7 and 1.95
  for i, who in { "P1", "P3" } do
    local r = actor(who); local x = 5.2; local z0 = ({ 19.4, 16.2 })[i]
    local z = z0 + 11 * math.max(0, wb - 0.26) - 5 * math.max(0, 0.26 - wb)
    if z < 42 then put(r, O.X + x, 3, z, O.X + x, 60); gait(r, wb > 0.26 and "run" or "walk", wb, { ph = i * 0.37 }) end
  end
  -- the janitor: 1.2 s mop swing, lifted clear while Eli passes
  local j = actor("Janitor"); put(j, O.X + 0.6, 3, 21.5, O.X + 0.2, -10); clip(j, "breathing_idle", wb)
  local sw = math.sin(wb * math.pi * 2 / 1.2); local up = ease((wb - 0.3) / 0.25) * (1 - ease((wb - 1.2) / 0.3))
  pose(j, { BF = 14 - 8 * up, BT = 12 * sw, RA = { 50 + 30 * up, 10 }, LA = { 62 + 30 * up, -24 } })
  mopAt(W(0.6 + sw * 1.2, 1.6 * up, 18.4), math.pi)
  return g
end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end

---------------------------------------------------------------- the lost-and-found: Eli at the bin (s4-s6)
local BIN = V(0.6, 0, -43.8)
local EB = V(0.6, 0, -40.9)        -- Eli at the bin's north side, digging south
local EL = V(0.9, 0, -40.4)        -- stepped back with his find, turned to the window light
local LB = SET.LostBin
local function binThings(T)   -- the mitten he throws out (s4 0.35), the phone brick that drops back (s5 0.49)
  local t4, t5 = T - CUTS[1], T - CUTS[2]
  local mit, th = LB.Mitten, LB.MittenThumb; local m0 = home(mit); local off = m0:ToObjectSpace(home(th))
  local u = clamp((t4 - 0.35) / 0.5)
  local a = W(0.5, 3.2, -42.6); local b = W(-1.6, 0.25, -37.4)
  local cf = t4 < 0.35 and m0 or (CFrame.new(a:Lerp(b, u) + V(0, math.sin(u * math.pi) * 2.6, 0)) * CFrame.Angles(u * 7, u * 3, 0.4))
  if t4 >= 0.85 then cf = CFrame.new(b) * CFrame.Angles(0, 0.8, 0) end
  mit.CFrame = cf; th.CFrame = cf * off
  local pb = LB.PhoneBrick; local p0 = home(pb)
  local hang = W(1.0, 3.5, -41.9)
  if t5 < 0 and t4 < 1.0 then pb.CFrame = p0
  elseif t5 < 0.49 then pb.CFrame = CFrame.new(hang) * CFrame.Angles(0.3, 0.5, 0)   -- caught in the cables until the knot lets go
  else local k = clamp((t5 - 0.49) / 0.28); pb.CFrame = CFrame.new(hang:Lerp(p0.Position, k * k)) * (p0 - p0.Position) * CFrame.Angles(k * 2, 0, 0) end
end
local function cablesAt(cf, spread)   -- the tangle: ten cable pieces about a point, pulled out long when spread
  local ct = LB.CableTangle; used[ct] = true
  for i, c in ct:GetChildren() do
    if c:IsA("BasePart") then
      local h0 = c:GetAttribute("Sz0"); if not h0 then h0 = c.Size; c:SetAttribute("Sz0", h0); home(c) end
      c.CFrame = cf * CFrame.new(math.sin(i * 1.7) * 0.25 * (1 - spread), -0.25 - (i % 4) * 0.22 * (1 - spread), math.cos(i * 2.3) * 0.2) * CFrame.Angles(i * 0.4 * (1 - spread), i * 1.1 * (1 - spread), rad(70) * (1 - spread) + i * 0.3 * (1 - spread))
      c.Size = V(h0.X * (1 + 1.4 * spread), h0.Y, h0.Z)
    end
  end
end
local function cablesHome() for _, c in LB.CableTangle:GetChildren() do if c:IsA("BasePart") and c:GetAttribute("Home0") then c.CFrame = c:GetAttribute("Home0"); c.Size = c:GetAttribute("Sz0") end end end

-- passers-by down the corridor behind him (everyone has a job; none idle)
local function passers(T, set)
  local t = T - T0
  if set == 4 then
local j = actor("Janitor"); local z = -40 + 1.6 * t; put(j, O.X + 5.6, 3, z, O.X + 5.6, 40); gait(j, "walk", t, { rate = 0.55, k = 0.7, RA = { 50, 10 }, LA = { 62, -24 } })
    local sw = math.sin(t * math.pi * 2 / 1.2)
    mopAt(W(5.6 + sw * 0.8, 0, z + 2.6), 0)
    local a = stand("P1", 2.1, -37.4 + 5 * t, 2.1, 60, "breathing_idle", 0); gait(a, "walk", t, { rate = 1.0, RA = { 50, -10 } }); pose(a, { HT = -30 }, true)     -- a pair trading cards, walking
    local b = stand("P3", 4.3, -37.8 + 5 * t, 4.3, 60, "breathing_idle", 0); gait(b, "walk", t, { rate = 1.0, ph = 0.4, LA = { 50, -10 } }); pose(b, { HT = 30 }, true)
    local c = stand("Clerk", 0, -51.5, 0, 0, "breathing_idle", t); pose(c, { RA = { 40 + 30 * math.abs(math.sin(t * 5)), 0 } })   -- stamping slips
  end
end

-- s4 "Three weeks earlier, I found a button" WIDE, recipe 1 (fov 40, push 5%): down the corridor to the lost-and-found
shot(1, "s4 the bin", function(t, u, d, T)
  world(T); passers(T, 4); binThings(T); bells(-1); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  local up = ease((t - 0.98) / 0.22)                                   -- 1.12 'found': he comes up
  local haul = math.sin(clamp((t - 0.7) / 0.3) * math.pi)               -- 0.7 hauls on something stuck
  local turn = ease((t - 1.1) / 0.3)
  put(e, O.X + EB.X, 3, EB.Z - 0.25 * haul * 0 + 0.5 * up, O.X + EB.X + 6 * turn, EB.Z - 6 + 5 * turn); clip(e, "breathing_idle", T)
  local dig = math.sin(t * 9)
  pose(e, { BF = lerp(72, 6, up) - 14 * haul, HU = lerp(-20, 12, up), RA = { lerp(30 + 14 * dig, 132, up), 8 }, LA = { lerp(34 - 14 * dig, 18, up), 8 } })
  face(e, "Eli", up > 0.5 and "awe" or "worry")
  after(function()
    if up <= 0 then cablesHome(); devAt(CFrame.new(SET:GetAttribute("DeviceInBin")) * CFrame.Angles(rad(80), 0.4, 0)) return end
    local hand = (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0))
    cablesAt(CFrame.new(hand.Position), 0)
    local sw = math.sin((t - 1.1) * 9) * 0.5 * math.exp(-(t - 1.1) * 2.2)           -- 1.42 'button': it swings out under the cables
    devAt(CFrame.new(hand.Position) * CFrame.Angles(0, rad(-60), sw) * CFrame.new(0, -1.5, 0) * CFrame.Angles(0, rad(40), 0))
    local glint = math.exp(-((t - 1.46) / 0.07) ^ 2)                               -- and flashes in the sun
    pressFX(P.Device:GetPivot().Position, 0.25 * glint, 0, false)
  end)
  local p0 = W(-3.9, 3.6, -26.5); local l0 = W(0.7, 3.9, -42)
  local p1 = p0 + (l0 - p0) * 0.05
  return shotCam(p0, p1, l0, l0, u, T), 40
end)

-- s5 "in the school lost-and-found." FULL, recipe 2 (fov 38, push 12%): from beside the counter, the bin's rim in front
shot(2, "s5 untangles", function(t, u, d, T)
  world(T); binThings(T); bells(-1); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X + EL.X, 3, EL.Z, O.X + 7, -42.6); clip(e, "breathing_idle", T)
  local bite = math.sin(clamp((t - 0.16) / 0.26) * math.pi)            -- 0.26 bites one end free
  local yank = ease((t - 0.42) / 0.1)                                  -- 0.49 the knot lets go
  local palm = ease((t - 0.7) / 0.12)                                  -- 0.8 the device lands in his palm
  local blow = math.sin(clamp((t - 0.95) / 0.3) * math.pi)             -- 1.0 blows the dust off
  local lift = ease((t - 1.28) / 0.36)                                 -- 1.3-1.7 lifts it to the window light
  pose(e, { BF = 8 + 10 * bite + 6 * blow - 6 * lift, HU = -14 * bite - 6 * blow + 10 * lift, HT = -24 * lift,
    RA = { lerp(86, 40, palm) + 20 * yank * (1 - palm), lerp(-12, 26, yank) }, LA = { lerp(80, 70, palm) + 16 * lift, lerp(-10, -30, palm) + 50 * lift } })
  face(e, "Eli", t < 0.5 and "strain" or "awe")
  local g = stand("P6", -3.4, -31 - 4 * t, 0.2, -43, "breathing_idle", 0); gait(g, "walk", t, { RA = { 60, 0 } })                 -- a girl bringing an umbrella to the bin
  local j = stand("Janitor", 5.6, -37.4 + 1.0 * t, 5.6, 40, "breathing_idle", 0); gait(j, "walk", t, { rate = 0.5, k = 0.6, RA = { 50, 10 }, LA = { 62, -24 } }); mopAt(W(5.6, 0, -34.8 + 1.0 * t), 0)
  local c = stand("Clerk", 0.6, -51.3, 0.6, 0, "breathing_idle", t); pose(c, { RA = { 70 * ease((t - 0.9) / 0.4), 20 } })   -- slides the window shut
  after(function()
    local rh = (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)).Position; local lh = (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)).Position
    if palm < 1 then cablesAt(CFrame.lookAt(rh:Lerp(lh, 0.5 * (1 - yank)), lh) * CFrame.Angles(0, rad(90), 0), (1 - yank) * 0.9)
    else local fall = clamp((t - 0.82) / 0.3); cablesAt(CFrame.new(rh + V(0, -3.2 * fall * fall, 0)) , 0) end
    if palm <= 0 then devAt(CFrame.new(rh:Lerp(lh, 0.5) + V(0, -0.9, 0)) * CFrame.Angles(0, 0.6, 0.3))
    else local cf = devIn(e["Left Arm"], s, 0, 0, 0) end
  end)
  local aim = W(EL.X, 3.5, EL.Z)
  local p0 = W(4.3, 4.9, -46.1); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim + V(0, 0.3, 0), u, T), 38
end)

-- s6 "Three metal rings around it. No label." INSERT, HOLD, recipe 5 (fov 36, push 9%): the device between us and his face
shot(3, "s6 the rings", function(t, u, d, T)
  world(T); binThings(T); bells(-1); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X + EL.X, 3, EL.Z, O.X + 4.6, -33); clip(e, "breathing_idle", T)
  local flick = ease((t - 0.4) / 0.08)                                  -- 0.44 'rings': he flicks one
  local roll = ease((t - 0.44) / 0.86)                                  -- 0.74-1.3 a full turn, the sun runs round the metal
  local flip = ease((t - 1.5) / 0.14)                                   -- 1.53 'No': flips it with a snap
  local eyes = clamp((t - 1.9) / 0.34)                                  -- 1.9-2.24 eyes come up over it, left, right
  pose(e, { BF = 4, HU = -8 + 14 * ease(eyes * 3), HT = 22 * math.sin(eyes * math.pi * 2) * ease(eyes * 3),
    LA = { 84, -24 }, RA = { lerp(30, 84, flick) - 30 * ease((t - 0.6) / 0.3) + 30 * math.sin(clamp((t - 1.46) / 0.2) * math.pi), lerp(10, -18, flick) } })
  face(e, "Eli", "grin")
  -- behind him: the umbrella girl leans into the bin, a boy bounces a ball along the counter (C8), the clerk stamps
  local g = stand("P6", -2.9, -42.4, 0.2, -44, "breathing_idle", t); pose(g, { BF = 30, RA = { 60, 0 }, HU = -10 })
  local b = stand("P8", -4.2, -45.3, -4.2, -60, "breathing_idle", t); pose(b, { RA = { 46 + 16 * math.sin(t * math.pi / 0.21), 20 }, HU = -10 })
  local ball = P.Ball; used[ball] = true; ball.CFrame = CFrame.new(W(-5.9, 0.5 + 2.4 * math.abs(math.sin(t * math.pi / 0.42)), -45.6))
  local c = stand("Clerk", 0.6, -51.3, 0.6, 0, "breathing_idle", t); pose(c, { RA = { 40 + 30 * math.abs(math.sin(t * 5)), 0 } })
  after(function() devIn(e["Left Arm"], s, 0, 360 * roll, 1 - flip) end)
  local head = W(EL.X, 0, EL.Z) + V(0, 4.3 * s + 0.2, 0)
  local dir = (V(4.6, 0, -33) - V(EL.X, 0, EL.Z)).Unit; local right = V(-dir.Z, 0, dir.X)
  local aim = head + V(0, -0.9, 0) + dir * 0.9
  local p0 = aim + (dir * math.cos(rad(15)) + right * math.sin(rad(15))) * 8.6 + V(0, -0.1, 0)
  local p1 = p0 + (aim - p0) * 0.16
  return shotCam(p0, p1, aim, aim + V(0, 0.25, 0), u, T, 0.6), 36
end)

---------------------------------------------------------------- the bell and the door (s7-s11)
local function eliRun(wb) return V(-3.6, 0, 11.5 + 11 * math.max(0, wb - 0.2) + 4 * math.min(wb, 0.2)) end

-- s7 "The bell rang." WIDE, recipe 1 (fov 40, push 5%): low by the lockers looking south, the bell in the near top corner
shot(4, "s7 the bell", function(t, u, d, T)
  world(T); cablesHome(); crowd(t - 0.1, T); door(80); harlan(80, T)
  local e = actor("Eli"); local p = eliRun(t)
  put(e, O.X + p.X, 3, p.Z, O.X + p.X - 0.4, 60); gait(e, "run", t, { ph = 0.1, lean = 4 }); face(e, "Eli", "strain")
  -- two sheets lift in his wake and ride up the corridor
  for k = 9, 10 do local s = P["Sheet" .. k]; used[s] = true; local q = clamp((t - 0.3) / 0.56)
    s.CFrame = CFrame.new(W(-2.2 - (k - 9) * 1.4, 0.03 + math.sin(q * math.pi) * 1.4, 15 + q * 5)) * CFrame.Angles(q * 3, k + q * 2, q * 2) end
  local p0 = W(-5.9, 4.6, 37.6); local l0 = W(-4.9, 6.6, 12); local l1 = W(-4.7, 6.0, 12)
  local p1 = p0 + (l1 - p0) * 0.05
  return shotCam(p0, p1, l0, l1, u, T), 40
end)

-- s8 "My teacher shut the door." FULL, recipe 2 (fov 38, push 12%): from the corridor, 35 degrees off Mr. Harlan's front
shot(5, "s8 the door", function(t, u, d, T)
  world(T); cablesHome(); crowd(0.86 + t, T)
  local sweep = ease((t - 0.39) / 0.42)                                 -- 0.39 'shut': 80 degrees in 0.4 s
  local slam = t >= 0.81 and math.sin((t - 0.81) * 60) * 1.6 * math.exp(-(t - 0.81) * 9) or 0
  local a = 80 * (1 - sweep); door(a, slam); harlan(a, T, t > 1.05 and "tie" or nil)
  local e = actor("Eli"); local s = e:GetScale()
  local k = clamp(t / 0.87); local kk = 1 - (1 - k) ^ 2                 -- running in from the south, skidding the last half stud
  local x, z = lerp(-4.6, -6.35, ease(k)), lerp(27.4, 35.3, kk)
  local f = ease((t - 0.3) / 0.45)                                      -- turns from the corridor to the door
  put(e, O.X + x, 3, z, O.X + x - 8 * f - 0.3, z + 8 * (1 - f)); gait(e, "run", t, { ph = 0.1, k = 1 - ease((t - 0.62) / 0.24), armK = 0.45 })   -- arms kept in: a full swing crossed the lens
  local slap = ease((t - 0.8) / 0.07)
  if t > 0.5 then pose(e, { RA = { lerp(40, 96, ease((t - 0.5) / 0.25)), 2 }, LA = { lerp(-20, 92, slap), 4 } }, true) end; face(e, "Eli", t > 0.6 and "alarm" or "strain")
  local aim = W(-8.0, 4.0, 35.0)
  local p0 = W(2.4, 4.3, 27.2); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim, u, T), 38
end)

local TILT9 = workspace:GetAttribute("S2Tilt") or 42
-- s9 "I pressed the button." INSERT, recipe 5 (fov 36, push 9%): 25 degrees off his front, the wired glass behind him
shot(6, "s9 first press", function(t, u, d, T)
  world(T); cablesHome(); crowd(2.28 + t, T); door(0)
  local h = stand("Harlan", -13.5 - 2.2 * t, 37.5 + 1.5 * t, -26, 46, "breathing_idle", 0); gait(h, "walk", t, { rate = 0.7, RA = { 50 * ease((t - 0.5) / 0.3), 0 } })     -- back to the board, picks up his chalk
  local b = stand("P9", -9.7, 34.3, 2, 34.6, "breathing_idle", t); pose(b, { RA = { 150, 40 }, LA = { 150, 40 }, HT = 14 * math.sin(t * 9), BF = 8 })   -- a boy pulls a face at him through the glass
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 6.2, 3, 35.2, O.X + 4, 36.2); clip(e, "breathing_idle", T)
  local go = ease((t - 0.10) / 0.17)                                    -- 0.10 'pressed': the hand goes, 0.27 contact
  local sq = ease((t - 0.25) / 0.04)
  local flinch = ease((t - 0.42) / 0.2)                                -- 0.45 'button': lit from below, he flinches back
  pose(e, { BF = 6 - 14 * flinch, HU = -16 + 22 * flinch, LA = { 66, -14 }, RA = { lerp(134, 84, go) + 30 * flinch, lerp(30, -58, go) + 40 * flinch } })
  face(e, "Eli", t >= 0.3 and "alarm" or "worry")
  after(function()
    local cf = devIn(e["Left Arm"], s, sq, 120 * ease((t - 0.3) / 0.12), 0, TILT9)
    local a = 0.26 * ease((t - 0.24) / 0.22) * math.exp(-math.max(0, t - 0.4) * 4.5) * clamp((0.8 - t) / 0.1)   -- eased in: a one-frame jump of the light popped (89)
    pressFX((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, a, clamp((t - 0.3) / 0.5), t >= 0.265 and t < 0.3)
  end)
  local chest = W(-6.2, 3.5, 35.2); local dir = V(10.5, 0, 1).Unit; local right = V(-dir.Z, 0, dir.X)
  local aim = chest + dir * 0.9 + V(0, 0.2, 0) - right * 0.5
  local p0 = aim + (dir * math.cos(rad(25)) + right * math.sin(rad(25))) * 7.4 + V(0, 1.7, 0)
  local p1 = p0 + (aim - p0) * 0.09
  return shotCam(p0, p1, aim, aim + V(0, 0.25, 0), u, T, 0.3), 36
end)

-- s10 "The bell rang backward," FULL, recipe 2 (fov 38, PULL 8%): low from the north, the bell over his head. The world
-- runs backward (3.2 s of it in 1.44); Eli alone moves forward, turning on the spot
shot(7, "s10 backward", function(t, u, d, T)
  local wb = lerp(3.25, 0.12, clamp((t - 0.09) / (d - 0.09)))           -- 0.0 one still beat, then everything unwinds
  world(T0 + 5.6 + wb); cablesHome(); crowd(wb, T); door(0)
  local e = actor("Eli"); local s = e:GetScale()
  local spin = ease((t - 0.55) / 0.5)                                   -- 0.69 'backward': he spins to follow a kid
  local duck = math.sin(clamp((t - 1.0) / 0.4) * math.pi)               -- 1.0-1.44 ducks the sheet
  local ang = rad(lerp(20, -150, spin))
  put(e, O.X - 4.6, 3, 35.0, O.X - 4.6 + math.cos(ang) * 6, 35.0 + math.sin(ang) * 6); clip(e, "breathing_idle", T)
  pose(e, { BF = 4 + 30 * duck, DY = -0.5 * duck, HU = 8 - 16 * duck, HT = lerp(-40, 30, ease((t - 0.3) / 0.4)) * (1 - spin), LA = { 70, -10 }, RA = { 20 + 50 * duck, 20 } })
  face(e, "Eli", "alarm")
  after(function() devIn(e["Left Arm"], s, 0, 120, 0) end)
  -- the two sheets by the door lift off the floor and fly back down the corridor; one passes the lens and his head
  for k = 9, 10 do local sh = P["Sheet" .. k]; used[sh] = true; local q = clamp((t - 0.39 - (k - 9) * 0.5) / 0.6)
    local a, b = (k == 9) and W(-3.2, 0.03, 33) or W(-3.6, 3.0, 45.2), (k == 9) and W(-2.2, 2.2, 22) or W(-4.9, 4.4, 30)
    sh.CFrame = CFrame.new(a:Lerp(b, q) + V(0, math.sin(q * math.pi) * (k == 9 and 1.6 or 0.6), 0)) * CFrame.Angles(q * 4, k + q * 3, q * 2.5) end
  local aim = W(-4.9, 4.9, 35)
  local p0 = W(-3.3, 1.7, 44.0); local p1 = p0 + (p0 - aim).Unit * 0.75
  return shotCam(p0, p1, aim, aim + V(-0.2, 0.2, 0), u, T), 38
end)

-- s11 "and the door opened again." FULL, recipe 7 (travel): from inside the class. The door sweeps back open with
-- Mr. Harlan's hand on it, time catches, he pushes it shut again and Eli is already under his arm
shot(8, "s11 inside", function(t, u, d, T)
  world(T); cablesHome(); bells(-1)
  local open = ease((t - 0.48) / 0.46) * (1 - ease((t - 1.2) / 0.3))    -- 0.6 'opened' ... 0.95 'again' time catches ... shut by 1.46
  local latch = t > 0.35 and t < 0.5 and 2 or 0
  local a = 80 * open; door(a, latch * math.sin(t * 80)); local h = harlan(a, T)
  local e = actor("Eli"); local s = e:GetScale()
  local thru = ease((t - 0.84) / 0.66)                                  -- 1.0-1.3 drops his shoulder and slips under the arm
  local upk = ease((t - 1.2) / 0.32)                                     -- 1.3-1.52 stands up inside, grinning
  local x = lerp(-6.35, -15.8, thru); local z = lerp(35.3, 39.8, thru ^ 1.5)
  put(e, O.X + x, 3, z, O.X + x - 8, z + 3.2 * thru * thru + 6 * upk); local low = math.sin(clamp((t - 0.84) / 0.68) * math.pi)
  local arms = lerp(92, 14, ease((t - 0.5) / 0.3))
  if thru > 0.02 and thru < 0.98 then gait(e, "jog", t, { k = math.min(1, low * 2.2), lean = 14 * low })
  else clip(e, "breathing_idle", T); pose(e, { RA = { arms, 2 }, LA = { arms, 4 }, HU = 30 * upk, HT = -20 * upk }) end   -- face up to the lens for the grin
  face(e, "Eli", upk > 0.3 and "grin" or (t < 0.5 and "alarm" or "strain"))
  after(function() if t > 0.5 then devIn(e["Left Arm"], s, 0, 120, 0) end end)
  -- the class: Owen and four pupils at their desks; one un-points, one un-sits
  local function seat(who, n, tt) local p = SET:GetAttribute(n); local r = actor(who); sit(r, p.X, p.Y, p.Z, p.X, p.Z + 60, tt); return r end
  local o = seat("Owen", "Seat3_2", T); local q = seat("P10", "Seat1_4", T + 1); pose(q, { RA = { 90 * (1 - ease((t - 0.3) / 0.4)), -50 }, HT = -60 })
  seat("P6", "Seat2_4", T + 2); seat("P7", "Seat2_3", T + 3); seat("P8", "Seat1_3", T + 0.5)
  local aim0, aim1 = W(-8.9, 4.2, 35.3), W(-12.0, 4.0, 36.6)
  local p0 = W(-21.6, 5.9, 46.9); local p1 = p0 + V(0.7, 0, -0.8)
  return shotCam(p0, p1, aim0, aim1, u, T), 38
end)

---------------------------------------------------------------- driver (same contract as V1Shots: count, frame, tile, finish, cuts)
local M = {}
function M.count() return math.floor((END - T0) * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor((s.t0 - T0) * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  for _, p in P:GetChildren() do if not p:GetAttribute("Keep") then park(p) end end
  local mop = SET.Dressing.Mop; move(mop, home(mop))
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("corridor")
  if not loaded then
    preFaces(); loaded = true
  end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  P.FX.Pulse.Brightness = 0; P.FX.Ring.Enabled = false; P.FX.Spikes.Enabled = false
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=corridor", i, s.name:match("^%S+"))
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
