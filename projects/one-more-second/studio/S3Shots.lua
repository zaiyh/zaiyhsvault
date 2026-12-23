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
  Eli_worry = "rbxassetid://112235815289977", Eli_grin = "rbxassetid://83250187734045", Eli_smile = "rbxassetid://80271333612496",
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
---------------------------------------------------------------- Scene 3: the green lockers, shots s12-s22 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 15.57-29.95 s (frame 0 here = video frame 467). Cuts = each row's first word in words.json:
-- s12 15.57 "After", s13 16.59 "it", s14 17.59 "When", s15 19.17 "I", s16 20.66 "The", s17 21.60 "was", s18 22.42 "Did",
-- s19 23.97 "My", s20 25.40 "They've", s21 26.58 "I", s22 28.17 "I'd", s23 29.95.
-- build_s3.py puts the shared helpers of s2_body.lua (O, SET, P, ease, face, pose, stand, home, move, the props, devIn,
-- devAt, pressFX, world) above this file. Set-local coordinates as in s2_body: lockers on the west wall, door faces at
-- x -6.24, locker 114 at z 5.95. Room 12: Eli's desk at x -40, z 28, he faces +Z (the board).
local FPS = 30
local CUTS = { 15.57, 16.59, 17.59, 19.17, 20.66, 21.60, 22.42, 23.97, 25.40, 26.58, 28.17, 29.95 }
local T0, END = CUTS[1], CUTS[#CUTS]
local SS3 = game:GetService("ServerStorage")
local P3 = workspace:FindFirstChild("ShotProps3") or Instance.new("Folder"); P3.Name = "ShotProps3"; P3.Parent = workspace
-- faces: Eli's talking worry face; Owen wears the Eyes Down "Cute Freckle Face" (Nate's), same skin, so he takes Nate's set
FACES.Eli_worry_talk = "rbxassetid://108895555088186"
FACEACC.Owen = "Cute Freckle Face"
do local add = {}; for k, v in FACES do if k:sub(1, 4) == "Nate" then add["Owen" .. k:sub(5)] = v end end; for k, v in add do FACES[k] = v end end
local S3_V = 2
local function ensure3()
  if P3:GetAttribute("S3_V") == S3_V then return end
  P3:ClearAllChildren()
  local key = SS3.OMS_Kit.KeyTag114:Clone(); key.Name = "Key"; key.Parent = P3
  for _, p in key:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  local pk = Instance.new("Model"); pk.Name = "Pumpkin"
  local b = Instance.new("Part"); b.Name = "Body"; b.Shape = Enum.PartType.Ball; b.Size = V(2.3, 2.3, 2.3); b.Color = Color3.fromRGB(232, 124, 40); b.Material = Enum.Material.Sand
  b.Anchored = true; b.CanCollide = false; b.CanQuery = false; b.Parent = pk
  local st = Instance.new("Part"); st.Name = "Stem"; st.Size = V(0.3, 0.5, 0.3); st.Color = Color3.fromRGB(70, 110, 60); st.Anchored = true; st.CanCollide = false; st.CanQuery = false
  st.CFrame = CFrame.new(0, 1.3, 0); st.Parent = pk; pk.PrimaryPart = b; pk.Parent = P3
  P3:SetAttribute("S3_V", S3_V)
end

---------------------------------------------------------------- the locker bay: paint, the bench (brought to the middle of the corridor), Owen's things
local PAINT = { blue = Color3.fromRGB(46, 96, 170), green = Color3.fromRGB(58, 128, 84) }
local SHADE = { Slab = 0, Body = 0.25, Side = 0.25, BackPanel = 0.4, Seam = 0.6 }
local SHEETS, painted
local function paint(name)
  if painted == name then return end
  if not SHEETS then SHEETS = {}
    for _, d in SET:GetDescendants() do if d:IsA("Model") and d:GetAttribute("Paint") then
      for _, p in d:GetDescendants() do local sh = p:IsA("BasePart") and SHADE[p.Name]; if sh then SHEETS[#SHEETS + 1] = { p, sh } end end end end
  end
  for _, e in SHEETS do e[1].Color = PAINT[name]:Lerp(Color3.new(0, 0, 0), e[2]) end
  for _, d in SET:GetDescendants() do if d:IsA("Model") and d:GetAttribute("Paint") then d:SetAttribute("Paint", name) end end
  painted = name
end
-- The set's bench stands against the east wall, 11.6 studs from locker 114: too far for "he bumps the bench" (s17) and
-- outside every portrait frame that holds the lockers. The shots bring it to the middle of the corridor.
local BX = -7.6
local OW = V(-1.0, 0, 5.3)            -- Owen on the bench, facing the lockers
local E0 = V(-4.75, 0, 6.6)           -- Eli at locker 114
local function bench(rattle)
  local b = SET.Bench; move(b, CFrame.new(BX, 0, 0) * home(b))
  local sk, pg = b.Sketchbook, b.SketchPage; local h = home(sk); local rel = h:ToObjectSpace(home(pg))
  local cf = CFrame.new(W(OW.X - 1.75, 2.72, OW.Z)) * CFrame.Angles(0, 0, rad(-8))
  sk.CFrame = cf; pg.CFrame = cf * rel
  local tin = b.PencilTin; local t0 = CFrame.new(BX, 0, 0) * home(tin)
  tin.CFrame = t0 * CFrame.Angles(0, rad(rattle or 0), rad((rattle or 0) * 0.6))
end
local function benchHome() local b = SET.Bench; if b:GetAttribute("Home0") then move(b, home(b)) end end
local function locker114(a) local d = SET.LockerBay.Locker114.Door; d:PivotTo(home(d) * CFrame.Angles(0, -rad(a), 0)) end
local LOCK = V(-6.0, 3.8, 6.47)       -- the handle of 114
local function keyAt(cf) local k = P3.Key; used[k] = true; k:PivotTo(cf) end
local function owen(T, draw, look)   -- seated, sketchbook on his knees; draw 0..1 = pencil going, look 0..1 = head up to Eli
  local o = actor("Owen"); sit(o, O.X + OW.X, 2.03, OW.Z, O.X - 20, OW.Z + 2, T)
  local sc = math.sin(T * 21) * draw
  pose(o, { BF = 16 - 12 * look, HU = -26 + 34 * look, HT = -14 * look, RA = { 52 + 5 * sc, -22 + 7 * sc }, LA = { 44, 16 } })
  return o
end
-- people passing along the lockers behind Eli (kind: "pumpkin" two girls carrying it, dir = +1 north, -1 south)
local function pumpkin(t, dir, z0)
  local z = z0 + dir * 3.2 * t
  local a = actor("P4"); put(a, O.X - 4.5, 3, z - 1.8, O.X - 4.5, z + dir * 60); gait(a, "walk", t, { rate = 0.9, k = 0.7, RA = { 62, -8 }, LA = { 62, 8 } })
  local b = actor("P6"); put(b, O.X - 4.5, 3, z + 1.8, O.X - 4.5, z + dir * 60); gait(b, "walk", t, { rate = 0.9, k = 0.7, ph = 0.5, RA = { 62, -8 }, LA = { 62, 8 } })
  local pk = P3.Pumpkin; used[pk] = true; pk:PivotTo(CFrame.new(W(-4.5, 3.5 + 0.06 * math.sin(t * 11), z)))
  pk.Stem.CFrame = pk.Body.CFrame * CFrame.new(0, 1.3, 0)
end
local function shoeBoy(t)   -- on the bench's south end, tying a shoe
  local r = actor("P8"); sit(r, O.X - 1.0, 2.03, 3.5, O.X - 20, 3.5, t)
  pose(r, { BF = 58, HU = -20, RA = { 96 + 6 * math.sin(t * 9), -14 }, LA = { 96 - 6 * math.sin(t * 9), 14 } }); return r
end

---------------------------------------------------------------- Room 12: the juice. The set builds the cup on Eli's LEFT; the plan keeps it on his RIGHT
-- (window side), so the shots carry cup, pools and pencil across the sheet (mirrored about the sheet's centre).
local JX, JZ = -40, 28
local CUP0 = V(JX - 1.25, 3.2, JZ + 0.3)
local TIPD = V(1, 0, 0.3).Unit
local function mirrorX(cf) local p = cf.Position; local x = 2 * (O.X + JX - 0.35) - p.X; return CFrame.new(x, p.Y, p.Z) * (cf - p) end
local function juiceParts() local j = SET.Room12:FindFirstChild("Juice") or SET:FindFirstChild("Juice", true); return j, j.Cup, j.Spill end
-- tip 0 upright .. 1 flat on the desk; spill 0..1 the juice across the page; bloom 0..1 ink; drops 0..1 falling; held = cup CFrame in a hand
local function juice(tip, spill, bloom, drops, held, pencil)
  local j, cup, sp = juiceParts()
  local n = V(0, 1, 0):Cross(TIPD); local e = O + CUP0 + TIPD * 0.45
  local cf = held or (CFrame.new(e) * CFrame.fromAxisAngle(n, rad(88) * tip) * CFrame.new(-TIPD * 0.45))
  home(cup); cup:PivotTo(cf)
  cup.Juice.Transparency = (tip > 0.35 or spill > 0.05) and 1 or 0
  for _, p in sp:GetChildren() do
    local h = home(p); local m = mirrorX(h)
    if p.Name == "Pool" then local k = clamp(spill * 5 - (p:GetAttribute("Order") - 1) * 0.8); local f = p:GetAttribute("Full")
      p.CFrame = m; p.Size = V(f.X, math.max(0.02, f.Y * k), math.max(0.02, f.Z * k)); p.Transparency = k > 0 and 0.12 or 1
    elseif p.Name == "InkBloom" then p.CFrame = m; p.Transparency = 1 - 0.75 * bloom
    elseif p.Name == "Drop" then local y = (h.Position.Y - 3.235); local fall = clamp(drops * 1.6 - y * -0.25)
      p.CFrame = CFrame.new(m.X, lerp(3.2, 0.1, fall * fall), m.Z); p.Transparency = (drops > 0 and fall < 1) and 0.1 or 1 end
  end
  local pen = j:FindFirstChild("Pencil"); if pen then local h = home(pen); local m = mirrorX(h); local q = clamp(pencil or 0)
    pen.CFrame = CFrame.new(m.Position + V(0.5 * q, 0, 0.7 * q)) * CFrame.Angles(0, q * 1.2, 0) * (m - m.Position) end
end
local function juiceHome()
  local j, cup, sp = juiceParts()
  if cup:GetAttribute("Home0") then cup:PivotTo(home(cup)); cup.Juice.Transparency = 0 end
  for _, p in sp:GetChildren() do if p:GetAttribute("Home0") then p.CFrame = home(p); p.Transparency = 1; local f = p:GetAttribute("Full"); if f then p.Size = f end end end
  local pen = j:FindFirstChild("Pencil"); if pen and pen:GetAttribute("Home0") then pen.CFrame = home(pen) end
end
local function seat(who, n, tt, key) local p = SET:GetAttribute(n); local r = actor(who, key); sit(r, p.X, p.Y, p.Z, p.X, p.Z + 60, tt); return r end
local function class(T, laugh)   -- the pupils around Eli; laugh 0..1 = the boy behind
  local b = seat("P9", "Seat4_1", T); pose(b, { BF = 8 + 10 * laugh, HU = 10 + 16 * laugh + 5 * laugh * math.sin(T * 26), RA = { 30 + 60 * laugh, 10 }, LA = { 40, 10 } })
  local g = seat("P10", "Seat4_2", T + 1); pose(g, { LA = { 168, 6 }, RA = { 40, 10 }, HU = 8 })                       -- hand up
  local n1 = seat("P1", "Seat5_1", T + 2); pose(n1, { RA = { 60 + 20 * math.sin(T * 3), -50 }, HT = -30 })              -- two boys pass a note
  local n2 = seat("P3", "Seat5_2", T + 3); pose(n2, { LA = { 60 - 20 * math.sin(T * 3), 50 }, HT = 30 })
  local y = seat("P7", "Seat3_2", T + 4); pose(y, { HU = 14 * math.sin(T * 1.6), RA = { 150 * clamp(math.sin(T * 1.6)), 20 } })   -- yawns, hand to mouth
  return b
end
local function eliSeat(T) local p = SET:GetAttribute("EliSeat"); local e = actor("Eli"); sit(e, p.X, p.Y, p.Z, p.X, p.Z + 60, T); return e end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local S = {}
local function shot(k, name, mood, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = mood, fn = fn } end
local function handR(e, s) return (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)) end
local function handL(e, s) return (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)) end
-- MATCH-A: the one lens of s12 and s17 (camera, light, furniture identical; only the paint differs)
local MA_P, MA_L = V(1.5, 3.8, -9.0), V(-5.6, 4.2, 6.5)   -- diagonal from south of the bench: the locker wall fills the frame behind Eli, the bench end is the foreground
local function matchA(u, T) local p0, l = W(MA_P.X, MA_P.Y, MA_P.Z), W(MA_L.X, MA_L.Y, MA_L.Z); return shotCam(p0, p0 + (l - p0) * 0.10, l, l, u, T, 0.8), 40 end
local function talk(r, who, emo, T, a, b)   -- mouth open on the syllables of a quote (a..b in video time)
  local n = (T >= a and T < b) and (math.floor((T - a) / 0.09) % 4) or -1
  if who == "Owen" then face(r, who, n < 0 and "" or ("worried_talk_" .. ({ 0, 1, 2, 1 })[n + 1]))
  else face(r, who, (n == 0 or n == 1) and (emo .. "_talk") or emo) end
end

-- s12 "After that, I kept" WIDE MATCH-A, held: he shuts 114 with his hip, flips the device, opens his blazer
shot(1, "s12 blue", "corridor", function(t, u, d, T)
  world(T); paint("blue"); bench(0); owen(T, 1, 0); pumpkin(t, -1, 17.5)
  local e = actor("Eli"); local s = e:GetScale()
  local bump = math.sin(clamp(t / 0.25) * math.pi)                      -- 0.0 hip-bumps the door shut
  local turn = ease((t - 0.74) / 0.24)                                  -- 0.84 'kept': turns to us
  put(e, O.X + E0.X - 0.35 * bump, 3, E0.Z + 0.8, O.X + E0.X + lerp(4, 1.5, turn), E0.Z + 0.8 + lerp(-3, -8, turn)); clip(e, "breathing_idle", T)
  local toss = clamp((t - 0.35) / 0.3)                                  -- 0.35 flips the device, 0.65 catches it without looking
  pose(e, { BT = -24 * bump, BF = 2, HU = 6, HT = lerp(-30, 0, turn), RA = { 58 + 26 * math.sin(clamp((t - 0.27) / 0.12) * math.pi), 6 }, LA = { lerp(12, 40, turn), lerp(6, 46, turn) } })
  face(e, "Eli", "smile")
  locker114(50 * (1 - ease(t / 0.2)))
  after(function()
    local sw = math.sin((t - 0.2) * 12) * 24 * math.exp(-math.max(0, t - 0.2) * 2.5)                    -- 0.25 the key swings in the lock
    keyAt(CFrame.new(O + LOCK) * CFrame.Angles(rad(sw), 0, 0))
    if toss > 0 and toss < 1 then local h = handR(e, s).Position
      devAt(CFrame.new(h + V(0, 0.4 + 2.2 * 4 * toss * (1 - toss), 0)) * CFrame.Angles(toss * math.pi * 4, 0.4, 0))
    else devIn(e["Right Arm"], s, 0, 0, 0) end
  end)
  return matchA(u, T)
end)

-- s13 "it in my blazer." MEDIUM, recipe 3 (fov 36, push 18%): it goes into the inside pocket; E.K. on BLUE beside his head
shot(2, "s13 pocket", "corridor", function(t, u, d, T)
  world(T); paint("blue"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local f = V(5.65, 0, 1.6).Unit; local right = V(-f.Z, 0, f.X)
  put(e, O.X + E0.X, 3, E0.Z + 1.0, O.X + E0.X + f.X * 9, E0.Z + 1.0 + f.Z * 9); clip(e, "breathing_idle", T)
  local inn = ease(t / 0.14)                                            -- 0.14 the device goes in
  local fall = ease((t - 0.3) / 0.08)                                   -- 0.33 'blazer': the lapel falls over it
  local pat = math.max(math.sin(clamp((t - 0.46) / 0.1) * math.pi), math.sin(clamp((t - 0.58) / 0.1) * math.pi))   -- 0.5 pats it once, twice
  local keyk = ease((t - 0.68) / 0.16)                                  -- 0.7-1.0 pulls the key from the lock, pockets the tag
  local pocket = ease((t - 0.86) / 0.14)
  pose(e, { BF = 3, HU = lerp(-12, 6, fall), HT = lerp(0, -46, keyk) * (1 - pocket), BT = -26 * keyk * (1 - pocket),
    RA = { lerp(lerp(74, 62, inn), 56, fall) + 8 * pat + lerp(0, 22, keyk) * (1 - pocket) - 40 * pocket, lerp(lerp(-20, -52, inn), -44, fall) + lerp(0, 120, keyk) * (1 - pocket) + 40 * pocket },
    LA = { lerp(46, 14, fall), lerp(50, 8, fall) } })
  face(e, "Eli", fall > 0.5 and "grin" or "smile")
  after(function()
    if inn < 1 then devIn(e["Right Arm"], s, 0, 0, 0) end
    if keyk < 0.9 then keyAt(CFrame.new(O + LOCK)) else keyAt(handR(e, s) * CFrame.Angles(rad(90), 0, 0)) end
    if pocket >= 1 then park(P3.Key) end
  end)
  local aim = W(E0.X, 4.05 * s, E0.Z + 0.6) + f * 0.3
  local p0 = aim + f * 6.4 + V(0, 0.25, 0)
  return shotCam(p0, p0 + (aim - p0) * 0.18, aim, aim + V(0, 0.2, 0), u, T, 0.6), 36
end)

-- s14 "When I spilled juice on my homework," WIDE, recipe 1 (fov 40, push 5%): low up the aisle, his desk near
shot(3, "s14 spill", "room12", function(t, u, d, T)
  world(T); local laugh = ease((t - 0.5) / 0.3); class(T, laugh)
  local e = eliSeat(T); local s = e:GetScale()
  local back = ease((t - 0.85) / 0.14)                                  -- 0.97 'homework': he spins back, both hands shoot up
  local tw = 1 - back
  pose(e, { BT = 62 * tw, HT = 34 * tw, BF = 4 + 8 * back, HU = 4 - 14 * back,
    RA = { lerp(52, 150, back), lerp(34, 16, back) }, LA = { lerp(40, 150, back), lerp(-30, 16, back) } })
  face(e, "Eli", t < 0.3 and "smile" or "alarm")
  local tip = ease((t - 0.25) / 0.18)                                   -- 0.23 elbow clips the cup, 0.3-0.43 it tips and falls
  local rock = (t > 0.23 and t < 0.3) and math.sin((t - 0.23) * 90) * 0.05 or 0
  local spill = clamp((t - 0.43) / 0.5)                                 -- 0.43 'juice': orange fans over the page
  juice(math.min(1, tip + rock), spill, clamp((t - 1.2) / 0.38), clamp((t - 1.15) / 0.43), nil, clamp((t - 0.67) / 0.3))
  local h = stand("Harlan", -27.5, 44.6, -27.5, 60, "breathing_idle", T); pose(h, { RA = { 118 + 8 * math.sin(T * 7), 8 } })   -- writes 7 x 8 on the board
  local aim = W(JX - 0.2, 3.75, JZ - 1.2)
  local p0 = W(-35.2, 4.9, 33.4); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim, u, T), 40
end)

-- s15 "I pressed it and caught the cup." FULL, recipe 2 (fov 38, push 12%): the spill unwinds, then he is there for the cup
shot(4, "s15 catch", "room12", function(t, u, d, T)
  local rew = clamp((t - 0.2) / 0.4)                                    -- 0.2-0.6 in reverse; then forward again
  world(t < 0.6 and (T0 + 4 - rew * 1.4) or T)
  local laugh = t < 0.2 and 1 or (t < 0.6 and 1 - rew or ease((t - 0.75) / 0.3) * 0.8); class(T, laugh)
  local e = eliSeat(T); local s = e:GetScale()
  local dive = ease(t / 0.08) * (1 - ease((t - 0.56) / 0.1))            -- 0.0 the hand dives in the blazer
  local catch = ease((t - 0.62) / 0.09)                                 -- 0.71 'caught': his palm is there
  local right = ease((t - 0.9) / 0.12)                                  -- 1.02 'cup': he rights it
  local raise = ease((t - 1.15) / 0.25)                                 -- 1.15-1.48 raises it to the boy behind, takes a sip
  pose(e, { BF = 6 - 4 * raise, HU = lerp(-12, 6, catch) + 10 * ease((t - 1.36) / 0.1),
    RA = { lerp(lerp(40, 66, dive), 74, catch) + 16 * raise, lerp(lerp(10, -58, dive), 34, catch) - 24 * raise },
    LA = { 44, -24 } })
  face(e, "Eli", (t < 0.71 and "alarm") or (t < 1.1 and "awe") or "grin")
  local tip2 = t >= 0.6 and ease((t - 0.6) / 0.14) * 0.34 * (1 - right) or 0
  after(function()
    local held = nil
    if catch >= 1 then local hc = handR(e, s); local n = V(0, 1, 0):Cross(TIPD)
      held = CFrame.new(hc.Position + V(0, -0.55, 0)) * CFrame.fromAxisAngle(n, rad(88) * tip2) end
    juice(t < 0.6 and (1 - ease(rew * 1.25 - 0.25)) or tip2, t < 0.6 and (1 - clamp(rew * 1.5)) or 0, t < 0.2 and 1 or 0, 0, held, t < 0.6 and (1 - rew) or 0)
    local chest = (e.Torso.CFrame * CFrame.new(-0.3 * s, 0.3 * s, -0.6 * s)).Position
    local a = 0.22 * ease((t - 0.05) / 0.08) * math.exp(-math.max(0, t - 0.13) * 6)                   -- 0.09 'pressed': the pulse glows through the cloth
    pressFX(chest, a, clamp((t - 0.1) / 0.45), false)
  end)
  local aim = W(JX - 0.3, 3.85, JZ - 1.9)
  local p0 = W(-35.9, 4.7, 31.4); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim + V(0, 0.15, 0), u, T), 38
end)

-- s16 "The locker behind me" MEDIUM, recipe 3 (fov 36, push 18%): he drops back on his locker, feels the paint, pushes off
shot(5, "s16 leans", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local drop = ease(t / 0.1)                                            -- 0.0 drops his shoulders on the door, metal booms
  local heel = ease((t - 0.1) / 0.1)                                    -- 0.14 'locker': hooks a heel on it
  local palm = ease((t - 0.3) / 0.1)                                    -- 0.38 'behind': his palm touches the paint, he glances at it
  local off = ease((t - 0.58) / 0.36)                                   -- 0.7 'me': pushes off
  local x = lerp(-5.15, -5.42, drop) + 0.9 * off; local z = 5.95 + 0.8 * off
  put(e, O.X + x, 3, z, O.X + x + lerp(8, 4, off), z - 1.0 - 4 * off); clip(e, "breathing_idle", T)
  pose(e, { BF = -6 * drop * (1 - off), HU = 8 * drop - 10 * palm, HT = 50 * palm * (1 - off),
    RL = 0, LL = 32 * heel * (1 - off), RA = { -14 * palm, 30 * palm }, LA = { 10, 8 } })
  face(e, "Eli", (t < 0.34 and "smile") or (t < 0.7 and "") or "worry")
  local aim = W(-5.3, 4.15 * s, 5.95)
  local p0 = W(-1.5, 4.15 * s + 0.1, 0.5); local p1 = p0 + (aim - p0) * 0.12
  return shotCam(p0, p1, aim, aim + V(0.6, 0, -0.4), u, T, 0.6), 36
end)

-- s17 "was green." WIDE MATCH-A, held: every door down the corridor is green; he backs into the bench
shot(6, "s17 green", "corridor", function(t, u, d, T)
  world(T); paint("green"); owen(T, 1, 0); pumpkin(t, 1, 13.0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local st1 = ease(t / 0.16); local st2 = ease((t - 0.16) / 0.14)       -- 0.0 cut on his step back; 0.18 second step, he bumps the bench
  local x = lerp(-4.4, -2.55, (st1 + st2) / 2)
  put(e, O.X + x, 3, 6.9, O.X - 20, 6.9); clip(e, "breathing_idle", T)
  local scan = ease((t - 0.4) / 0.42)                                   -- 0.4-0.82 head turns along the row, all the way down
  pose(e, { BF = -6, HU = 6, HT = lerp(46, -62, scan), RL = -12 * math.sin(st1 * math.pi), LL = -12 * math.sin(st2 * math.pi), RA = { -16, 16 }, LA = { -16, 16 } })
  face(e, "Eli", "worry")
  bench(t > 0.28 and math.sin((t - 0.28) * 50) * 9 * math.exp(-(t - 0.28) * 7) or 0)
  after(function() devIn(e["Left Arm"], s, 0, 120, 0) end)
  return matchA(u, T)
end)

-- s18 "Did they paint these?" I asked. MEDIUM over Owen's shoulder, recipe 4 (fov 38, push 9%)
shot(7, "s18 asks", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  local reach = ease(t / 0.24)                                          -- 0.0-0.27 arm goes out to the door
  local knock = (t > 0.27 and t < 0.52) and math.abs(math.sin((t - 0.27) * math.pi / 0.125)) or 0   -- 0.27 'paint': two knocks
  local rub = (t > 0.55 and t < 0.85) and math.sin((t - 0.55) * 30) or 0   -- 0.55 'these': rubs the paint
  local look = ease((t - 0.8) / 0.12)                                   -- 0.85 looks at his palm: clean
  local show = ease((t - 1.05) / 0.2)                                   -- 1.09-1.55 turns the clean palm to Owen and waits
  local fx, fz = lerp(9, 14, show), lerp(10.5, 6.3, show)
  put(e, O.X - 4.75, 3, 6.9, O.X - 4.75 + fx, fz); clip(e, "breathing_idle", T)
  pose(e, { BF = 4, HU = lerp(0, -22, look) * (1 - show), HT = 0,
    RA = { lerp(lerp(20, 84 - 10 * knock + 5 * rub, reach), 64, look) + 10 * show, lerp(6, 46 + 5 * rub, reach) * (1 - look) - 20 * look * (1 - show) }, LA = { 12, 8 } })
  talk(e, "Eli", "worry", T, 22.42, 23.3)
  local g = actor("P5"); put(g, O.X - 4.9, 3, 12.4, O.X - 20, 12.4); clip(g, "breathing_idle", T); pose(g, { RA = { 80, 0 }, HU = 4 })   -- opens a green locker as if normal
  local aim = W(-4.75, 4.0 * s, 6.75)
  local p0 = W(3.2, 5.2, 7.0); local p1 = p0 + (aim - p0) * 0.16
  return shotCam(p0, p1, aim, aim, u, T, 0.6), 38
end)

-- s19 "My friend looked up." FULL on Owen, held: pencil stops, chin lifts, eyes to Eli, to the lockers, back; one brow
shot(8, "s19 owen", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); locker114(0)
  local draw = 1 - ease((t - 0.4) / 0.08)                               -- 0.47 'friend': the pencil stops
  local look = ease((t - 0.7) / 0.18)                                   -- 0.73 'looked', 0.89 'up': eyes meet Eli's
  local o = owen(T, draw, look)
  local glance = math.sin(clamp((t - 1.05) / 0.22) * math.pi)           -- 1.1 eyes go to the lockers, back to Eli
  pose(o, { HT = -14 * look - 30 * glance, HU = -26 + 34 * look + 4 * ease((t - 1.25) / 0.1) }, true)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 4.3, 3, 5.4, O.X + 2, 5.0); clip(e, "breathing_idle", T); pose(e, { RA = { 66, 10 }, LA = { 12, 8 }, HT = 0 })   -- palm still out, frame edge
  local b = actor("P8"); local z = 2.6 - 3.4 * t; put(b, O.X - 0.2, 3, z, O.X - 0.2, -60); gait(b, "walk", t)                 -- the shoe boy leaves
  local aim = W(OW.X - 0.4, 4.25, OW.Z)
  local p0 = W(-5.6, 4.1, 0.6); local p1 = p0 + (aim - p0) * 0.10
  return shotCam(p0, p1, aim, aim, u, T, 0.5), 38
end)

-- s20 "They've always been green." MEDIUM pair, recipe 3 (fov 36, push 18%): Owen answers, already drawing again
shot(9, "s20 always", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); locker114(0)
  local shrug = math.sin(clamp(t / 0.2) * math.pi)                      -- 0.0 a small shrug
  local point = ease((t - 0.19) / 0.2) * (1 - ease((t - 0.8) / 0.1))     -- 0.19 'always' pencil comes up; 0.63 'green' at the green doors, tick tick
  local again = ease((t - 0.85) / 0.1)                                  -- 0.85-1.18 already drawing again
  local o = owen(T, again, 1 - again); talk(o, "Owen", "", T, 25.40, 26.45)
  pose(o, { DY = 0.08 * shrug, RA = { lerp(52, 84 + 6 * math.sin((t - 0.63) * 40) * ((t > 0.63 and t < 0.8) and 1 or 0), point), lerp(-22, 4, point) } }, true)
  local e = actor("Eli"); local s = e:GetScale()
  local lean = ease((t - 0.8) / 0.3)                                    -- leans in, looking for the grin that does not come
  put(e, O.X - 3.2, 3, 7.4, O.X + 1, 4.4); clip(e, "breathing_idle", T); pose(e, { BF = 4 + 14 * lean, HU = -4 - 6 * lean, RA = { 14, 8 }, LA = { 14, 8 } })
  face(e, "Eli", "worry")
  local b = actor("P5"); local z = 16 - 4.2 * t; put(b, O.X + 2.6, 3, z, O.X + 2.6, -60); gait(b, "walk", t, { LA = { 20, 30 } })   -- fountain boy walks past
  local aim = W(-2.0, 4.3, 6.2)
  local p0 = W(-5.0, 4.4, -6.4); local p1 = p0 + (aim - p0) * 0.18
  return shotCam(p0, p1, aim, aim, u, T, 0.6), 36
end)

-- s21 "I knew mine had been blue." MEDIUM, recipe 3 (fov 36, push 18%): his BLUE 114 tag flat on the GREEN door 114
shot(10, "s21 tag", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); owen(T, 1, 0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 4.85, 3, 7.15, O.X - 9, 0); clip(e, "breathing_idle", T)
  local out = ease(t / 0.2)                                             -- 0.0 the hand comes out of the pocket with the key
  local slap = ease((t - 0.34) / 0.08)                                  -- 0.40 'mine': slaps it on the door beside the plate
  local open = ease((t - 0.9) / 0.1)                                    -- 0.98 'blue': the hand opens: blue tag on green paint
  local eyes = math.sin(clamp((t - 1.2) / 0.39) * math.pi * 2)          -- 1.2-1.59 eyes tag, door, tag
  pose(e, { BF = 5, HU = 4 + 6 * eyes, HT = 8 + 10 * eyes, RA = { lerp(lerp(20, 60, out), 104, slap) - 14 * open, lerp(-30, 6, slap) + 16 * open }, LA = { 12, 8 } })
  face(e, "Eli", "worry")
  local spin = (t > 0.2 and t < 0.4) and (t - 0.2) * 30 or 0            -- 0.23 'knew': the tag spins on its ring
  after(function()
    if slap < 1 then keyAt(handR(e, s) * CFrame.Angles(spin, 0, rad(90)))
    else keyAt(CFrame.new(W(-6.12, 5.0, 6.75)) * CFrame.Angles(0, rad(90), 0)) end
  end)
  for i, who in { "P1", "P3" } do local r = actor(who); local z = 21 - 4 * t - i * 2.4; put(r, O.X - 4.9 + i * 1.3, 3, z, O.X - 4.9 + i * 1.3, -60); gait(r, "walk", t, { ph = i * 0.3 }) end   -- two kids walk by laughing
  local aim = W(-5.75, 4.55, 6.5)
  local p0 = W(-3.3, 4.3, 1.6); local p1 = p0 + (aim - p0) * 0.26
  return shotCam(p0, p1, aim, aim, u, T, 0.6), 36
end)

-- s22 "I'd scraped my initials into it." INSERT, recipe 5 (fov 36, push 9%): the key tip in his own grooves, E.K. through GREEN
shot(11, "s22 initials", "corridor", function(t, u, d, T)
  world(T); paint("green"); bench(0); locker114(0)
  local e = actor("Eli"); local s = e:GetScale()
  put(e, O.X - 5.1, 3, 7.2, O.X - 9, 0); clip(e, "breathing_idle", T)
  local down = ease((t - 0.19) / 0.3)                                   -- 0.19 'scraped': runs down the long stroke
  local bar = ease((t - 0.5) / 0.14)                                    -- 0.5 across the bar
  local lift = ease((t - 0.62) / 0.1)                                   -- 0.67 'initials': the hand lifts, E.K. clear
  local palm = ease((t - 1.02) / 0.1) * (1 - ease((t - 1.38) / 0.06))   -- 1.10 'into': presses his palm over it
  local jerk = ease((t - 1.4) / 0.12)                                   -- 1.4-1.78 hand jerks away and goes to the blazer pocket
  local tip = W(-6.2, 4.5 - 0.8 * down, 6.25 - 0.14 * bar)
  pose(e, { BF = 6 - 8 * jerk, HU = lerp(-4, 8, jerk), HT = 14,
    RA = { lerp(lerp(98 - 14 * down, 70, lift), 92, palm) * (1 - jerk) + 58 * jerk, lerp(8, 30, lift) * (1 - palm) * (1 - jerk) - 52 * jerk }, LA = { 12, 8 } })
  face(e, "Eli", jerk > 0.3 and "alarm" or "worry")
  after(function()
    if lift < 1 then keyAt(CFrame.new(tip + V(0.22, 0.3, 0.1)) * CFrame.Angles(0, rad(90), rad(-30)))
    elseif palm <= 0 and jerk <= 0 then keyAt(handR(e, s) * CFrame.Angles(0, 0, rad(90))) end
  end)
  local g = actor("P5"); put(g, O.X - 4.9, 3, 12.6, O.X - 20, 12.6); clip(g, "breathing_idle", T); pose(g, { RA = { 110 + 10 * math.sin(t * 4), 0 }, LA = { 100, 0 } })   -- hangs a coat in a green locker
  for i, who in { "P1", "P3" } do local r = actor(who); local z = 14 + 3.6 * t + i * 2.4; put(r, O.X - 4.9 + i * 1.3, 3, z, O.X - 4.9 + i * 1.3, 60); gait(r, "walk", t, { ph = i * 0.3 }) end   -- the two kids, walking on
  local aim = W(-5.85, 4.3, 6.6)
  local p0 = W(-4.3, 4.35, 2.4); local p1 = p0 + (aim - p0) * 0.18
  return shotCam(p0, p1, aim, aim, u, T, 0.5), 36
end)

---------------------------------------------------------------- driver (same contract as V1Shots / S2Shots)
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
  for _, p in P3:GetChildren() do park(p) end
  local dr = SET.Room12Door; move(dr, home(dr))
  if s.mood == "corridor" then juiceHome() else benchHome() end
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensureProps(); ensure3()
  OSCam.SKIP = { P, P3 }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  if not loaded then preFaces(); loaded = true end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.mood)
  P.FX.Pulse.Brightness = 0; P.FX.Ring.Enabled = false; P.FX.Spikes.Enabled = false
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.mood)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish()   -- leave the set as the other scenes expect it: blue lockers, bench and juice at home
  paint("blue"); benchHome(); juiceHome(); cam.CameraType = Enum.CameraType.Fixed
end
return M
