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
for k, v in { Eli_alarm = "rbxassetid://104596868863313", Eli_awe = "rbxassetid://89053471034783", Eli_dread = "rbxassetid://119723474246698", Eli_flat = "rbxassetid://83424363856257", Eli_glad = "rbxassetid://75717031679551", Eli_glad_talk = "rbxassetid://108477691187943", Eli_grin = "rbxassetid://83250187734045", Eli_hurt = "rbxassetid://108080458349038", Eli_numb = "rbxassetid://139934072477724", Eli_smile = "rbxassetid://80271333612496", Eli_strain = "rbxassetid://88611801884295", Eli_tear = "rbxassetid://104388810945623", Eli_worry = "rbxassetid://112235815289977", Eli_worry_talk = "rbxassetid://108895555088186", Mia_scared = "rbxassetid://115543414597410", Mia_talk = "rbxassetid://115989777435951", Screen_door = "rbxassetid://119292676646398", Screen_face = "rbxassetid://108251722045127", Screen_locker = "rbxassetid://100854268170996", Screen_lunge = "rbxassetid://86796783833554", Screen_page = "rbxassetid://76996924495901", Screen_three = "rbxassetid://98250455448368" } do FACES[k] = v end
---------------------------------------------------------------- the house scenes' shared helpers (scenes 5-8, s34-s59)
-- build_house.py puts this below the shot-file head (OMSGateStills head, OSCam, Act, gait) and above each scene body.
-- Set-local coordinates, origin 50000: +X east, +Z north. ENTRY x -10..10, z 0..16, front door in the south wall (x 0),
-- kitchen arch in the north wall (x -3..3), hall mouth in the west wall (z 4.3..10.7). HALL x -42..-10, z 4..11, photos
-- on the north wall. STORAGE ROOM behind the bedroom door at the hall's west end (frame R, the set's RoomFrame).
local FPS = 30
local O = V(50000, 0, 0)
local SET = workspace.SetHouseOMS
local P = workspace:FindFirstChild("ShotPropsH") or Instance.new("Folder"); P.Name = "ShotPropsH"; P.Parent = workspace
local SSH = game:GetService("ServerStorage")
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function seg(t, a, b) return clamp((t - a) / (b - a)) end
local function bump(t, c, w) return math.exp(-((t - c) / w) ^ 2) end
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
local function home(i) local c = i:GetAttribute("Home0"); if not c then c = i:IsA("Model") and i:GetPivot() or i.CFrame; i:SetAttribute("Home0", c) end; return c end
local function move(i, cf) if i:IsA("Model") then i:PivotTo(cf) else i.CFrame = cf end end
local function dirLerp(a, b, k)   -- turn from facing a to facing b the short way round
  local x, y = math.atan2(a.X, a.Z), math.atan2(b.X, b.Z)
  local w = x + ((y - x + math.pi) % (2 * math.pi) - math.pi) * k
  return V(math.sin(w), 0, math.cos(w))
end
local function path(pts, dist)   -- a point `dist` studs along a polyline of set-local Vector3s, and the direction there
  for i = 1, #pts - 1 do
    local a, b = pts[i], pts[i + 1]; local l = (b - a).Magnitude
    if dist <= l or i == #pts - 1 then return a + (b - a).Unit * math.min(dist, l), (b - a).Unit end
    dist -= l
  end
end
local function stand(who, p, f, T, cl, key)   -- on the floor at set-local p, facing direction f
  local r = actor(who, key); put(r, O.X + p.X, 3, p.Z, O.X + p.X + f.X * 20, p.Z + f.Z * 20); if cl then clip(r, cl, T) end; return r
end
local function handR(e) return (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * e:GetScale(), 0)).Position end
local function handL(e) return (e["Left Arm"].CFrame * CFrame.new(0, -1.0 * e:GetScale(), 0)).Position end
local function said(T, a, b) return T >= a and T < b and math.floor((T - a) / 0.09) % 4 < 2 end   -- mouth open on the syllables of a quote
local PIECES = {}
local function piece(n) local p = PIECES[n]; if p == nil then p = SET:FindFirstChild(n, true) or false; PIECES[n] = p end; return p or nil end

---------------------------------------------------------------- props (ShotPropsH). Bump H_V when they change.
local H_V = 5
local BAG_S, DEV_S = 0.7, 0.65
local function part(parent, name, size, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; if shape then p.Shape = shape end; p.Size = size; p.Color = color; p.Material = mat or Enum.Material.SmoothPlastic
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.Parent = parent; return p
end
local function ensureH()
  if P:GetAttribute("H_V") == H_V then return end
  P:ClearAllChildren()
  local bag = SSH.OMS_Kit.MiaBag:Clone(); bag.Name = "Bag"; bag:ScaleTo(BAG_S)
  for _, p in bag:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  bag.Parent = P; bag.Loop:SetAttribute("Rel0", bag:GetPivot():ToObjectSpace(bag.Loop:GetPivot()))
  local tw = Instance.new("Model"); tw.Name = "Towel"   -- Mom's tea towel: pivot = the top of her shoulder, one half down her front, one down her back
  local TC = Color3.fromRGB(214, 90, 70)
  part(tw, "Top", V(0.7, 0.1, 1.2), TC, Enum.Material.Fabric).CFrame = CFrame.new(0, 0.05, 0)
  part(tw, "Front", V(0.7, 1.1, 0.1), TC, Enum.Material.Fabric).CFrame = CFrame.new(0, -0.5, -0.6)
  part(tw, "Back", V(0.7, 0.8, 0.1), TC, Enum.Material.Fabric).CFrame = CFrame.new(0, -0.35, 0.6)
  part(tw, "Stripe", V(0.72, 0.12, 0.12), Color3.fromRGB(250, 240, 220), Enum.Material.Fabric).CFrame = CFrame.new(0, -0.85, -0.6)
  tw.WorldPivot = CFrame.new(); tw.Parent = P
  for k = 1, 9 do   -- maple leaves the open door lets in
    local l = part(P, "Leaf" .. k, V(0.5, 0.03, 0.42), ({ Color3.fromRGB(214, 92, 40), Color3.fromRGB(232, 150, 44), Color3.fromRGB(196, 60, 44) })[k % 3 + 1], Enum.Material.Grass); l.CastShadow = false
  end
  -- the device (scenes 7-8), its light, the white light on the boy in the window
  local dev = workspace.OMS_Props.OMS_Button:Clone(); dev.Name = "Device"; dev:ScaleTo(DEV_S)
  local pv = dev:GetPivot(); for _, c in dev:GetChildren() do if c:IsA("Model") then c:SetAttribute("Rel", pv:ToObjectSpace(c:GetPivot())) end end
  for _, p in dev:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false; p.CanQuery = false end end
  dev.Parent = P
  local host = part(P, "FX", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); host.Transparency = 1
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(190, 220, 255); pl.Brightness = 0; pl.Range = 9; pl.Shadows = false; pl.Parent = host
  local bb = Instance.new("BillboardGui"); bb.Name = "Ring"; bb.Enabled = false; bb.Parent = host
  local sp = Instance.new("BillboardGui"); sp.Name = "Spikes"; sp.Enabled = false; sp.Parent = host
  local gh = part(P, "Ghost", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); gh.Transparency = 1
  local gl = Instance.new("PointLight"); gl.Name = "Light"; gl.Color = Color3.fromRGB(236, 242, 255); gl.Brightness = 0; gl.Range = 9; gl.Shadows = false; gl.Parent = gh
  -- the picture on the device: a small lit card that stands on its top edge (SurfaceGui on both faces)
  local card = part(P, "Card", V(0.84, 0.6, 0.16), Color3.fromRGB(16, 20, 30)); card.CastShadow = false
  for _, fc in { Enum.NormalId.Front, Enum.NormalId.Back } do
    local sg = Instance.new("SurfaceGui"); sg.Name = fc.Name; sg.Face = fc; sg.LightInfluence = 0; sg.Brightness = 1.6; sg.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; sg.PixelsPerStud = 200; sg.Parent = card
    local im = Instance.new("ImageLabel"); im.Name = "Pic"; im.Size = UDim2.fromScale(1, 1); im.BackgroundColor3 = Color3.fromRGB(12, 16, 26); im.BorderSizePixel = 0; im.ScaleType = Enum.ScaleType.Crop; im.Parent = sg
    local no = Instance.new("ImageLabel"); no.Name = "Static"; no.Size = UDim2.fromScale(1, 1); no.BackgroundTransparency = 1; no.Image = "rbxasset://textures/particles/sparkles_main.dds"; no.ScaleType = Enum.ScaleType.Tile; no.TileSize = UDim2.fromOffset(40, 40); no.ImageColor3 = Color3.fromRGB(220, 232, 255); no.Visible = false; no.Parent = sg
  end
  for k = 1, 3 do   -- the three pictures the device throws on the man (s57)
    local c = part(P, "Pic" .. k, V(0.62, 0.9, 0.02), Color3.new(0, 0, 0)); c.Transparency = 1; c.CastShadow = false
    local sg = Instance.new("SurfaceGui"); sg.Name = "Gui"; sg.Face = Enum.NormalId.Front; sg.LightInfluence = 0; sg.Brightness = 1.3; sg.Parent = c
    local im = Instance.new("ImageLabel"); im.Name = "Pic"; im.Size = UDim2.fromScale(1, 1); im.BackgroundTransparency = 1; im.ScaleType = Enum.ScaleType.Crop; im.Parent = sg
  end
  P:SetAttribute("H_V", H_V)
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
-- the picture: pic = a key of FACES (Screen_...), static = snow instead of a picture
local SCREEN_UP = 2.25   -- studs (before DEV_S) from the device's pivot to the card's centre, along the device's up
local function screen(cf, pic, static)
  local c = P.Card; used[c] = true
  c.CFrame = cf * CFrame.new(0, SCREEN_UP * DEV_S, 0)
  for _, sg in c:GetChildren() do if sg:IsA("SurfaceGui") then sg.Pic.Image = FACES[pic] or ""; sg.Static.Visible = static == true; sg.Static.Position = UDim2.fromOffset(-math.random(0, 30), -math.random(0, 30)) end end
end
-- her bag on her back; H() = the hand that holds the loop (the loop points at it)
local function bagCF(m, sw)
  local s = m:GetScale()
  return m.Torso.CFrame * CFrame.new(0, -0.2 * s, 0.5 * s + 0.44 * BAG_S) * CFrame.new(0, 1.2 * BAG_S, 0) * CFrame.Angles(-(sw or 0), 0, 0) * CFrame.new(0, -1.2 * BAG_S, 0)
end
local function bag(m, sw, H)
  local b = P.Bag; used[b] = true
  after(function()
    local cf = bagCF(m, sw); b:PivotTo(cf)
    local lp = b.Loop; lp:PivotTo(cf * lp:GetAttribute("Rel0"))
    if H then
      local p = lp:GetPivot().Position; local up = (H() - p).Unit
      local right = cf.RightVector; local back = right:Cross(up).Unit; right = up:Cross(back).Unit
      lp:PivotTo(CFrame.fromMatrix(p, right, up, back))
    end
  end)
end
local function towel(mo, swing)   -- over Mom's left shoulder
  local t = P.Towel; used[t] = true
  after(function() local s = mo:GetScale(); t:PivotTo(mo.Torso.CFrame * CFrame.new(-0.62 * s, 1.0 * s, 0) * CFrame.Angles(rad(swing or 0), 0, 0)) end)
end

---------------------------------------------------------------- the house's own life: fan, pendulum, TV glow, coats, the front door, leaves
local function hinge(p, at, cf) p.CFrame = CFrame.new(at) * cf * CFrame.new(-at) * home(p) end
local function world(T, gust)   -- gust 0..1 = the draught from the open door (coats swing)
  local b = piece("Blades"); if b then b:PivotTo(home(b) * CFrame.Angles(0, T * 5, 0)) end
  local pd = piece("Pendulum"); if pd then pd:PivotTo(home(pd) * CFrame.Angles(rad(9) * math.sin(T * math.pi), 0, 0)) end
  local tv = piece("TVGlow"); local l = tv and tv:FindFirstChildWhichIsA("Light"); if l then l.Brightness = 1.1 + 0.6 * math.noise(T * 5, 3.3) end
  local coats = piece("Coats")
  if coats then for i, c in coats:GetChildren() do local h = c:GetAttribute("Hook"); if h then hinge(c, h, CFrame.Angles(rad(13) * (gust or 0) * math.sin(T * 8 + i * 1.3), 0, 0)) end end end
end
local function frontDoor(a) local d = piece("FrontDoor"); if d then d:PivotTo(home(d) * CFrame.Angles(0, -rad(a), 0)) end end
local function leaves(T, k)   -- k 0..1: blown in over the mat, then lying there
  for i = 1, 9 do
    local l = P["Leaf" .. i]; used[l] = true
    local a = i * 2.4; local r = 0.6 + (i % 4) * 0.75
    local land = V(math.sin(a) * 1.6 - 0.2, 0.16, 0.6 + r * 1.3)
    local from = V(math.sin(a) * 1.2, 1.4 + (i % 3) * 0.5, -3 - i * 0.3)
    local kk = ease(clamp(k * 1.3 - i * 0.03)); local p = from:Lerp(land, kk); p += V(0, math.sin(kk * math.pi) * 0.8, 0)
    l.CFrame = CFrame.new(O + p) * CFrame.Angles((1 - kk) * (T * 9 + i), a, (1 - kk) * (T * 7))
  end
end

---------------------------------------------------------------- cameras
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end
local function ots(a, b, dist, off, lift)   -- a lens behind a's head looking at b: `dist` behind, `off` to the side, `lift` up
  local d = V(b.X - a.X, 0, b.Z - a.Z).Unit
  return a - d * dist + V(-d.Z, 0, d.X) * off + V(0, lift or 0.3, 0)
end
---------------------------------------------------------------- Scene 7: the storage room, shots s46-s52 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 60.62-72.88 s (frame 0 here = video frame 1819). Cuts = each row's first word in words.json:
-- s46 60.62 "door", s47 63.02 "The", s48 64.15 "There", s49 65.38 "back", s50 67.10 "Every", s51 69.06 "another",
-- s52 71.40 "Then", s53 72.88.
-- ROOM coordinates (rx east, rz north; the door is in the south wall at rx 0, the black window in the north wall at
-- rz 20.3, the box bed along the east wall rx 4..9, rz 5..14.5). rx = world +Z, rz = world -X (the set's RoomFrame).
local CUTS = { 60.62, 63.02, 64.15, 65.38, 67.10, 69.06, 71.40, 72.88 }
local T0, END = CUTS[1], CUTS[#CUTS]
local function rv(x, z) return V(-42 - z, 0, 7.5 + x) end        -- room floor point -> set-local
local function RW(x, y, z) return W(-42 - z, y, 7.5 + x) end     -- room point -> world
local function rd(x, z) return V(-z, 0, x).Unit end              -- room direction -> set-local direction
local BEDSIDE = V(2.75, 0, 9.6)                                   -- where his shins stop: the edge of the bed that is not there
local F_BED = V(0.64, 0, 0.77)                                    -- turned to the boxes, still 3/4 to the window lens
local F_DOOR = V(0.1, 0, -1)                                      -- later: his back to the window, facing the door
local function eli(p, f) local e = actor("Eli"); local q, g = rv(p.X, p.Z), rd(f.X, f.Z); put(e, O.X + q.X, 3, q.Z, O.X + q.X + g.X * 20, q.Z + g.Z * 20); return e end
local function bedroomDoor(a) local d = piece("BedroomDoor"); if d then d:PivotTo(home(d) * CFrame.Angles(0, rad(90 - a), 0)) end end   -- the set is built with it open: a = 0 shut, 90 open

-- the room's own life: R1 curtain, R2 dust in the sliver, R5 bulb cord, the hall light (hall 0..1), the boxes (hop =
-- studs up, tip 0..1 = the top box goes over the edge and lands on the carpet by the door side of the bed)
local function room(T, o)
  o = o or {}
  local cu = piece("Curtain"); if cu then cu.CFrame = home(cu) * CFrame.Angles(0, 0, rad(2.2) * math.sin(T * 1.3)) end
  local bulb = piece("Bulb"); if bulb then bulb:PivotTo(home(bulb) * CFrame.Angles(rad(3 + 9 * (o.shake or 0)) * math.sin(T * (2.1 + 9 * (o.shake or 0))), 0, rad(2) * math.sin(T * 1.7))) end
  local hl = piece("HallLight"); local sp = hl and hl:FindFirstChild("Sliver"); if sp then sp.Brightness = 3 * (o.hall or 1) end
  local dust = piece("Dust")
  if dust then for i, m in dust:GetChildren() do local h = m:GetAttribute("Home"); if h then m.Position = h + V(math.sin(T * 0.5 + i) * 0.3, math.sin(T * 0.37 + i * 2.1) * 0.4 - 1.2 * (o.fall or 0), math.cos(T * 0.43 + i * 1.3) * 0.3) end end end
  local bed = piece("BoxBed")
  if bed then
    for i, b in bed:GetChildren() do
      if b:IsA("Model") then
        local cf = home(b)
        local hop = (o.hop or 0) * (0.7 + 0.3 * math.sin(i * 2.3))
        if b.Name == "TopBox" and (o.tip or 0) > 0 then
          local k = o.tip; local fall = k * k
          cf = CFrame.new(RW(lerp(5.4, 3.1, k), lerp(3.9, 0.62, fall), lerp(6.5, 6.2, k)) - O + O) * CFrame.Angles(0, 0.4, 0) * CFrame.Angles(0, 0, rad(-96) * ease(k))
        else cf = cf + V(0, hop, 0) end
        b:PivotTo(cf)
      end
    end
  end
end
-- the device's light: a point of light at `pos`; a = strength 0..1, col = colour, shadows for the flare
local function glow(pos, a, col, range, shadows)
  local h = P.FX; used[h] = true; h.CFrame = CFrame.new(pos)
  h.Pulse.Brightness = 5 * a; h.Pulse.Range = range or 9; h.Pulse.Color = col or Color3.fromRGB(190, 220, 255); h.Pulse.Shadows = shadows == true
  h.Ring.Enabled = false; h.Spikes.Enabled = false
end
local COOL, WHITE = Color3.fromRGB(170, 214, 255), Color3.fromRGB(255, 252, 244)

local S = {}
local function shot(k, name, fn, mood) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = mood or "storage", fn = fn } end

-- s46 "door. Boxes where my bed should've been." WIDE from the window side over the boxes to the lit door, HOLD: he
-- walks in out of the hall light with a hand out for a bed post, the hand lands on cardboard, his shins stop at the
-- edge of a bed that is not there; his eyes run the shape foot to pillow; the look goes out of him
local WALK = { V(0, 0, 0.4), V(1.3, 0, 5.2), BEDSIDE }
local WLEN = (WALK[2] - WALK[1]).Magnitude + (WALK[3] - WALK[2]).Magnitude
shot(1, "s46 boxes", function(t, u, d, T)
  bedroomDoor(86 + 3 * bump(t, 0.05, 0.05))
  local go = ease(seg(t, 0.1, 0.92))
  local p, dir = path(WALK, WLEN * go)
  local turn = ease(seg(t, 0.75, 1.15))
  local f = dirLerp(V(dir.X, 0, dir.Z), F_BED, turn)
  local e = eli(p, f)
  local reach = ease(seg(t, 0.3, 0.62)); local flat = ease(seg(t, 0.62, 0.8))
  local run = ease(seg(t, 1.39, 1.85))                                  -- eyes foot -> pillow
  gait(e, "walk", t, { k = ease(seg(t, 0.1, 0.25)) * (1 - ease(seg(t, 0.78, 0.95))), rate = 1.15, RA = { lerp(8, 64, reach) - 22 * flat, 6 }, LA = { 6, 4 } })
  pose(e, { HU = lerp(2, -14, ease(seg(t, 0.85, 1.2))) + 6 * run - 5 * ease(seg(t, 1.92, 2.2)), HT = lerp(0, -30, turn) + 44 * run, BF = -3 * flat }, true)
  face(e, "Eli", t > 1.6 and "hurt" or "numb")
  room(T)
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(1.5, 5.5, 15.5)); gh.Light.Brightness = 0.9; gh.Light.Range = 14
  local l0, l1 = RW(1.0, 3.5, 3.0), RW(2.5, 3.6, 8.5)
  local p0 = RW(4.3, 4.4, 17.2); local p1 = p0 + (l1 - p0) * 0.16
  return shotCam(p0, p1, l0, l1, u, T, 0.5), 44
end)

-- s47 "The button lit up." MEDIUM 3/4 over the box corner, push 18%: light pulses through the cloth at his ribs and
-- catches his chin; he looks down, opens the blazer, and it is out in his left hand, rings turning on their own
shot(2, "s47 lit", function(t, u, d, T)
  local e = eli(BEDSIDE, F_BED)
  local look = ease(seg(t, 0.26, 0.4)); local open = ease(seg(t, 0.41, 0.55)); local out = ease(seg(t, 0.55, 0.72))
  gait(e, "walk", T, { k = 0 })
  pose(e, { RA = { lerp(42, 10, ease(seg(t, 0.3, 0.6))), 6 }, LA = { lerp(6, 58, open) + 14 * out, lerp(4, -34, open) + 26 * out }, HU = lerp(-6, -26, look) + 8 * out, HT = -30 * (1 - look), BF = -4 * look }, true)
  face(e, "Eli", t > 0.63 and "dread" or "numb")
  room(T)
  local s = e:GetScale()
  after(function()
    local ribs = (e.Torso.CFrame * CFrame.new(-0.5 * s, -0.1 * s, -0.55 * s)).Position
    local pulse = bump(t, 0.16, 0.06) * 0.5 + 0.35 * ease(seg(t, 0.22, 0.45)) * (0.8 + 0.2 * math.sin(T * 11))
    if out > 0.2 then
      local cf = devIn(e["Left Arm"], s, 0, T * 220, 0, 0)
      local k = ease(seg(out, 0.2, 0.9))   -- the light rides up with the device: a jump from ribs to hand was a pop
      glow(ribs:Lerp((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, k), lerp(pulse, 0.75 + 0.1 * math.sin(T * 9), k), COOL, lerp(6, 9, k))
    else glow(ribs, pulse, COOL, 6) end
  end)
  solve(e)
  local l = e.Head.Position + V(0, -0.5, 0)
  local p0 = RW(7.6, 4.7, 14.0); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.4), 40
end)

-- the boy with the device in his left hand, facing the door (s48-s52): lift = how high he holds it, lean = into it
local function holder(T, o)
  local e = eli(BEDSIDE, F_DOOR)
  gait(e, "walk", T, { k = 0 })
  pose(e, { LA = { lerp(54, 84, o.lift or 0), lerp(-10, -22, o.lift or 0) }, RA = o.RA or { 8, 4 }, HU = o.HU or -16, HT = o.HT or 0, BF = -(o.lean or 0), DY = o.DY or 0 }, true)
  local s = e:GetScale()
  after(function()
    local cf = devIn(e["Left Arm"], s, o.sq or 0, T * 220, o.flip or 0, o.tilt or 0)
    local col = o.col or COOL
    glow((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, o.a or 0.8, col, o.range or 9, o.shadows)
    if o.pic then screen(cf, o.pic, o.static) end
  end)
  return e
end
local function front(e, dist, y, side)   -- a lens in front of him
  local q = rv(BEDSIDE.X, BEDSIDE.Z); local f = rd(F_DOOR.X, F_DOOR.Z)
  return O + q + f * dist + V(-f.Z, 0, f.X) * (side or 0) + V(0, y, 0)
end

-- s48 "There I was on the screen," INSERT over the device to his eyes, push 9%: he tilts it to us and himself, static,
-- then a face: his; the picture pulls back to the whole boy mid-lunge; he brings it closer, its light on his cheek
shot(3, "s48 screen", function(t, u, d, T)
  local close = ease(seg(t, 0.65, 0.9))
  local e = holder(T, { lift = 0.3 + 0.25 * close, flip = 1, HU = -20 + 8 * close, lean = 4 * close, pic = t < 0.3 and "Screen_face" or "Screen_lunge", static = (t > 0.28 and t < 0.32), a = 0.8 + 0.2 * math.sin(T * 23) * ease(seg(t, 0.9, 1.0)) })
  face(e, "Eli", "dread")
  room(T)
  solve(e)
  local l = e.Head.Position:Lerp(handL(e) + V(0, 0.7, 0), 0.6)
  local p0 = l + rd(F_DOOR.X, F_DOOR.Z) * 6.0 + V(0, -0.2, 0); local p1 = p0 + (l - p0) * 0.14
  return shotCam(p0, p1, l, l, u, T, 0.3), 36
end)

-- s49 "back in the headlights." MEDIUM front, push 18%: he leans in; the screen flares WHITE from below and his shadow
-- jumps up the boxes; his own right hand has come up, half out, the boy's pose; the light cuts back, he sees the hand, it sinks
shot(4, "s49 headlights", function(t, u, d, T)
  local flare = ease(seg(t, 0.47, 0.56)) * (1 - ease(seg(t, 0.95, 1.05)))
  local hand = ease(seg(t, 0.5, 0.68)) * (1 - ease(seg(t, 1.25, 1.7)))
  local sees = ease(seg(t, 1.1, 1.22))
  local e = holder(T, { lift = 0.4, flip = 1, lean = 6 * ease(seg(t, 0, 0.3)) - 3 * flare, HU = lerp(-12, -2, flare) - 14 * sees * (1 - ease(seg(t, 1.5, 1.72))), HT = -26 * sees,
    RA = { 8 + 62 * hand, 4 + 22 * hand }, a = 0.8 + 0.9 * flare, col = COOL:Lerp(WHITE, flare), range = 9 + 9 * flare, shadows = flare > 0.05, pic = "Screen_lunge" })
  face(e, "Eli", (flare > 0.3 and "alarm") or "dread")
  room(T)
  solve(e)
  local l = e.Head.Position + V(0, -0.2, 0)
  local p0 = front(e, 9.0, 4.0, -1.6); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.5), 40
end)

-- s50 "Every time I'd pressed it," s48's lens, push 9%: the plunger sinks by itself three times; each press brings up
-- a boy left behind (the shut classroom door, the ruined page, the blue locker), then all three look out at him
shot(5, "s50 pressed", function(t, u, d, T)
  local sq = bump(t, 0.02, 0.05) + bump(t, 0.70, 0.05) + bump(t, 1.24, 0.05)
  local pic = (t < 0.70 and "Screen_door") or (t < 1.24 and "Screen_page") or (t < 1.42 and "Screen_locker") or "Screen_three"
  local st = (t > 0.66 and t < 0.72) or (t > 1.20 and t < 1.26) or (t > 1.38 and t < 1.44)
  local e = holder(T, { lift = 0.5, flip = 1, sq = math.min(sq, 1), HU = -12, lean = 4, pic = pic, static = st, a = 0.8 + 0.5 * math.min(sq, 1) })
  face(e, "Eli", "dread")
  room(T)
  solve(e)
  local l = e.Head.Position:Lerp(handL(e) + V(0, 0.7, 0), 0.6)
  local p0 = l + rd(F_DOOR.X, F_DOOR.Z) * 5.4 + V(0, -0.2, 0); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.3), 36
end)

-- s51 "another me had taken my place." CLOSE, held (4% push), the black window beside his head: his eyes go to his own
-- hand on the button, his brows drop, the device lowers an inch, he sinks back against a box; in the glass a second
-- Eli, lit white from the right, still looks at us when he looks down
shot(6, "s51 another", function(t, u, d, T)
  local low = ease(seg(t, 1.2, 1.5)); local sink = ease(seg(t, 1.7, 2.3))
  local e = holder(T, { lift = 0.4 - 0.15 * low - 0.2 * sink, flip = 1, HU = lerp(-12, -24, ease(seg(t, 0.3, 0.45))) + 14 * ease(seg(t, 1.48, 1.7)), HT = 6 * sink, lean = -5 * sink, DY = -0.35 * sink, a = 0.7, pic = "Screen_three" })
  face(e, "Eli", t > 0.98 and "numb" or "dread")
  -- the other Eli outside the glass: he does not copy him
  local o = actor("OtherEli"); local q, g = rv(-0.7, 21.6), rd(0.1, -1)
  put(o, O.X + q.X, 3, q.Z, O.X + q.X + g.X * 20, q.Z + g.Z * 20, { dy = 1.9 }); gait(o, "walk", T, { k = 0 }); pose(o, { RA = { 30, 30 }, HU = -4 }, true)
  face(o, "Eli", "alarm")
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(-3.0, 6.6, 22.4)); gh.Light.Brightness = 3.2
  room(T)
  solve(e)
  local l = e.Head.Position + V(0, 0.15, 0) + rd(-1, 0) * 0.55
  local p0 = RW(3.3, 4.5, 2.4); local p1 = p0 + (l - p0) * 0.04
  return shotCam(p0, p1, l, l, u, T, 0.25), 36
end)

-- s52 "Then the floor shook." WIDE from the window, PULL 8%: the bulb cord trembles; first hit, the boxes hop and dust
-- drops, his hand grabs the stack; second hit, the top box goes over and bursts; the hall light pops and dies; he looks at the door
shot(7, "s52 shook", function(t, u, d, T)
  local h1, h2 = bump(t, 0.47, 0.05), bump(t, 0.71, 0.05)
  local tip = ease(seg(t, 0.68, 1.0))
  local dead = t > 0.9 and (t < 0.94 and 1.6 or 0) or 1
  local grab = ease(seg(t, 0.44, 0.56))
  local e = holder(T, { lift = 0.5 + 0.3 * grab, flip = 1, RA = { 8 + 40 * grab, 4 + 58 * grab }, HU = lerp(-16, 6, ease(seg(t, 0.4, 0.5))), HT = 10 * ease(seg(t, 1.0, 1.15)), DY = 0.12 * (h1 + h2), lean = 6 * grab, a = 0.8 })
  face(e, "Eli", t > 0.44 and "alarm" or "numb")
  room(T, { hop = 0.2 * h1 + 0.26 * h2, tip = tip, hall = dead, shake = ease(seg(t, 0, 0.4)) * (1 - 0.5 * ease(seg(t, 1.0, 1.4))), fall = ease(seg(t, 0.44, 1.2)) })
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(0.5, 5.5, 14.5)); gh.Light.Brightness = 1.2; gh.Light.Range = 14   -- moonlight on his back and the boxes
  local l = RW(3.0, 3.0, 7.5)
  local p1 = RW(-3.4, 4.3, 18.9); local p0 = p1 + (l - p1) * 0.08
  local cf = shotCam(p0, p1, l, l, u, T, 0.6 + 2.2 * (h1 + h2))
  return cf * CFrame.Angles(0, 0, rad(1.5) * (h1 - h2)), 44
end)

---------------------------------------------------------------- driver (same contract as the other shot files)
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
  for _, p in P:GetChildren() do park(p) end
  P.FX.Pulse.Brightness = 0; P.Ghost.Light.Brightness = 0
  bedroomDoor(86)
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensureH()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  if not loaded then preFaces(); loaded = true end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.mood)
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.mood)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() bedroomDoor(90); room(0); P.FX.Pulse.Brightness = 0; P.Ghost.Light.Brightness = 0; cam.CameraType = Enum.CameraType.Fixed end
return M
