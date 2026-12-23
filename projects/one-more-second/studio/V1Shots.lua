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
---------------------------------------------------------------- V1: shots s1-s3 (projects/one-more-second/shots.md, plan_yes 2026-12-22), 30 fps
-- Cuts = each row's first word in words.json: s1 0 ("My"), s2 1.95 ("I"), s3 2.90 ("to"), end 3.77 ("Three" = s4).
-- The street, dusk. Marks (set attributes): Mia stops at (-6, 4) in the lane; the car comes down the lane z = 4 from -X
-- (FRAME RIGHT in every shot: every lens looks toward -X/+Z from the +X or road side); Eli comes off the pavement on the
-- line EliPavement -> EliGrab. Time is stretched from s2 on ("I had one second"): the car creeps, Eli hangs in his leap.
local FPS = 30
local CUTS = { 0, 1.95, 2.90, 3.77 }
local END = CUTS[#CUTS]
local O = V(48000, 0, 0)
local SET = workspace.SetMapleRow
local ROAD = 0.36
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}   -- run after the rigs are solved: held props go on the solved hands
local function after(f) AFTER[#AFTER + 1] = f end

-- faces: a missing key puts the drawn face back
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end   -- R6Actions channels: RA/LA = { up, out }, BF, BT, HU, HT, HOP

---------------------------------------------------------------- shot props (ShotProps: the lens may touch them). Bump OMS_V when they change.
local OMS_V = 13
local BAG_S, DEV_S = 0.7, 0.65   -- the kit's bag and device are built big for their close-ups; scaled to the kids here
local function relStore(model)   -- each moving part's pivot in the prop's own frame, taken once at rest
  local pv = model:GetPivot()
  for _, c in model:GetChildren() do if c:IsA("Model") then c:SetAttribute("Rel", pv:ToObjectSpace(c:GetPivot())) end end
end
local function ensureProps()
  if P:GetAttribute("OMS_V") == OMS_V then return end
  for _, n in { "Car", "Device", "Bag", "Ball", "Flash" } do local x = P:FindFirstChild(n); if x then x:Destroy() end end
  local car = workspace.OMS_Props.OMS_Car:Clone(); car.Name = "Car"; relStore(car)
  local pv = car:GetPivot()
  local lamps = Instance.new("Model"); lamps.Name = "Lamps"
  for _, sx in { -2.66, 2.66 } do
    local l = Instance.new("Part"); l.Name = "Lamp"; l.Shape = Enum.PartType.Cylinder; l.Size = V(0.12, 0.62, 0.62); l.Material = Enum.Material.Neon
    l.Color = Color3.fromRGB(255, 246, 220); l.Anchored = true; l.CanCollide = false; l.CanQuery = false; l.CastShadow = false
    l.CFrame = pv * CFrame.new(sx, 2.06, -7.56) * CFrame.Angles(0, rad(90), 0); l.Parent = lamps
    local e = Instance.new("Part"); e.Name = "Emit"; e.Size = V(0.2, 0.2, 0.2); e.Transparency = 1; e.Anchored = true; e.CanCollide = false; e.CanQuery = false
    e.CFrame = pv * CFrame.new(sx, 2.06, -7.8); e.Parent = lamps
    local bb = Instance.new("BillboardGui"); bb.Name = "Glow"; bb.Size = UDim2.fromScale(2.4, 2.4); bb.LightInfluence = 0; bb.Brightness = 1.6; bb.Parent = e
    for k = 0, 47 do   -- 48 thin discs, 3.5% each: at 16 layers (6% steps) the graded picture showed rings
      local f = Instance.new("Frame"); f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(0.5, 0.5); f.Size = UDim2.fromScale(1 - k * 0.02, 1 - k * 0.02)
      f.BackgroundColor3 = Color3.fromRGB(255, 244, 214); f.BackgroundTransparency = 0.974; f.BorderSizePixel = 0; f.Parent = bb
      local c = Instance.new("UICorner"); c.CornerRadius = UDim.new(0.5, 0); c.Parent = f
    end
    local core = Instance.new("ImageLabel"); core.AnchorPoint = Vector2.new(0.5, 0.5); core.Position = UDim2.fromScale(0.5, 0.5); core.Size = UDim2.fromScale(1, 1)
    core.BackgroundTransparency = 1; core.Image = "rbxasset://textures/particles/sparkles_main.dds"; core.ImageColor3 = Color3.fromRGB(255, 250, 235); core.ImageTransparency = 0.1; core.Parent = bb
    local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Front; s.Angle = 42; s.Range = 60; s.Brightness = 7; s.Color = Color3.fromRGB(255, 240, 206); s.Shadows = true; s.Parent = e
    local g = Instance.new("PointLight"); g.Range = 9; g.Brightness = 1.2; g.Color = Color3.fromRGB(255, 240, 206); g.Shadows = false; g.Parent = e
  end
  lamps.Parent = car; lamps:SetAttribute("Rel", CFrame.identity); lamps.WorldPivot = pv
  car.Parent = P
  local dev = workspace.OMS_Props.OMS_Button:Clone(); dev.Name = "Device"; dev:ScaleTo(DEV_S); relStore(dev); dev.Parent = P
  local bag = SS.OMS_Kit.MiaBag:Clone(); bag.Name = "Bag"; bag:ScaleTo(BAG_S); bag.Parent = P
  local ball = SS.OMS_Kit.Ball:Clone(); ball.Name = "Ball"; ball.Parent = P
  for _, m in { car, dev, bag, ball } do for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end end
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(235, 242, 255); pl.Brightness = 0; pl.Range = 6; pl.Shadows = false
  pl.Parent = dev:FindFirstChild("button"):FindFirstChildWhichIsA("BasePart", true)
  P:SetAttribute("OMS_V", OMS_V)
end

---------------------------------------------------------------- the living street: loose leaves, moths, candles (pure functions of T)
local LEAVES, MOTHS, CANDLES
local function world(T)
  if not LEAVES then
    LEAVES, MOTHS, CANDLES = {}, {}, {}
    for _, d in SET:GetDescendants() do
      if d.Name == "FallLeaf" then if not d:GetAttribute("Home") then d:SetAttribute("Home", d.Position) end; LEAVES[#LEAVES + 1] = d
      elseif d.Name == "Moth" then if not d:GetAttribute("Home") then d:SetAttribute("Home", d.Position) end; MOTHS[#MOTHS + 1] = d
      elseif d.Name == "Candle" and d:IsA("PointLight") then if not d:GetAttribute("B0") then d:SetAttribute("B0", d.Brightness) end; CANDLES[#CANDLES + 1] = d end
    end
  end
  for i, d in LEAVES do
    local ph = (i * 0.618) % 1; local tt = (T + ph * 5) % 5
    d.CFrame = CFrame.new(d:GetAttribute("Home") + V(1.7 * tt, -0.55 * tt + 0.25 * math.sin(tt * 4 + i), 0.5 * math.sin(tt * 2.3 + i))) * CFrame.Angles(tt * 3 + i, tt * 2.2, i)
  end
  for i, d in MOTHS do
    local a = T * (2.2 + (i % 3) * 0.5) + i
    d.CFrame = CFrame.new(d:GetAttribute("Home") + V(0.9 * math.cos(a), 0.35 * math.sin(a * 1.7), 0.9 * math.sin(a))) * CFrame.Angles(0, -a, 0)
  end
  for i, c in CANDLES do c.Brightness = c:GetAttribute("B0") * (0.82 + 0.18 * math.noise(T * 6, i * 3.1)) end
end

---------------------------------------------------------------- the car: nose x along the lane (z = 4), driver, lamps, wheels
local T_BRAKE = 0.9
local LANE = 3.2
local eliAt, s2car
-- the car's nose (x) and lane (z). s2 and s3 are the stretched second seen from new angles: the car is placed for each
-- lens (s2: 2.5 studs nearer the kerb so the near lamp sits behind his shoulder; s3: just behind the lens)
local function noseX(T)
  if T < T_BRAKE then return -51.4 + 31 * T, LANE end                                         -- still far up the road
  if T < CUTS[2] then local k = (T - T_BRAKE) / (CUTS[2] - T_BRAKE); return -23.5 + 16.3 * (1 - (1 - k) ^ 2), LANE end   -- tyres locked: 31 studs/s to a stop 1.2 studs short of her; the nose is in frame on 'car' (1.45 s)
  if T < CUTS[3] then return s2car(T) end
  return -14.3 + 0.5 * (T - CUTS[3]) / (END - CUTS[3]), LANE
end
local function car(T)
  local c = P.Car; used[c] = true
  local nx, lz = noseX(T); local brake = clamp((T - T_BRAKE) / 0.12)
  local dive = rad(2.8) * brake
  local cf = CFrame.lookAt(O + V(nx - 7.82, ROAD, lz), O + V(nx + 10, ROAD, lz)) * CFrame.new(0, 0, 4.35) * CFrame.Angles(-dive, 0, 0) * CFrame.new(0, 0, -4.35)
  c:PivotTo(cf)
  local glow = T < CUTS[2] and 2.2 or (T < CUTS[3] and lerp(1.5, 2.3, (T - CUTS[2]) / (CUTS[3] - CUTS[2])) or 2.6)   -- a billboard taller than the picture is not drawn at all (2026-12-23)
    -- s2: the lamp grows behind his shoulder
  for _, q in c.Lamps:GetDescendants() do
    if q:IsA("BillboardGui") then q.Size = UDim2.fromScale(glow, glow) end
    if q:IsA("SpotLight") then q.Brightness = (T >= CUTS[2] and T < CUTS[3]) and lerp(7, 13, (T - CUTS[2]) / (CUTS[3] - CUTS[2])) or 7 end
  end
  local roll = ((noseX(math.min(T, T_BRAKE))) + 50) / 1.08   -- wheels turn until they lock
  for _, w in c:GetChildren() do
    local rel = w:GetAttribute("Rel")
    if rel and w.Name:find("wheel") then w:PivotTo(cf * rel * CFrame.Angles(0, 0, -roll)) end
    if w.Name == "brake" then for _, p in w:GetDescendants() do if p:IsA("BasePart") then p.Material = brake > 0 and Enum.Material.Neon or Enum.Material.SmoothPlastic; p.Color = brake > 0 and Color3.fromRGB(255, 40, 30) or Color3.fromRGB(120, 16, 14) end end end
  end
  -- the driver throws his weight on the wheel
  if not A:FindFirstChild("Driver") then local r = CAST.Driver:Clone(); r:ScaleTo(0.8); r.Name = "Driver"; r.Parent = A end
  local d = actor("Driver"); d:PivotTo(cf * CFrame.new(-1.4, 2.95, -0.35)); clip(d, "breathing_idle", T); hips(d, 90)
  pose(d, { RA = { 78, -6 }, LA = { 78, -6 }, RL = 90, LL = 90, BF = 4 + 20 * brake, HU = 6 + 10 * brake })
  return c, d, cf
end

---------------------------------------------------------------- Mia, her bag, the ball
local MIA = V(-6, 0, 3.6)
local T_STOP, T_SEE = 1.25, 1.41
local M_RUN, M_END = V(0.28, 0, -0.96).Unit, V(0.99, 0, 0.09).Unit   -- she runs at the road, then swings down the lane after the ball: her back to the car
local M_BT = 25                                                        -- her shoulders twist left as she looks back
local function miaAt(T)   -- her feet on the road plan (x, z)
  if T >= T_STOP then return MIA.X, MIA.Z end
  local k = T / T_STOP; local kk = 1 - (1 - k) ^ 1.5
  return lerp(-8.4, MIA.X, kk), lerp(12.4, MIA.Z, kk)
end
local function miaDir(T) return M_RUN:Lerp(M_END, ease((T - (T_STOP - 0.45)) / 0.5)).Unit end
local function mia(T)
  local m = actor("Mia"); local s = m:GetScale()
  local x, z = miaAt(T); local f = miaDir(T)
  put(m, O.X + x, 3, z, O.X + x + f.X * 10, z + f.Z * 10)
  if T < T_STOP then
    gait(m, "run", T, { ph = 0.15, k = 1 - 0.6 * ease((T - (T_STOP - 0.22)) / 0.22) })   -- chasing her ball; she slows into the stop
    face(m, "Mia", "")
  else
    face(m, "Mia", T >= T_SEE and "scared" or "")
    clip(m, "breathing_idle", 0.3)
    -- the lamps hit her: head and shoulders snap round over her left shoulder (toward the lens side and the car), arms up
    local k = ease((T - T_SEE) / 0.13); local settle = ease((T - T_STOP) / 0.16)
    local shake = k * 1.5 * math.sin(T * 31)
    pose(m, { RA = { 18 + 126 * k + shake, 22 * k }, LA = { 18 + 22 * k - shake, 34 * k },   -- the arm on the lens side stays low: her face over her shoulder
      HT = 85 * k, HU = 4 * k, BT = M_BT * k, BF = 12 * (1 - settle) - 8 * k })
  end
  local ball = P.Ball; used[ball] = true
  local b0, b1, b2 = V(-7.6, 0.55 + 0.63, 10.4), V(-5.0, ROAD + 0.55, 3.4), V(-0.6, ROAD + 0.55, 3.0)
  local bp = T < 0.9 and b0:Lerp(b1, T / 0.9) or b1:Lerp(b2, 1 - (1 - clamp((T - 0.9) / 2.6)) ^ 2)
  if T < 0.9 then bp = V(bp.X, math.max(bp.Y, ROAD + 0.55) + 0.5 * math.abs(math.sin(T * 9)) * (1 - T / 0.9), bp.Z) end
  ball:PivotTo(CFrame.new(O + bp) * CFrame.Angles(-T * 7, 0, T * 2))
  local bag = P.Bag; used[bag] = true
  after(function()
    local sw = 0
    if T > T_STOP then local tt = T - T_STOP; sw = rad(34) * math.exp(-tt * 1.3) * math.sin(tt * 7.5) end          -- she stops, the bag swings on
    local away = rad(38) * ease((T - (CUTS[3] + 0.38)) / 0.2)                                                       -- s3: the loop swings out of his reach
    bag:PivotTo(m.Torso.CFrame * CFrame.new(0, -0.2 * s, 0.5 * s + 0.44 * BAG_S) * CFrame.new(0, 1.2 * BAG_S, 0) * CFrame.Angles(-sw, away, 0) * CFrame.new(0, -1.2 * BAG_S, 0))
  end)
  return m
end
local function loopPos() local bag = P.Bag; return (bag:GetPivot() * CFrame.new(0, 1.64 * BAG_S, -0.1 * BAG_S)).Position end

---------------------------------------------------------------- Eli: runs the pavement, leaps the curb, hangs, lands and reaches
local TAU = (CFrame.Angles(0, rad(M_BT), 0) * M_END).Unit                    -- where her shoulders face once she has looked back
local LOOP0 = MIA - TAU * 0.78                                               -- where the loop hangs behind her neck (plan)
local E0, E1 = V(-18.6, 0, 15.6), V(-10.8, 0, 12.0)                         -- run start, take-off at the curb (1.1 s)
local REACH, SHOULDER = 1.3, 0.48                                             -- root to loop along his run, and his right shoulder's offset (M.gap tunes them)
local E3 do local f = (LOOP0 - E1).Unit; E3 = LOOP0 - f * REACH - V(-f.Z, 0, f.X) * SHOULDER end   -- the reach mark
local T_LEAP, T_LAND = 1.1, CUTS[3] - 0.02
local T_REACH = CUTS[3] + 0.33          -- 'reach'
function eliAt(T)   -- x, z, height over the ground
  if T < T_LEAP then local p = E0:Lerp(E1, T / T_LEAP); return p.X, p.Z, 0 end
  local k = clamp((T - T_LEAP) / (T_REACH - T_LEAP))
  local kk   -- fast off the curb in s1, the stretched second in s2, and in s3 only the last settle, slowing to a stop (a body sliding at full speed through the tight insert and stopping dead read as a pop)
  if T < CUTS[2] then kk = k * 1.5
  elseif T < CUTS[3] then kk = lerp(0.62, 0.965, (T - CUTS[2]) / (CUTS[3] - CUTS[2]))
  else local u = clamp((T - CUTS[3]) / (T_REACH - CUTS[3])); kk = 0.965 + 0.035 * u * (2 - u) end
  local p = E1:Lerp(E3, clamp(kk))
  local up = ease((T - T_LEAP) / 0.3) * 1.25
  local down = ease((T - (CUTS[3] - 0.25)) / (T_LAND - CUTS[3] + 0.25))
  local hang = 1 - 0.25 * clamp((T - 1.41) / (CUTS[3] - 1.41))
  return p.X, p.Z, up * hang * (1 - down)
end
local FACE_DIR = (E3 - E1).Unit
local function eli(T)
  local e = actor("Eli"); local s = e:GetScale()
  local x, z, h = eliAt(T)
  local g = ground(O.X + x, z, 3)
  local base = (h > 0.02) and ROAD or g
  local tx, tz = x + FACE_DIR.X * 20, z + FACE_DIR.Z * 20
  put(e, O.X + x, 3, z, O.X + tx, tz, { y = base + h })
  local s3 = T - CUTS[3]
  if T < T_LEAP then
    gait(e, "run", T, { ph = 0.05, lean = 4 })
    face(e, "Eli", "alarm")
  elseif T < T_LAND then
    -- the leap: one stride held, legs split in the air, the body thrown forward (a bare BF tips these rigs BACK, so the lean is negative)
    local arm = ease((T - 1.6) / 0.33)                              -- s1 1.6-1.95: his arm comes out for her
    local s2 = T - CUTS[2]
    local drive = ease((s2 - 0.7) / 0.22)                           -- right shoulder drives into the reach
    local kick = 4 * math.sin(T * 5)                                -- the legs keep working in the air
    Act.apply(e, { RL = 66 + kick, LL = -38 - kick, BF = -(14 + 6 * drive), BT = 10 * drive, HU = 46, HT = -12, RA = { 12 + 26 * arm + 14 * drive, 6 }, LA = { -32, 12 } }, false)
    face(e, "Eli", (T >= CUTS[2] + 0.57) and "alarm" or "strain")
  else
    clip(e, "breathing_idle", 0.2)
    local reach = ease((T - (CUTS[3] - 0.3)) / (T_REACH - CUTS[3] + 0.3))   -- long ease: a fast reach popped in the tight insert (video_check)
    local miss = ease((s3 - 0.42) / 0.18)                           -- shuts on nothing, the arm drops a little
    local look = ease((s3 - 0.46) / 0.32)                           -- eyes drop to the left hand
    local lift = ease((s3 - 0.1) / 0.42)                            -- the device comes up in the left hand
    local sq = ease((s3 - 0.6) / 0.06)
    pose(e, { BF = 22 * reach - 8 * miss, BT = 14 * reach - 8 * look, HU = 10 - 30 * look, HT = -16 * look,
      RA = { 84 * reach - 26 * miss, -4 }, LA = { -20 + 48 * lift + 5 * sq, 10 * lift }, RL = -24 * reach * (1 - miss), LL = 30 * reach })
    face(e, "Eli", (s3 >= 0.43) and "alarm" or "strain")
  end
  local dev = P.Device; used[dev] = true
  after(function()
    local la = e["Left Arm"]
    -- gripped in the left fist: the device's up runs along the arm's front, its face turns back toward his eyes
    local cf = la.CFrame * CFrame.new(0, -0.98 * s, -0.12) * CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, -1), V(0, -1, 0)) * CFrame.new(0, -0.55 * DEV_S, 0)
    dev:PivotTo(cf)
    local sq = ease((s3 - 0.6) / 0.06); local snap = ease((s3 - 0.63) / 0.08)
    for _, c in dev:GetChildren() do
      local rel = c:GetAttribute("Rel")
      if rel then
        if c.Name == "button" then c:PivotTo(cf * rel * CFrame.new(0, 0, 0.1 * DEV_S * sq))
        elseif c.Name:find("ring") then c:PivotTo(cf * rel * CFrame.Angles(0, 0, rad(120) * snap * (c.Name == "ring2" and -1 or 1)))
        else c:PivotTo(cf * rel) end
      end
    end
  end)
  return e, s
end

---------------------------------------------------------------- the neighbours: nobody stands idle
local function street(T)
  local list = {}
  local w = actor("PumpkinWoman"); put(w, O.X - 43.2, 5, 23.6, O.X - 43.2, 0)        -- on her porch, watering; then hands to her mouth
  clip(w, "breathing_idle", T)
  local k = ease((T - 1.0) / 0.2)
  pose(w, { RA = { 58 + 6 * math.sin(T * 5) + 92 * k, 4 - 24 * k }, LA = { 14 + 136 * k, -24 * k }, BF = 8 - 12 * k, HT = 20 * k })
  list[#list + 1] = w
  local n2 = actor("Neighbour2")                                                       -- walks the pavement behind her, stops dead and turns
  local nx = -0.6 - 3.4 * math.min(T, 1.05)
  put(n2, O.X + nx, 3, 15.0, O.X + nx - 20, 15.0)
  if T < 1.05 then gait(n2, "walk", T) else clip(n2, "surprised", T - 1.05); pose(n2, { HT = 55 * ease((T - 1.05) / 0.2) }) end
  list[#list + 1] = n2
  local n1 = actor("Neighbour1"); local x1 = -52 - 3.2 * T                               -- far side pavement, walking away, looks back
  put(n1, O.X + x1, 3, -20, O.X + x1 - 20, -20); gait(n1, "walk", T); pose(n1, { HT = -50 * ease((T - 1.2) / 0.25) }, true)
  list[#list + 1] = n1
  return list
end

---------------------------------------------------------------- cameras: recipe numbers from the cookbook (shots.md), paths fixed by hand in the open road
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function scene(T)
  world(T)
  local c, drv, ccf = car(T)
  local m = mia(T)
  local e, es = eli(T)
  local ns = street(T)
  return m, e, c, ccf, ns
end

-- s1 "My sister ran in front of a car." FULL, recipe 2 (fov 38, lens at chest 3.6, push 12%), from the far side of the
-- road looking at the houses: Mia runs at the lens off the curb, the lamps sweep onto her and the car's nose slides in
-- at FRAME RIGHT, Eli leaves the curb behind her
shot(1, "s1 she runs out", function(t, u, d, T)
  scene(T)
  local p0 = O + V(-7.6, ROAD + 3.6, -10.2)
  local l0 = O + V(-7.0, ROAD + 3.0, 6)
  local l1 = O + V(-7.8, ROAD + 2.9, 5)
  local p1 = p0 + (l1 - p0) * 0.12
  return shotCam(p0, p1, l0, l1, u, T), 38
end)
-- s2 "I had one second" CLOSE, recipe 6 (fov 32, dist 5, push 10%): Eli in the air, 3/4 from his right and a little
-- above, the near headlamp behind his shoulder growing
local S2DIR = (FACE_DIR * math.cos(rad(30)) + V(-FACE_DIR.Z, 0, FACE_DIR.X) * math.sin(rad(30))).Unit
function s2car(T)   -- the kerb-side lamp sits behind his right... frame-right shoulder and comes on
  local x, z = eliAt(T); local k = (T - CUTS[2]) / (CUTS[3] - CUTS[2])
  local camRight = V(S2DIR.Z, 0, -S2DIR.X)
  local lamp = V(x, 0, z) + FACE_DIR * 0.9 - S2DIR * lerp(8.6, 6.4, k) + camRight * lerp(1.0, 0.75, k)
  return lamp.X + 0.26, lamp.Z - 2.66
end
shot(2, "s2 one second", function(t, u, d, T)
  local m, e = scene(T)
  solve(e)
  local headP = e.Head.Position
  local dist = 5 * (1 - 0.10 * OSCam.ease(u))
  local p = headP + S2DIR * dist + V(0, 1.9, 0)
  return OSCam.handheld(CFrame.lookAt(p, headP + V(0.0, -0.3, 0) + V(S2DIR.Z, 0, -S2DIR.X) * 0.35), T, 0.3), 32
end)
-- s3 "to reach her." INSERT, recipe 5 (fov 36, push 9%), high over Eli's left side from where the car is coming:
-- the bag and its orange loop at the top, the open right hand comes in from frame right and shuts on air; at the bottom
-- of the frame the left hand squeezes the device; white on the cut
shot(3, "s3 the reach", function(t, u, d, T)
  local m, e = scene(T)
  local right = V(-FACE_DIR.Z, 0, FACE_DIR.X)
  local aim = O + LOOP0 + V(0, ROAD + 3.1, 0) - FACE_DIR * 0.4 - right * 1.0
  local p0 = aim + (-right * 0.9 - FACE_DIR * 0.42).Unit * 4.9 + V(0, 5.6, 0)
  local l1 = aim + V(0, -0.45, 0) - right * 0.55 - FACE_DIR * 0.25      -- drifts to the device in the left hand
  local p1 = p0 + (l1 - p0) * 0.06
  return shotCam(p0, p1, aim, l1, u, T, 0.3), 36
end)

---------------------------------------------------------------- driver (the recorder: count / frame / finish; overlap_check: ACTORS/PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  for _, p in P:GetChildren() do park(p) end
  local cf, vf, focus = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf, focus
end
function M.frame(i)
  ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("mapledusk")
  if not loaded then
    preFaces(); loaded = true
  end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  local cf, vf = run(s, t, u, T)
  -- the squeeze: the device throws a white pulse of light (s3 0.62 -> end); the fade to full white on the cut is the
  -- edit's (v1_clip.py): a flat white frame reads as a covered window to the recorder
  local pl = P.Device:FindFirstChild("Pulse", true); local a = clamp((T - (CUTS[3] + 0.5)) / 0.37); a = a * a   -- eased in: a linear start popped
  if pl then pl.Brightness = 7 * a; pl.Range = 8 + 8 * a end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=mapledusk", i, s.name:match("^%S+"))   -- set= picks the REC_SETGRADE entry
end
-- where each posed head lands in the 9:16 frame (% from the top, % from the left)
function M.faces(i)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, r in A:GetChildren() do
    local h = used[r] and r:FindFirstChild("Head")
    if h then
      local p = cf:PointToObjectSpace(h.Position)
      if p.Z < 0 then
        local y, x = 0.5 - p.Y / -p.Z / (2 * tv), 0.5 + p.X / -p.Z / (2 * tv * 9 / 16)
        if x > 0 and x < 1 and y > 0 and y < 1 then o[#o + 1] = string.format("%s %.0f %.0f", r.Name, y * 100, x * 100) end
      end
    end
  end
  return table.concat(o, ", ")
end
-- debug: how far the right hand is from the loop at frame i
function M.proj(i)   -- debug: where the lamps land in the 9:16 frame (% from the top, % from the left, depth)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, q in P.Car.Lamps:GetChildren() do if q.Name == "Lamp" then
    local p = cf:PointToObjectSpace(q.Position)
    o[#o + 1] = string.format("lamp y %.0f x %.0f depth %.1f", (0.5 - p.Y / -p.Z / (2 * tv)) * 100, (0.5 + p.X / -p.Z / (2 * tv * 9 / 16)) * 100, -p.Z)
  end end
  return table.concat(o, "; ")
end
function M.gap(i)
  M.frame(i)
  local e = A:FindFirstChild("Eli"); local s = e:GetScale()
  local tip = (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)).Position
  local d = e.HumanoidRootPart.CFrame:VectorToObjectSpace(loopPos() - tip)
  return string.format("hand-loop %.2f (right %.2f up %.2f ahead %.2f)", d.Magnitude, d.X, d.Y, -d.Z)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
