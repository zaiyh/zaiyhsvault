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
---------------------------------------------------------------- Eyes Down: every shot (V1 = s1-s8b) (projects/eyes-down/shots.md v1, plan_yes 2026-12-19), 30 fps
-- Cuts = each row's first word in words.json (studio/cuts_from_words.py s1 s10): s1 0, s2 1.067, s3 2.592, s5 4.896,
-- s7 6.579, s8 7.888, end 10.05 (s10 "At school" starts there). Cameras: OSCam (library/camera/OSCam.lua), the cookbook
-- recipe per row. Everyone in frame moves; only Mom's quoted line moves a mouth (Eli's narration is inner voice).
local FPS = 30
-- the whole video (cuts_from_words.py s1 s98, the locked voice); shot k starts at CUTS[k], NAMES[k] is its row
local CUTS = { 0, 1.067, 2.592, 3.742, 4.896, 6.579, 7.888, 8.958, 10.05, 11.167, 12.808, 14.492, 16, 16.95, 17.992, 18.958, 20.267, 21.883, 23.292, 24.175, 25.742, 26.367, 27.4, 28.517, 30.158, 32.042, 33.317, 34.458, 36, 36.75, 38.842, 39.917, 40.892, 42.771, 43.496, 44.754, 46.396, 47.721, 49.146, 50.187, 51.096, 52.337, 53.221, 54.471, 55.679, 56.754, 58.496, 59.962, 60.912, 61.937, 62.987, 64.562, 65.121, 65.579, 66.371, 67.338, 68.996, 70.062, 71.496, 72.504, 73.571, 74.512, 75.362, 76.938, 77.679, 78.779, 80.438, 82.096, 82.954, 84.221, 85.788, 87.096, 88.479, 89.938, 91.796, 92.888, 94.563, 96.361, 97.721, 99.661, 100.761, 102.601, 104.101, 105.221, 105.641, 107.801, 108.681, 110.221, 112.081, 113.341, 114.961, 115.841, 117.281, 118.561, 119.261, 121.301, 123.471, 124.688, 127.205 }
local NAMES = { "s1", "s2", "s3", "s3b", "s5", "s7", "s8", "s8b", "s10", "s11", "s12", "s13", "s14", "s15", "s16", "s17", "s18", "s19", "s20", "s21", "s22", "s23", "s24", "s25", "s26", "s27", "s28", "s29", "s30", "s31", "s32", "s33", "s34", "s35", "s36", "s37", "s38", "s39", "s40", "s41", "s42", "s43", "s44", "s45", "s46", "s47", "s48", "s49", "s49b", "s50", "s51", "s52", "s53", "s54", "s55", "s56", "s57", "s58", "s59", "s60", "s61", "s62", "s63", "s64", "s65", "s66", "s67", "s68", "s69", "s70", "s71", "s72", "s73", "s74", "s75", "s76", "s77", "s78", "s79", "s80", "s81", "s82", "s83", "s84", "s85", "s86", "s87", "s88", "s89", "s90", "s91", "s92", "s93", "s94", "s95", "s96", "s97", "s98" }
local IDX = {}; for k, n in NAMES do IDX[n] = k end
local END = CUTS[#CUTS]
local O = V(32000, 0, 0)
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local SUNROT = 90   -- cancels the recorder's 90 roll (zaiyh: "the sun is sideways")
local SUNSIZE = 63   -- billboard studs; s57 pulls the sun inside the window (Glass hides billboards behind it)
local GRIN, GRINW, SUNDIST = 0, 1, 300   -- the sun: grin shown 0..1, grin width x, distance from the lens (closer = bigger)
local SUNOVR   -- a shot may put the skybox sun where its lens can see it (s57 the class window, s59 above the guard)
local MOVED = {}   -- set models a shot moves: put back every frame
local function movePiv(m, cf) if not m:GetAttribute("Home") then m:SetAttribute("Home", m:GetPivot()) end; MOVED[m] = true; m:PivotTo(cf(m:GetAttribute("Home"))) end
local AFTER = {}   -- run after the rigs are solved: held props go on the solved hands
local function after(f) AFTER[#AFTER + 1] = f end

-- faces: a missing key puts the drawn face back (the head's face() left the last emotion on)
local FACESEEN = setmetatable({}, { __mode = "k" })   -- head -> texture already waited for
local FACEWAIT = {}   -- face meshes whose texture changed this frame: the driver waits for them to load (grey heads in stills)
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  local id = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
  if h.TextureID ~= id then h.TextureID = id end
  if not FACESEEN[h] or FACESEEN[h] ~= id then FACESEEN[h] = id; FACEWAIT[#FACEWAIT + 1] = h end
end
local function mouth(key, t) local ph = hash(key) * 7; if math.sin((t + ph) * 2.6) < -0.75 then return 0 end; return ({ 0, 1, 2, 1 })[math.floor((t + ph) * 9) % 4 + 1] end
local function talk(r, who, emo, t) face(r, who, (emo and emo .. "_" or "") .. "talk_" .. mouth(r.Name, t)) end
local function pose(r, Pz) Act.apply(r, Pz) end   -- R6Actions channels: RA/LA = { up, out }, BF, BT, HU, HT

-- shot props (ShotProps: the lens may touch them, overlap_check skips them). Bump ED_V when they change.
local function mk(parent, name, size, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.Color = color; p.Material = mat or Enum.Material.SmoothPlastic
  if shape then p.Shape = shape end
  p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CastShadow = false; p.TopSurface = Enum.SurfaceType.Smooth; p.Parent = parent
  return p
end
local ED_V = 10
local function ensureProps()
  if P:GetAttribute("ED_V") == ED_V then return end
  for _, n in { "EDOrange", "EDSprinkler", "EDTuesday", "EDPlane", "EDCoffee", "EDTrayHeld", "EDTongs", "EDFill", "EDTally", "EDStream", "EDBand", "EDCracks", "EDShards", "EDSplit" } do local x = P:FindFirstChild(n); if x then x:Destroy() end end
  local o = mk(P, "EDOrange", V(0.62, 0.62, 0.62), Color3.fromRGB(240, 132, 30), Enum.Material.SmoothPlastic, Enum.PartType.Ball)
  o.CastShadow = true
  -- the sprinkler: a green base, a brass head, and 28 droplets the frame places along the sweeping arc
  local s = Instance.new("Model"); s.Name = "EDSprinkler"
  mk(s, "Base", V(0.9, 0.18, 0.9), Color3.fromRGB(46, 110, 52), Enum.Material.Plastic, Enum.PartType.Cylinder).CFrame = CFrame.new(0, 0.09, 0) * CFrame.Angles(0, 0, rad(90))
  mk(s, "Head", V(0.18, 0.5, 0.18), Color3.fromRGB(180, 150, 70), Enum.Material.Metal).CFrame = CFrame.new(0, 0.42, 0)
  for k = 1, 28 do local d = mk(s, "Drop", V(0.09, 0.09, 0.22), Color3.fromRGB(214, 234, 250), Enum.Material.Glass); d.Transparency = 0.35 end
  s.PrimaryPart = s.Base; s.WorldPivot = CFrame.new(); s.Parent = P
  -- TUESDAY: the front page in the news box window (faces the road, -Z)
  local t = mk(P, "EDTuesday", V(1.1, 1.0, 0.04), Color3.fromRGB(236, 232, 220))
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.CanvasSize = Vector2.new(220, 200); g.LightInfluence = 1; g.Parent = t
  local function txt(y, h, s2, font)
    local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.Position = UDim2.fromScale(0.04, y); l.Size = UDim2.fromScale(0.92, h)
    l.Text = s2; l.Font = font; l.TextScaled = true; l.TextColor3 = Color3.fromRGB(24, 24, 24); l.Parent = g
  end
  txt(0.02, 0.16, "MAPLE CREEK GAZETTE", Enum.Font.Bodoni); txt(0.2, 0.32, "TUESDAY", Enum.Font.GothamBlack)
  txt(0.56, 0.14, "SUNNY ALL DAY", Enum.Font.GothamBold); txt(0.72, 0.24, "Keep your eyes down, says mayor", Enum.Font.Gotham)
  local pl = mk(P, "EDPlane", V(0.5, 0.08, 0.9), Color3.fromRGB(246, 246, 240), Enum.Material.SmoothPlastic)   -- paper plane (a folded sheet)
  local wing = Instance.new("SpecialMesh"); wing.MeshType = Enum.MeshType.Wedge; wing.Parent = pl
  local cf = mk(P, "EDCoffee", V(0.03, 0.4, 0.4), Color3.fromRGB(92, 56, 30), Enum.Material.Glass, Enum.PartType.Cylinder); cf.Transparency = 0.1
  local th = workspace.SetCafeteria.Tables.EliTable.EliTray:Clone(); th.Name = "EDTrayHeld"
  for _, x in th:GetDescendants() do if x:IsA("BasePart") then x.Anchored = true; x.CanCollide = false; x.CanQuery = false end end
  th.Parent = P
  mk(P, "EDTongs", V(0.08, 0.08, 1.2), Color3.fromRGB(190, 192, 196), Enum.Material.Metal)
  local fl = mk(P, "EDFill", V(0.2, 0.2, 0.2), Color3.new(1, 1, 1)); fl.Transparency = 1
  local pl2 = Instance.new("PointLight"); pl2.Range = 3.2; pl2.Color = Color3.fromRGB(255, 240, 225); pl2.Shadows = false; pl2.Parent = fl
  local tp = mk(P, "EDTally", V(1.5, 1.1, 0.02), Color3.fromRGB(246, 244, 236))
  local tg = Instance.new("SurfaceGui"); tg.Face = Enum.NormalId.Front; tg.CanvasSize = Vector2.new(300, 220); tg.LightInfluence = 1; tg.Parent = tp
  local tl = Instance.new("TextLabel"); tl.Name = "L"; tl.BackgroundTransparency = 1; tl.Size = UDim2.fromScale(0.92, 0.9); tl.Position = UDim2.fromScale(0.04, 0.05)
  tl.RichText = true; tl.TextWrapped = true; tl.TextScaled = true; tl.Font = Enum.Font.PermanentMarker; tl.TextColor3 = Color3.fromRGB(40, 40, 46); tl.Parent = tg
  mk(P, "EDStream", V(0.08, 1, 0.08), Color3.fromRGB(92, 56, 30), Enum.Material.Glass).Transparency = 0.1
  local bd = mk(P, "EDBand", V(2.6, 0.02, 0.9), Color3.fromRGB(255, 236, 170), Enum.Material.Neon); bd.Transparency = 0.72   -- the window's sun band on Eli's desk
  -- the ending: sky cracks (white jagged lines in a plane facing the street), glass shards, the road splitting
  local rng = Random.new(42)
  local ck = Instance.new("Model"); ck.Name = "EDCracks"
  for c = 1, 2 do
    local pos, ang = Vector2.new(c == 1 and 26 or -18, c == 1 and 6 or -10), c == 1 and 0.15 or 3.0
    local n = 26
    for i = 1, n do
      local len = rng:NextNumber(7, 14); ang += rng:NextNumber(-0.7, 0.7)
      local nxt = pos + Vector2.new(math.cos(ang), math.sin(ang)) * len
      local sg = mk(ck, "C" .. c, V(0.9 - 0.5 * i / n, 0.9 - 0.5 * i / n, len), Color3.fromRGB(255, 255, 255), Enum.Material.Neon)
      sg:SetAttribute("a", pos); sg:SetAttribute("b", nxt); sg:SetAttribute("k", i / n)
      if i % 7 == 3 then   -- a side branch
        local bang = ang + (rng:NextNumber() > 0.5 and 1 or -1) * rng:NextNumber(0.7, 1.2); local bp = pos
        for j = 1, 4 do
          local bl = rng:NextNumber(5, 9); local bn = bp + Vector2.new(math.cos(bang), math.sin(bang)) * bl; bang += rng:NextNumber(-0.5, 0.5)
          local b = mk(ck, "C" .. c, V(0.5, 0.5, bl), Color3.fromRGB(255, 255, 255), Enum.Material.Neon)
          b:SetAttribute("a", bp); b:SetAttribute("b", bn); b:SetAttribute("k", (i + j) / n); bp = bn
        end
      end
      pos = nxt
    end
  end
  ck.WorldPivot = CFrame.new(); ck.Parent = P
  local sh3 = Instance.new("Model"); sh3.Name = "EDShards"
  for i = 1, 44 do
    local w = mk(sh3, "Shard", V(rng:NextNumber(1.8, 4.2), 0.15, rng:NextNumber(2.6, 5.5)), Color3.fromRGB(150, 205, 255), Enum.Material.Glass)
    w.Transparency = 0.2; local m2 = Instance.new("SpecialMesh"); m2.MeshType = Enum.MeshType.Wedge; m2.Parent = w
    w:SetAttribute("x", rng:NextNumber(-34, 30)); w:SetAttribute("z", rng:NextNumber(-12, 16)); w:SetAttribute("y", rng:NextNumber(60, 110)); w:SetAttribute("t", rng:NextNumber(0, 1.6)); w:SetAttribute("r", rng:NextNumber(0, 6))
  end
  sh3.WorldPivot = CFrame.new(); sh3.Parent = P
  local sp2 = Instance.new("Model"); sp2.Name = "EDSplit"
  local zz = 0.0
  for i = 1, 40 do
    local x0 = -8 - (i - 1) * 2.2; local z1 = zz + rng:NextNumber(-0.9, 0.9)
    local sg = mk(sp2, "Gap", V(1.4 * (1 - i / 55), 0.06, 2.4), Color3.fromRGB(8, 7, 6), Enum.Material.Slate)
    sg:SetAttribute("a", Vector2.new(x0, zz)); sg:SetAttribute("b", Vector2.new(x0 - 2.2, z1)); sg:SetAttribute("k", i / 40); zz = z1
  end
  sp2.WorldPivot = CFrame.new(); sp2.Parent = P
  P:SetAttribute("ED_V", ED_V)
end

-- the sprinkler: the head sweeps 100 deg each way; drops fly along a parabola from it, phased so the arc is always full
local function sprinkler(x, z, T)
  local s = P.EDSprinkler; used[s] = true
  local g = ground(x, z, 4)
  s:PivotTo(CFrame.new(x, g, z))
  local sweep = rad(-100 + 200 * (0.5 + 0.5 * math.sin(T * 1.4)))
  for k, d in s:GetChildren() do
    if d.Name == "Drop" then
      local f = ((k / 28) + T * 1.6) % 1
      local dir = V(math.sin(sweep), 0, math.cos(sweep))
      local p = V(x, g + 0.6, z) + dir * (6.5 * f) + V(0, 3.2 * f - 3.6 * f * f, 0)
      local p2 = V(x, g + 0.6, z) + dir * (6.5 * (f + 0.02)) + V(0, 3.2 * (f + 0.02) - 3.6 * (f + 0.02) ^ 2, 0)
      d.CFrame = CFrame.lookAt(p, p2); d.Transparency = (f > 0.92) and 1 or 0.35
    end
  end
end

-- the town walks with heads bowed (every street shot): continuous in global time T, so shots cut into the same walk
local WALKERS = {   -- { who, key, x at T=0, z, dir (+1 = toward the school), speed }
  { "A1", "W1", -10.8, 13.7, 1, 2.6 }, { "S1", "W2", -40, 13.0, 1, 2.9 }, { "A2", "W3", 60, -12.4, -1, 2.7 },
  { "A3", "W4", -60, -13.6, 1, 2.8 }, { "S3", "W5", -19.5, 13.7, 1, 2.5 },
}
-- the town crowd for s58 and the ending (WALKERS have walked hundreds of studs off by then: the reviewer saw an empty street)
local TOWN = { { "A1", "W1", -2, 5.5, -1 }, { "S1", "W2", 6, 9.0, -1 }, { "A2", "W3", 4, -4.5, -1 }, { "A3", "W4", 13, -1.5, -1 },
  { "S3", "W5", 16, 8, -1 }, { "S5", "W6", 20, 4, -1 }, { "S7", "W7", 24, -7, -1 }, { "S9", "W8", 9, -2.5, -1 } }   -- beyond Eli: small in the wides   -- crossing the road
local function town(T, t0)   -- walks from its spots from t0 on; T == t0 holds them mid-step
  local list = {}
  for i, w in TOWN do
    local x = w[3] + w[5] * 2.7 * (T - t0)
    local r = actor(w[1], w[2]); put(r, O.X + x, 4, w[4], O.X + x + 20 * w[5], w[4]); clip(r, "walk_in_place", T + i * 0.37); eyesDown(r)
    list[#list + 1] = r
  end
  return list
end
local function walkers(T, skip)
  local list = {}
  for _, w in WALKERS do
    if not (skip and skip[w[2]]) then
      local x = w[3] + w[5] * w[6] * T
      local r = actor(w[1], w[2]); put(r, O.X + x, 4, w[4], O.X + x + 20 * w[5], w[4]); clip(r, "walk_in_place", T * w[6] / 2.8); eyesDown(r)
      list[#list + 1] = r
    end
  end
  return list
end

-- the market: Eli faces the open west end of the second crate stand (x -17.5, z 17.3-19.9) from 1.9 studs, palm held out
-- in front of him under it (a portrait waist frame is ~2 studs wide: a hand out to the side never fits; Old Souls 056 holds
-- the prop up in front of the face); the lens is 3/4 from the road side; the orange man works past the far end of the stand
local MAN = { x = -12.4, z = 16.3 }
local ELI = { x = -19.4, z = 18.6 }
-- where the right palm is, after solve (orange in it)
local function palm(r, side) local s = r:GetScale(); return (r[(side == "L" and "Left" or "Right") .. " Arm"].CFrame * CFrame.new(0, -1.0 * s, -0.15 * s)).Position + V(0, 0.32, 0) end

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn, mood, tag) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn, mood = mood or "street", tag = tag } end
-- by row name: sh("s10", "establishing", "class", fn); tag = the REC_SETGRADE entry (default: the mood)
local function sh(n, title, mood, fn, tag) local k = IDX[n]; assert(k, n); shot(k, n .. " " .. title, fn, mood, tag) end

-- s1 I caught the orange: frame 0 = the event. Eli bored, palm already under the crate lip; an orange tips over and drops in
shot(1, "s1 orange caught", function(t, u, d, T)
  local e = actor("Eli"); put(e, O.X + ELI.x, 4, ELI.z, O.X + ELI.x + 20, ELI.z); clip(e, "breathing_idle", T)
  pose(e, { LA = { 78, 0 }, HU = -2, HT = 30 }); face(e, "Eli")   -- LEFT palm (the road side, nearest the lens: the right was behind the crate) under the crate's end; eyes off to the road
  local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x, 30); clip(m, "breathing_idle", T)
  pose(m, { RA = { 78 + 14 * math.sin(T * 5), 6 }, LA = { 70, 10 }, BF = 10, HU = -14 }); face(m, "OrangeMan")   -- stacking fruit
  local ws = walkers(T)
  local o = P.EDOrange; used[o] = true
  after(function()
    local h = palm(e, "L")
    local top, lip = V(O.X - 16.4, 3.75, 17.9), V(O.X - 17.45, 3.6, 17.7)   -- off the open end, no lip there
    local p
    if u < 0.3 then p = top:Lerp(lip, ease(u / 0.3))
    else local k = clamp((u - 0.3) / 0.3); p = lip:Lerp(h, k) + V(0, 0.5 * math.sin(k * math.pi) * (1 - k), 0) end
    o.CFrame = CFrame.new(p) * CFrame.Angles(u * 6, u * 3, 0)
  end)
  local avoid = { m }; for _, w in ws do avoid[#avoid + 1] = w end
  return OSCam.push("s1", { sub = e, size = "waist", yaw = 40, dist = 7, aim = 3.9, push = 0.18, avoid = avoid }, u, d, T)
end)
-- s2 before the man even dropped it: he turns from the crate, hand still reaching; the orange is already in Eli's hand;
-- Eli tosses it back to him without looking
shot(2, "s2 tossed back", function(t, u, d, T)
  local e = actor("Eli"); put(e, O.X + ELI.x, 4, ELI.z, O.X + ELI.x + 20, ELI.z); clip(e, "breathing_idle", T)
  local toss = ease((u - 0.5) / 0.25)
  pose(e, { LA = { 78 + 30 * toss, 0 }, HU = -2, HT = 30 }); face(e, "Eli")   -- an underhand flick toward the man, eyes still away
  local turn = ease(u / 0.35)
  local m = actor("OrangeMan"); local yaw = rad(180 + 90 * turn)   -- from facing the street (-Z), wiping his hands, to facing Eli (-X)
  put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x + 20 * math.sin(yaw), MAN.z + 20 * math.cos(yaw)); clip(m, "breathing_idle", T)
  local catch = ease((u - 0.72) / 0.18)
  pose(m, { RA = { 70 + 15 * turn - 10 * catch, -10 }, LA = { 30 * (1 - turn), 0 }, BF = 4, HU = -6 + 8 * turn, BT = -6 * (1 - catch) }); face(m, "OrangeMan")
  local ws = walkers(T, { W5 = true })   -- W5 crossed the lens in front of the man (v1b)
  local o = P.EDOrange; used[o] = true
  after(function()
    local a, b = palm(e, "L"), palm(m)
    local k = clamp((u - 0.55) / 0.3)
    local p = (k <= 0) and a or a:Lerp(b, k) + V(0, 1.2 * math.sin(k * math.pi), 0)
    o.CFrame = CFrame.new(p) * CFrame.Angles(u * 5, u * 2, 0)
  end)
  local avoid = { e }; for _, w in ws do avoid[#avoid + 1] = w end
  return OSCam.push("s2", { sub = m, size = "full", yaw = 40, aim = 4.45, push = 0.12, avoid = avoid, fg = "Crate" }, u, d, T)
end)
-- s3 That was forty-one times on the same Tuesday: the morning block from across the road; Eli walks on to school past
-- the news box (TUESDAY); every walker eyes down
local function block(T)
  local t = T - CUTS[3]
  local x = -8.3 + 2.8 * t   -- in frame from frame 0 (probe: x -8.3 lands ~90% across), W1 ahead + W5 behind him, same way (crossing walkers clipped through him)
  local e = actor("Eli"); put(e, O.X + x, 4, 14.4, O.X + x + 20, 14.4); clip(e, "walk_in_place", t); head(e, 6, 0); face(e, "Eli")
  local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x, 30); clip(m, "breathing_idle", T)
  pose(m, { RA = { 78 + 14 * math.sin(T * 5), 6 }, LA = { 70, 10 }, BF = 10, HU = -14 })
  local ws = walkers(T)
  local np = P.EDTuesday; used[np] = true; np.CFrame = CFrame.new(O.X - 5.6, 2.55, 10.66)   -- front page faces the road (-z), on the NewsBox's road face (z 10.7): turned 180 it sat inside the solid box
  local avoid = { m }; for _, w in ws do avoid[#avoid + 1] = w end
  return e, avoid, function(tt) return V(O.X - 8.3 + 2.8 * tt, 4, 14.4) end
end
shot(3, "s3 the block", function(t, u, d, T)
  local e, avoid = block(T)
  avoid[#avoid + 1] = e   -- across the road looking north (yaw 180): the market, the TUESDAY box and the block; nobody in front of the lens
  return OSCam.wide("s3", { center = V(O.X - 4, 0.5, 14), yaw = 180, dist = 29, lens = 3.4, fov = 40, aim = 3.35, push = 0.05, pan = 0.12, avoid = avoid }, u, d, T)
end)
-- s3b on the same Tuesday: insert (cookbook 013) on the TUESDAY front page in the news box; it faces the sidewalk (+z),
-- the lens on the road side, low, pushing in
shot(4, "s3b Tuesday box", function(t, u, d, T)
  local e, avoid = block(T); avoid[#avoid + 1] = e
  local pp = V(O.X - 5.6, 1.05, 10.66)   -- push aims at sub + 1.5 (close size): the paper centre, y 2.55
  return OSCam.push("s3b", { sub = CFrame.lookAt(pp, pp - V(0, 0, 1)), size = "close", yaw = -12, dist = 4.0, fov = 40, push = 0.22, avoid = avoid }, u, d, T)   -- from the road; Eli walks on behind the box
end)

-- the porch, along its depth: Mom by the door (the DoorTrim slab, z 29.85-30.07, x -107..-103 is a solid panel in front
-- of the real door: nobody can walk through it, so Eli starts on the mat, already out) and faces the street; Eli steps to
-- the top of the steps and turns back to her, so every lens on him sits in the step opening (z ~24, x -103..-107)
local MOM = { x = -106.1, z = 28.9 }
local ELIP = { x = -105.0, z = 26.6 }
local function porch(T, o)
  o = o or {}
  local e = actor("Eli")
  if o.step then
    local k = ease(o.step); local turn = ease((o.step - 0.75) / 0.25)
    local x, z = -103.9 + (ELIP.x + 103.9) * k, 28.5 + (ELIP.z - 28.5) * k
    local tx, tz = x + (MOM.x - x) * turn, (z - 20) + (MOM.z - (z - 20)) * turn   -- walks to the street, then turns to Mom
    put(e, O.X + x, 4, z, O.X + tx, tz); clip(e, k < 1 and "walk_in_place" or "breathing_idle", T)
  else put(e, O.X + ELIP.x, 4, ELIP.z, O.X + MOM.x, MOM.z); clip(e, "breathing_idle", T) end
  local m = actor("Mom"); put(m, O.X + MOM.x, 4, MOM.z, O.X + ELIP.x, ELIP.z); clip(m, "breathing_idle", T + 1)
  sprinkler(O.X - 99.5, 20.0, T)
  local nb = actor("A2", "Neighbour"); put(nb, O.X - 88, 4, 23, O.X - 84, 23); clip(nb, "breathing_idle", T + 3)   -- waters the roses next door, eyes down
  pose(nb, { RA = { 55 + 6 * math.sin(T * 2.1), 4 }, BF = 8, HU = -20 })
  return e, m, nb
end
-- s5 Every morning, Mom fixes my collar: Eli steps out onto the porch and turns back to Mom; she bends and straightens his
-- hoodie collar with both hands; the sprinkler sweeps the lawn
shot(5, "s5 collar", function(t, u, d, T)
  local e, m, nb = porch(T, { step = u / 0.45 })
  local k = ease((u - 0.45) / 0.3)
  pose(m, { RA = { 20 + 56 * k, -14 * k }, LA = { 20 + 56 * k, -14 * k }, BF = 14 * k,   -- 92 deg crossed her chin from the lens (v1f)
  HU = -10 * k + 3 * math.sin(T * 3) * k })
  face(m, "Mom", "happy"); face(e, "Eli")
  return OSCam.push("s5", { sub = m, size = "full", yaw = 38, dist = 11, aim = 4.45, push = 0.12, avoid = { e, nb }, fg = "Bush" }, u, d, T)
end)
-- s7 and says the same thing: she smiles, about to say it, hands still on his collar
shot(6, "s7 Mom smiles", function(t, u, d, T)
  local e, m, nb = porch(T)
  pose(m, { RA = { 80 + 10 * math.sin(T * 5), -14 + 6 * math.sin(T * 3) }, LA = { 30 + 10 * math.sin(T * 1.7), 4 }, BF = 5, BT = 4 * math.sin(T * 1.1), HU = -6 + 4 * math.sin(T * 2), HT = 12 * math.sin(T * 1.2) })   -- smoothing the collar, head tilting: s7 measured near-static   -- nearly upright: a bent head filmed from above showed only floor
  pose(e, { HU = 6 + 2 * math.sin(T * 1.6) }); face(m, "Mom", "happy"); face(e, "Eli")
  -- over Eli's left shoulder (s8 takes the right): her hands land on his collar in frame, not on an empty lens
  return OSCam.ots("s7", { speaker = m, listener = e, side = -1, fov = 50, back = 3.6, off = 3.0, push = 0.18, avoid = { nb } }, u, d, T)   -- wider (zaiyh 2026-12-20): her hands and body act in view
end)
-- s8 Eyes down, Eli, the sun's bright today: over Eli's shoulder; she says it warmly, glances once at the sky and back,
-- tips his chin down with one finger; he turns to go
local function momLine(T)
  local u = (T - CUTS[7]) / (CUTS[9] - CUTS[7])   -- one action over both angles
  local e, m, nb = porch(T)
  local look = math.sin(clamp((u - 0.3) / 0.25) * math.pi)   -- up to the sky and back
  local tip = ease((u - 0.6) / 0.15) * (1 - ease((u - 0.82) / 0.1))
  local go = ease((u - 0.84) / 0.16)   -- Eli turns to go (the plan's last beat)
  pose(m, { RA = { 28 + 82 * tip, -10 }, LA = { 22 + 8 * math.sin(T * 2), 0 }, BF = 5, BT = 3 * math.sin(T * 1.3), HU = -8 + 34 * look, HT = 18 * look + 6 * go })
  pose(e, { HU = 6 - 20 * tip, HT = -40 * go, BT = -20 * go })   -- arms down: an OTS listener's arms must not cross the face line
  talk(m, "Mom", "happy", T - CUTS[7]); face(e, "Eli")
  return e, m, nb
end
-- s8 Eyes down, Eli: over Eli's shoulder, wider (her body in view); she says it warmly and glances at the sky
shot(7, "s8 Eyes down", function(t, u, d, T)
  local e, m, nb = momLine(T)
  return OSCam.ots("s8", { speaker = m, listener = e, side = 1, fov = 50, back = 3.6, off = 3.0, push = 0.28, slide = 0.6, avoid = { nb } }, u, d, T)   -- push 0.28: measured near-static at 0.12 (v1e)
end)
-- s8b the sun's bright today: side-on two-shot from the lawn, so the chin tip reads (from behind Eli her arm hid her
-- face) and Eli turns to go
shot(8, "s8b chin tip", function(t, u, d, T)
  local e, m, nb = momLine(T)   -- 3/4 front of Mom from her left, s5's side: her face and the tipping finger both read
  return OSCam.push("s8b", { sub = m, size = "full", yaw = 50, lens = 4.8, aim = 4.45, push = 0.14, avoid = { e, nb }, fg = "Bush" }, u, d, T)
end)


---------------------------------------------------------------- CLASSROOM (SetClassUS, 35000): s10-s19, s28-s37, s47-s57
-- the class faces -Z: board z -17.9 (x -11..11), Kemp's spot (2.5, -14.5), her desk (-14, -13.4) with the mug, rows of
-- desks at z -7, -1.5, 4, 9.5 (seat 1.95 behind each), cols x -14.5 -9.5 -4.5 2.5 7.5 12.5; Eli's window seat (-15.5),
-- the empty desk (-9.5, row 3), Nate (-4.5, row 3); windows at x -22.5; clock (0, 12.4, -17.9) shows 9:14
local CO = V(35000, 0, 0)
local COLS, ROWS = { -14.5, -9.5, -4.5, 2.5, 7.5, 12.5 }, { -7, -1.5, 4, 9.5 }
local KIDS = { S1 = { 1, 2 }, S3 = { 1, 5 }, S6 = { 1, 4 }, S4 = { 2, 1 }, S10 = { 2, 3 }, S5 = { 2, 4 }, S8 = { 2, 6 },
  S7 = { 3, 4 }, S9 = { 4, 2 }, S2 = { 4, 4 } }   -- S2 back row behind S5 (the paper plane, s16-s17)
local function seatOf(k) local d = KIDS[k]; return V(CO.X + COLS[d[2]], 1.9, ROWS[d[1]] + 1.95) end
-- everyone writes, heads bowed; ph per kid so nobody moves in step; skip = kids a shot poses itself
local function classKids(T, skip, look, k01)
  local list = {}
  for k in KIDS do
    if not (skip and skip[k]) then
      local p = seatOf(k); local r = actor(k, "C" .. k); sit(r, p.X, p.Y, p.Z, p.X, -40, T + hash(k) * 3)
      local ph = hash(k) * 10
      local Pz = { RA = { 38 + 4 * math.sin(T * 7 + ph), -8 }, LA = { 30, 6 }, BF = 14, HU = -22 + 3 * math.sin(T * 1.3 + ph), HT = 6 * math.sin(T * 0.7 + ph) }
      if look then   -- every head turns to the same point together, eyes up, then holds dead still (only breathing)
        local a = math.deg(math.atan2(-(look.X - p.X), -(look.Z - p.Z))); local q = k01 or 1
        local ht = math.clamp(a, -70, 70); local bt = math.clamp(a - ht, -40, 40)
        Pz = { RA = { 34, -8 }, LA = { 28, 6 }, BF = 14 * (1 - q), BT = bt * q, HU = -22 * (1 - q) + 4 * q, HT = Pz.HT * (1 - q) + ht * q }
      end
      pose(r, Pz)
      list[#list + 1] = r
    end
  end
  return list
end
local function eliDesk(T, o)
  o = o or {}
  local es = workspace.SetClassUS:GetAttribute("EliSeat")
  local e = actor("Eli"); sit(e, es.X, es.Y, es.Z, es.X, -40, T); face(e, "Eli", o.emo or "worried2")
  return e
end
local function nateDesk(T, o)
  local ns = workspace.SetClassUS:GetAttribute("NateSeat")
  local n = actor("Nate"); sit(n, ns.X, ns.Y, ns.Z, ns.X, -40, T + 0.6)
  pose(n, { RA = { 50 + 6 * math.sin(T * 5), -6 }, LA = { 40, 4 }, BF = 12, HU = -20 })   -- doodling, eyes down
  face(n, "Nate", (o and o.emo) or "happy")
  return n
end
-- a hand-placed move (dense rooms, where the solver lands behind desks and heads): lens p -> aim l in set coords (base B),
-- pushed o.push of the way in, panned o.pan studs sideways, Old Souls handheld; logged like OSCam so the checks see it
-- shot_mix 2026-12-20: these hand cameras framed closer than the paper size; k = measured / target height share.
-- Up to 1.4x comes from the lens, the rest from pulling the camera back along its line (keeps the lens tight like Old Souls).
local WIDEN = { s10 = 1.95, s17 = 1.31, s18 = 1.52, s19 = 1.6, s20 = 1.62, s29 = 1.3, s95 = 1.4, s31 = 2.0, s37 = 1.88, s47 = 1.38, s49 = 2.96, s49b = 1.27,
  s55 = 1.16, s59 = 1.51, s62 = 1.58, s64 = 2.39, s69 = 1.6, s70 = 1.57, s77 = 1.48, }
local LCAP = { s95 = 1.4, s10 = 1.95, s37 = 1.88, s49 = 2.0, s59 = 1.51, s19 = 1.6, s31 = 2.0 }   -- pulling back put these lenses in a wall / a kid: more lens instead
-- video_check 2026-12-20: these measured near-static (motion 63% of Old Souls): a sideways truck of MOVE studs (lens and aim together)
local MOVE = { s13 = 1.6, s23 = 1.6, s29 = 1.6, s32 = 1.6, s34 = 1.6, s37 = 2.4, s38 = 1.6, s47 = 2.0, s80 = 3.0,
  s86 = 4.0, s87 = -4.0, s88 = 4.0, s89 = 4.0, s91 = 1.0, s92 = 3.0, s93 = 4.0, s95 = 3.0, s96 = 3.0, s97 = 4.0 }
local function fix(key, B, p, l, o, u, d, T)
  o = o or {}; local P0, L0 = B + V(unpack(p)), B + V(unpack(l))
  local k = WIDEN[key]
  if k then
    local kf = math.min(k, LCAP[key] or 1.4); o = table.clone(o)
    o.fov = math.deg(2 * math.atan(math.tan(math.rad(o.fov or 40) / 2) * kf)); P0 = L0 + (P0 - L0) * (k / kf)
  end
  local right = (L0 - P0):Cross(Vector3.yAxis).Unit * (o.pan or 0.3) * 0.5
  local mv = { p0 = P0, p1 = P0:Lerp(L0, o.push or 0.12), l0 = L0 - right, l1 = L0 + right - V(0, o.tilt or 0, 0), fov = o.fov or 40 }
  if MOVE[key] then local r = (L0 - P0):Cross(Vector3.yAxis).Unit * MOVE[key] * 0.5
    mv.p0 -= r; mv.p1 += r; mv.l0 -= r; mv.l1 += r end
  OSCam.LOG[key] = "fixed"
  local cf = o.free and CFrame.lookAt(mv.p0:Lerp(mv.p1, OSCam.ease(u)), mv.l0:Lerp(mv.l1, OSCam.ease(u))) or OSCam.at(mv, u)   -- o.free: a look-up shot past the level-camera pitch limit
  return OSCam.handheld(cf, T, o.hand or 0.3), mv.fov, (L0 - P0).Magnitude
end
local function kemp(T, x, z, tx, tz) local k = actor("Kemp"); put(k, CO.X + x, 4, z, CO.X + tx, tz); clip(k, "breathing_idle", T); return k end
local function avoidAll(...) local l = {}; for _, x in { ... } do if typeof(x) == "table" then for _, r in x do l[#l + 1] = r end else l[#l + 1] = x end end; return l end
local function clockAt(minute, second, hour)   -- the wall clock's hands (set parts, posed every class frame)
  local c = CFrame.new(CO + V(0, 12.4, -17.62)); local hs = {}
  for _, h in workspace.SetClassUS.Front:GetChildren() do if h.Name == "Hand" then hs[#hs + 1] = h end end
  table.sort(hs, function(a, b) return a.Size.X > b.Size.X end)   -- hour (widest), minute, second
  local ang = { -((hour or 9) * 30 + minute * 0.5), -(minute * 6), -(second * 6) }
  for k, h in hs do h.CFrame = c * CFrame.Angles(0, 0, rad(ang[k])) * CFrame.new(0, h.Size.Y / 2 - 0.06, 0.02 * k) end
end

-- s10 At school, Mrs. Kemp: establishing from low behind the back row, heads down writing, Kemp chalking the sun
sh("s10", "class wide", "class", function(t, u, d, T)
  clockAt(13, 20 + T); local ks = classKids(T); local e = eliDesk(T); local n = nateDesk(T)
  local k = kemp(T, 2.5, -15.2, 2.5, -40); pose(k, { RA = { 140 + 12 * math.sin(T * 6), 10 }, HU = 8, HT = 10 * math.sin(T * 2) }); face(k, "Kemp", "happy")
  return fix("s10", CO, { 13.5, 5.4, 15.2 }, { -3, 4.0, -12 }, { fov = 44, push = 0.08, pan = 1.2 }, u, d, T)
end)
-- s11 teaches the same sun lesson: she taps the chalk sun, turns to the class smiling, talking
sh("s11", "Kemp turns", "class", function(t, u, d, T)
  clockAt(13, 20 + T); local ks = classKids(T)
  local turn = ease((u - 0.12) / 0.3); local yaw = rad(180 * turn)
  local k = actor("Kemp"); put(k, CO.X + 2.5, 4, -15.2, CO.X + 2.5 + 20 * math.sin(yaw), -15.2 - 20 * math.cos(yaw)); clip(k, "talking_general", T)
  local tap = 1 - turn
  pose(k, { RA = { 70 + 70 * tap + 8 * math.sin(T * 9) * tap, 8 }, HU = 6 * tap }); talk(k, "Kemp", "happy", T)
  return fix("s11", CO, { 5.0, 5.0, -6.6 }, { 2.5, 4.4, -15.2 }, { fov = 38, push = 0.18 }, u, d, T)
end)
-- s12 It's ninety-three million miles away: the chalk underlines 93,000,000 MILES AWAY, her face at the frame top
sh("s12", "board insert", "class", function(t, u, d, T)
  clockAt(13, 20 + T)
  local k = actor("Kemp"); put(k, CO.X + 0.6, 4, -16.0, CO.X + 0.6, -40); clip(k, "talking_general", T)
  local sweep = ease(u / 0.8)
  pose(k, { RA = { 108 + 4 * math.sin(T * 3), -30 + 60 * sweep }, HU = -4, HT = -12 }); talk(k, "Kemp", "happy", T)
  local bc = CO + V(2.2, 3.9, -17.8)   -- the line's middle (board x 2.2, y 6.9) at HRP height for push (aim = sub + 1.5)
  return fix("s12", CO, { 6.2, 6.4, -11.6 }, { 1.2, 7.0, -17.8 }, { fov = 44, push = 0.2 }, u, d, T)
end)
-- s13 and it keeps us safe: Kemp faces the class, hands together; kids keep eyes down
sh("s13", "keeps us safe", "class", function(t, u, d, T)
  clockAt(13, 20 + T); local ks = classKids(T); local e = eliDesk(T); local n = nateDesk(T)
  local k = kemp(T, -1, -14.2, -1, 20); clip(k, "talking_general", T)
  pose(k, { RA = { 16 + 3 * math.sin(T * 2), -9 }, LA = { 16 + 3 * math.sin(T * 2), -9 }, BT = 6 * math.sin(T * 1.2), HU = 4, HT = 14 * math.sin(T * 0.9) }); talk(k, "Kemp", "happy", T)
  return fix("s13", CO, { -1.2, 5.1, 2.5 }, { -1, 3.9, -14.2 }, { fov = 38, push = 0.14 }, u, d, T)
end)
-- s14 At nine fourteen: the wall clock, the minute hand clicks onto 9:14, the second hand sweeps
sh("s14", "clock", "class", function(t, u, d, T)
  clockAt(u < 0.55 and 13 or 14, 52 + 8 * u / 0.55)
  local cc = CO + V(0, 10.9, -17.9)
  return fix("s14", CO, { 0.6, 11.2, -13.6 }, { 0, 12.4, -17.9 }, { fov = 40, push = 0.12, hand = 0.2 }, u, d, T)
end)
-- s15 she spills her coffee: her elbow knocks the mug at her desk, coffee floods the papers, she gasps
sh("s15", "coffee", "class", function(t, u, d, T)
  clockAt(14, 2 + T - CUTS[IDX.s15]); local ks = classKids(T)
  local k = kemp(T, -14, -15.0, -14, 0)
  local knock = ease(u / 0.3)
  pose(k, { RA = { 30 + 40 * knock, 40 - 30 * knock }, LA = { 30 + 40 * ease((u - 0.35) / 0.15), 10 }, BF = 10, HU = -16, BT = -8 * knock }); face(k, "Kemp", u > 0.3 and "shocked" or "happy")
  local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug; local m0 = mug:GetAttribute("Home") or mug:GetPivot(); mug:SetAttribute("Home", m0)
  local tip = ease((u - 0.2) / 0.2)
  mug:PivotTo(m0 * CFrame.new(0.15 * tip, 0, 0) * CFrame.Angles(0, 0, -rad(92) * tip))
  local pd = P.EDCoffee; used[pd] = true; local r = 0.2 + 1.3 * ease((u - 0.3) / 0.6)
  pd.Size = V(0.03, r * 2, r * 2); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.5)) * CFrame.Angles(0, 0, rad(90))
  return fix("s15", CO, { -7.6, 5.2, -8.4 }, { -14.6, 4.9, -14.4 }, { fov = 42, push = 0.15 }, u, d, T)
end)
-- s16 The same paper plane: a back-row kid launches it, arm follows through
local function plane(T)
  local a, b = CUTS[IDX.s16], CUTS[IDX.s17 + 1]
  local f = clamp((T - a - 0.45) / 1.05)   -- leaves his hand at 0.45 s, hits S5 1.05 s later
  local s2, s5 = seatOf("S2"), seatOf("S5")
  local p0, p1 = s2 + V(0.4, 3.4, -1.0), s5 + V(0, 4.6, 0.55)
  local p = p0:Lerp(p1, f) + V(0, 1.6 * math.sin(f * math.pi), 0)
  local pl = P.EDPlane; used[pl] = true
  if T - a < 0.45 then p = s2 + V(0.55, 3.6 + 0.3 * ((T - a) / 0.45), -0.6) end
  if f >= 1 then p = s5 + V(0.3, 2.1, 1.2) end   -- bounced off his head onto the desk behind
  pl.CFrame = CFrame.lookAt(p, p + (p1 - p0).Unit + V(0, 0.2 * math.cos(f * math.pi), 0)) * CFrame.Angles(0, 0, rad(10 * math.sin(T * 9)))
  return f
end
sh("s16", "plane thrown", "class", function(t, u, d, T)
  clockAt(14, 3 + T - CUTS[IDX.s15]); local ks = classKids(T, { S2 = true })
  local p = seatOf("S2"); local r = actor("S2", "CS2"); sit(r, p.X, p.Y, p.Z, p.X, -40, T)
  local th = ease(u / 0.45); local fol = ease((u - 0.45) / 0.3)
  pose(r, { RA = { 100 + 50 * th - 80 * fol, 10 }, BF = 6 + 10 * fol, HU = 6, BT = -10 + 16 * fol }); face(r, "S2")
  plane(T)
  return fix("s16", CO, { 6.6, 5.2, 15.6 }, { 0.5, 4.2, 5.5 }, { fov = 42, push = 0.12 }, u, d, T)
end)
-- s17 hits the same kid: the plane bonks the back of S5's head; he does not even turn
sh("s17", "plane hits", "class", function(t, u, d, T)
  clockAt(14, 4 + T - CUTS[IDX.s15]); local ks = classKids(T, { S5 = true })
  local p = seatOf("S5"); local r = actor("S5", "CS5"); sit(r, p.X, p.Y, p.Z - 0.35, p.X, -40, T)   -- -0.35: his shins sat in the basket
  local f = plane(T)
  local bonk = (f >= 1) and math.max(0, 1 - (T - (CUTS[IDX.s16] + 1.5)) / 0.25) or 0
  pose(r, { RA = { 38 + 4 * math.sin(T * 7), -8 }, LA = { 30, 6 }, BF = 14 + 8 * bonk, HU = -22 - 10 * bonk })
  return fix("s17", CO, { 5.0, 5.0, -7.6 }, { 2.4, 4.2, 0.7 }, { fov = 40, push = 0.14 }, u, d, T)
end)
-- s18 The desk next to mine is always empty: Eli glances at the empty desk beside him, turning his pencil
sh("s18", "empty desk", "class", function(t, u, d, T)
  clockAt(14, 6 + T - CUTS[IDX.s15]); local ks = classKids(T); local n = nateDesk(T)
  local e = eliDesk(T); local g = ease((u - 0.25) / 0.25) * (1 - ease((u - 0.8) / 0.2) * 0.5)
  pose(e, { RA = { 50 + 10 * math.sin(T * 4), -6 }, LA = { 38, 4 }, BF = 10, HU = -8, HT = -55 * g })
  return fix("s18", CO, { -11.6, 4.3, 0.2 }, { -14.6, 3.9, 6.0 }, { fov = 38, push = 0.15 }, u, d, T)
end)
-- s19 and nobody says why: the room from the front corner, one empty desk in a full class, nobody looks at it
sh("s19", "class front", "class", function(t, u, d, T)
  clockAt(14, 8 + T - CUTS[IDX.s15]); local ks = classKids(T); local e = eliDesk(T); local n = nateDesk(T)
  pose(e, { RA = { 50 + 6 * math.sin(T * 6), -6 }, BF = 12, HU = -20 })
  return fix("s19", CO, { 20.6, 5.4, -14.0 }, { -7, 3.4, 5 }, { fov = 44, push = 0.08, pan = 1.0 }, u, d, T)
end)

-- the catch (s28-s37): Eli at Kemp's desk front, the mug in his hands; the class turns to stare
local function tally(T, n)   -- Eli's page of tally marks (42 on day forty-two)
  local pg = P.EDTally; used[pg] = true
  pg.CFrame = CFrame.new(CO + V(-15.3, 3.235, 4.25)) * CFrame.Angles(-math.pi / 2, 0, 0)
  local g = pg.SurfaceGui.L; local full = math.floor(n / 5); local t = string.rep("<s>IIII</s> ", full) .. string.rep("I", n % 5)
  g.Text = t
end
local function catcher(T, o)   -- Eli standing at the front of Kemp's desk, mug in both hands
  local e = actor("Eli"); put(e, CO.X - 14.2, 4, -10.1, CO.X - 14.2, -40, { y = 0 }); clip(e, "breathing_idle", T)
  pose(e, { RA = { 62, -12 }, LA = { 62, -12 }, HU = (o and o.hu) or 4, HT = (o and o.ht) or 0 }); face(e, "Eli", (o and o.emo) or "worried2")
  if not (o and o.noMug) then
    local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug
    after(function() mug:PivotTo(Act.handsCF(e, 0.05) * CFrame.new(0, 0.05, -0.15)) end)
  end
  return e
end
local function kempDesk(T, emo) local k = kemp(T, -14, -15.0, -14, 0); face(k, "Kemp", emo or "happy"); return k end
sh("s28", "tally 42", "class", function(t, u, d, T)
  clockAt(14, 0 + T - CUTS[IDX.s28]); local e = eliDesk(T, { emo = "worried2" }); tally(T, 41 + (u > 0.55 and 1 or 0))
  pose(e, { RA = { 56 + 4 * math.sin(u * 30) * (u < 0.6 and 1 or 0), -10 }, LA = { 30, 4 }, BF = 16, HU = -26 })
  return fix("s28", CO, { -13.9, 4.3, 2.9 }, { -15.3, 3.3, 4.3 }, { fov = 40, push = 0.14, hand = 0.2 }, u, d, T)
end)
sh("s29", "the catch", "class", function(t, u, d, T)
  clockAt(14, 2 + T - CUTS[IDX.s29]); local ks = classKids(T, nil, nil)
  local k = kempDesk(T); local sw = ease(u / 0.3)
  pose(k, { RA = { 30 + 40 * sw, 40 - 30 * sw }, BF = 10, HU = -16, BT = -8 * sw })
  local e = catcher(T, { emo = "worried2", hu = -8 })
  for _, r in ks do if r.Name == "CS1" or r.Name == "CS6" or r.Name == "CS3" then pose(r, { RA = { 34, -8 }, LA = { 28, 6 }, BF = 4, HU = 2 * ease((u - 0.4) / 0.3) }) end end
  return fix("s29", CO, { -20.4, 5.0, -4.6 }, { -14.0, 4.3, -11.8 }, { fov = 42, push = 0.15 }, u, d, T)
end)
sh("s30", "Kemp froze", "class", function(t, u, d, T)
  clockAt(14, 4 + T - CUTS[IDX.s29]); local k = kempDesk(T, "shocked"); pose(k, { RA = { 46, 20 }, HU = -10 })
  local e = catcher(T)
  return OSCam.push("s30", { sub = k, size = "close", yaw = -18, push = 0.1, avoid = { e } }, u, d, T)
end)
sh("s31", "class stares", "class", function(t, u, d, T)
  clockAt(14, 5 + T - CUTS[IDX.s29]); local e = catcher(T)
  local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), ease(u / 0.22)); local n = nateDesk(T)
  local k = kempDesk(T, "shocked"); pose(k, { RA = { 46, 20 }, HU = -10 })
  return fix("s31", CO, { 20.0, 5.6, -14.5 }, { -4, 3.6, 4 }, { fov = 44, push = 0.06, pan = 0.6 }, u, d, T)
end)
sh("s32", "nobody blinked", "class", function(t, u, d, T)
  clockAt(14, 7 + T - CUTS[IDX.s29]); local e = catcher(T)
  local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), 1)
  return fix("s32", CO, { -11.6, 4.5, -9.2 }, { 4, 4.0, 0.45 }, { fov = 40, push = 0.1 }, u, d, T)
end)
sh("s33", "she smiled", "class", function(t, u, d, T)
  clockAt(14, 8 + T - CUTS[IDX.s29]); local k = kempDesk(T, u > 0.35 and "happy" or "shocked"); pose(k, { RA = { 30, 14 }, HU = -8 })
  local e = catcher(T)
  return OSCam.ots("s33", { speaker = k, listener = e, side = 1, fov = 44, back = 3.2, off = 2.4, push = 0.14 }, u, d, T)
end)
sh("s34", "poured out", "class", function(t, u, d, T)
  clockAt(14, 9 + T - CUTS[IDX.s29]); local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), 1)
  local k = kempDesk(T, "happy"); local take = ease(u / 0.35); local tip = ease((u - 0.45) / 0.35)
  pose(k, { RA = { 40 + 40 * take - 10 * tip, 10 }, BF = 6, HU = -14 })
  local e = catcher(T, { noMug = true, emo = "shocked2" }); pose(e, { RA = { 62 - 50 * take, -12 }, LA = { 62 - 50 * take, -12 }, HU = 2 })
  local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug
  after(function()
    local hand = (k["Right Arm"].CFrame * CFrame.new(0, -1.0, -0.1)).Position
    local held = (u < 0.3) and (Act.handsCF(e, 0.05) * CFrame.new(0, 0.05, -0.15)).Position or hand
    mug:PivotTo(CFrame.new(held) * CFrame.Angles(0, 0, -rad(110) * tip))
  end)
  local pd = P.EDCoffee; used[pd] = true; local r = 0.1 + 0.6 * ease((u - 0.6) / 0.4)
  pd.Size = V(0.03, r * 2, r * 2); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.6)) * CFrame.Angles(0, 0, rad(90))
  return fix("s34", CO, { -4.0, 5.2, -4.2 }, { -14.0, 4.3, -12.0 }, { fov = 42, push = 0.14 }, u, d, T)
end)
sh("s35", "splash", "class", function(t, u, d, T)
  local k = kempDesk(T, "happy"); pose(k, { RA = { 70, 10 }, BF = 6, HU = -14 })
  local mug = workspace.SetClassUS.TeacherDesk.CoffeeMug
  after(function() mug:PivotTo(CFrame.new(CO + V(-13.8, 4.6, -12.6)) * CFrame.Angles(0, 0, -rad(115))) end)
  local pd = P.EDCoffee; used[pd] = true; local r = 0.6 + 0.35 * ease(u)
  pd.Size = V(0.03, r * 2, r * 2); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.6)) * CFrame.Angles(0, 0, rad(90))
  local st = P.EDStream; used[st] = true; local h = 0.25 + 1.6 * ease(u)
  st.Size = V(0.08, h, 0.08); st.CFrame = CFrame.new(CO + V(-13.0, 3.45 - h / 2, -11.85))
  return fix("s35", CO, { -11.6, 4.6, -10.0 }, { -13.6, 3.5, -12.5 }, { fov = 40, push = 0.12, hand = 0.2 }, u, d, T)
end)
sh("s36", "try again", "class", function(t, u, d, T)
  local k = kempDesk(T); pose(k, { RA = { 22, 6 }, HU = -8, BF = 4 }); talk(k, "Kemp", "happy", T)
  local e = catcher(T, { noMug = true, emo = "shocked2" }); pose(e, { RA = { 10, -4 }, LA = { 10, -4 }, HU = 4 })
  local pd = P.EDCoffee; used[pd] = true; pd.Size = V(0.03, 1.9, 1.9); pd.CFrame = CFrame.new(CO + V(-13.7, 3.46, -12.6)) * CFrame.Angles(0, 0, rad(90))
  return fix("s36", CO, { -12.6, 5.4, -7.9 }, { -14.0, 5.5, -15.0 }, { fov = 40, push = 0.14 }, u, d, T)
end)
sh("s37", "they knew", "class", function(t, u, d, T)
  local e = catcher(T, { noMug = true, emo = "shocked2" }); pose(e, { RA = { 10, -4 }, LA = { 10, -4 }, HU = 4, HT = 20 })
  local ks = classKids(T, nil, CO + V(-14.2, 4.5, -10.1), 1); local n = nateDesk(T)
  local k = kempDesk(T); pose(k, { RA = { 18, 6 }, HU = -4 })
  return fix("s37", CO, { 15.5, 5.4, 14.0 }, { -12, 4.0, -11 }, { fov = 44, push = 0.06, pan = 0.6 }, u, d, T)
end)

-- the weird days (s47-s57): the class avoids Eli; the window's sun band never moves on his desk
local function band() local b = P.EDBand; used[b] = true; b.CFrame = CFrame.new(CO + V(-15.4, 3.245, 4.2)) * CFrame.Angles(0, rad(-28), 0) end
local AWAY = { D2_1 = V(0, 0, -2.6), D4_1 = V(0, 0, 2.6), D4_2 = V(2.4, 0, 1.6) }
local function slide(k)   -- the desks round Eli scrape away (k 0..1), their kids with them
  for n, dv in AWAY do movePiv(workspace.SetClassUS.Desks[n], function(h) return h + dv * k end) end
  local list = {}
  for _, w in { { "S4", "CS4", -14.5, 0.45, "D2_1" }, { "S2", "CG", -14.5, 11.45, "D4_1" }, { "S9", "CS9", -9.5, 11.45, "D4_2" } } do
    local o = AWAY[w[5]] * k; local r = actor(w[1], w[2]); local x, z = CO.X + w[3] + o.X, w[4] + o.Z
    sit(r, x, 1.9, z, x, -40, k * 3); pose(r, { RA = { 34, -8 }, LA = { 28, 6 }, BF = 16, HU = -26 }); list[#list + 1] = r
  end
  return list
end
local AWAYPT = CO + V(30, 4, 20)   -- the kids look away from Eli: the back-right corner
sh("s47", "walks in", "class", function(t, u, d, T)
  local x = 25.2 - 2.8 * t
  local e = actor("Eli"); put(e, CO.X + x, 4, -9.6, CO.X + x - 20, -8.6, { y = 0 }); clip(e, "walk_in_place", t); face(e, "Eli", "worried2")
  local ks = classKids(T, nil, AWAYPT, ease((u - 0.15) / 0.6)); local n = nateDesk(T)
  return fix("s47", CO, { 11.6, 5.0, 6.4 }, { 22, 4.2, -9.6 }, { fov = 44, push = 0.08, pan = 0.8 }, u, d, T)
end)
sh("s48", "teachers quiet", "class", function(t, u, d, T)
  local x = 24.6 - 2.9 * t
  local e = actor("Eli"); put(e, CO.X + x, 4, -9.7, CO.X + x - 20, -9.7, { y = 0 }); clip(e, "walk_in_place", t); face(e, "Eli", "worried2")
  local stop = ease((u - 0.3) / 0.2)
  local k = actor("Kemp"); put(k, CO.X + 19.6, 4, -12.6, CO.X + 19.6, 0, { y = 0 }); clip(k, stop < 0.5 and "talking_general" or "breathing_idle", T)
  local a = actor("A4", "Teacher"); put(a, CO.X + 19.6, 4, -6.6, CO.X + 19.6, -20, { y = 0 }); clip(a, stop < 0.5 and "talking_general" or "breathing_idle", T + 1)
  local look = math.deg(math.atan2(-(e.HumanoidRootPart.Position.X - (CO.X + 19.6)), 1)) * stop
  pose(k, { HT = -50 * stop, HU = -4 }); pose(a, { HT = 50 * stop, HU = -4 })
  face(k, "Kemp", stop > 0.5 and "shocked" or "happy_talk_1")
  return fix("s48", CO, { 13.4, 4.8, -15.4 }, { 20.6, 4.4, -9.6 }, { fov = 40, push = 0.1, pan = 1.6 }, u, d, T)
end)
sh("s49", "desks slide", "class", function(t, u, d, T)
  local e = eliDesk(T, { emo = "sad2" }); pose(e, { RA = { 30, -6 }, BF = 8, HU = -12 })
  local kk = slide(ease(u / 0.7)); local ks = classKids(T, { S4 = true, S9 = true })
  return fix("s49", CO, { -6.4, 2.5, 5.4 }, { -15, 2.3, 5.6 }, { fov = 44, push = 0.08 }, u, d, T)
end)
sh("s49b", "last foot", "class", function(t, u, d, T)
  local e = eliDesk(T, { emo = "sad2" }); pose(e, { RA = { 30, -6 }, BF = 8, HU = -16 })
  local kk = slide(0.8 + 0.2 * ease(u / 0.6)); local ks = classKids(T, { S4 = true, S9 = true })
  return fix("s49b", CO, { -8.6, 4.8, 2.6 }, { -15.2, 4.0, 7.6 }, { fov = 42, push = 0.12 }, u, d, T)
end)
local function alone(T) local kk = slide(1); local ks = classKids(T, { S4 = true, S9 = true }); return kk, ks end
sh("s50", "the shadow", "class", function(t, u, d, T)
  local kk, ks = alone(T); band(); local e = eliDesk(T, { emo = "worried2" }); pose(e, { RA = { 34, -6 }, BF = 8, HU = -6 - 18 * ease((u - 0.3) / 0.4) })
  return fix("s50", CO, { -12.2, 3.9, 1.4 }, { -15.5, 4.3, 6.4 }, { fov = 36, push = 0.15 }, u, d, T)
end)
sh("s51", "band on desk", "class", function(t, u, d, T)
  band(); local e = eliDesk(T, { emo = "worried2" }); pose(e, { RA = { 66, -16 }, LA = { 30, 4 }, BF = 14, HU = -24 })
  return fix("s51", CO, { -13.7, 4.1, 2.7 }, { -15.4, 3.3, 4.3 }, { fov = 40, push = 0.12, hand = 0.2 }, u, d, T)
end)
local function burst(T, hour, minute)   -- s52-s54: one frame, jump cuts, only the clock moves
  band(); clockAt(minute, (T * 30) % 60, hour)
  return fix("s52", CO, { -16.9, 4.9, 7.6 }, { -6.8, 2.0, -20 }, { fov = 52, push = 0.0, pan = 0.0, hand = 0.12, free = true }, 0, 1, T)
end
sh("s52", "morning", "class", function(t, u, d, T) local kk, ks = alone(T); return burst(T, 9, 14) end)
sh("s53", "lunch", "class", function(t, u, d, T) return burst(T, 12, 5) end)
sh("s54", "last bell", "class", function(t, u, d, T) return burst(T, 3, 0) end)
sh("s55", "never moved", "class", function(t, u, d, T)
  band(); slide(1); local e = eliDesk(T, { emo = "shocked2" }); pose(e, { RA = { 30, -4 }, LA = { 30, 4 }, BF = 10, HU = -20 })
  return fix("s55", CO, { -13.2, 3.6, 2.4 }, { -15.5, 4.6, 6.4 }, { fov = 36, push = 0.12 }, u, d, T)
end)
sh("s56", "forty-two days", "class", function(t, u, d, T)
  band(); tally(T, 42); local e = eliDesk(T, { emo = "shocked2" })
  pose(e, { RA = { 58 + 3 * math.sin(u * 20), -14 + 16 * u }, LA = { 30, 4 }, BF = 16, HU = -26 })
  return fix("s56", CO, { -13.9, 4.3, 2.9 }, { -15.3, 3.3, 4.3 }, { fov = 40, push = 0.14, hand = 0.2 }, u, d, T)
end)
sh("s57", "sun hasn't moved", "class", function(t, u, d, T)
  band(); slide(1); local e = eliDesk(T, { emo = "shocked2" }); pose(e, { RA = { 30, -4 }, BF = 0, HU = 12, HT = 62 })
  SUNOVR = (V(-22.5, 8.6, 2.6) - V(-12.6, 5.0, 9.4)).Unit; SUNDIST = 9.2; SUNSIZE = 1.9
  return fix("s57", CO, { -12.6, 5.0, 9.4 }, { -22.5, 8.6, 2.6 }, { fov = 44, push = 0.1, free = true }, u, d, T)
end)

---------------------------------------------------------------- CAFETERIA (SetCafeteria, 37000): s20-s25, s38-s46
-- the serving counter runs along x -19..-1 at z -16 (sneeze guard y 4, z -15.4); the lunch lady at (-15.7, -18.5) behind
-- the fish sticks; the line waits at z -12.6 facing -Z; EliTable (x -20..-6, z 16.5): Eli's stool z 14.1 (faces +Z),
-- Nate's z 18.9 (faces -Z), their trays on it (Eli's burnt stick on his left); diners at the other tables
local FA = V(37000, 0, 0)
local function lunchLady(T, emo, talking)
  local ll = actor("LunchLady"); put(ll, FA.X - 15.7, 4, -18.5, FA.X - 15.7, 0); clip(ll, "breathing_idle", T)
  if talking then talk(ll, "LunchLady", "worried", T) else face(ll, "LunchLady", emo or "worried2") end   -- only worried faces: her base face has fangs
  return ll
end
local function line(T, skip)   -- kids in line, trays in hand, shuffling a half step now and then
  local list = {}
  for i, w in { { "S1", -11.6 }, { "S2", -8.2 }, { "S3", -4.8 }, { "S6", -1.4 } } do
    if not (skip and skip[w[1]]) then
      local r = actor(w[1], "F" .. w[1]); local x = FA.X + w[2] + 0.35 * ease((math.sin(T * 0.8 + i) + 1) / 2)
      put(r, x, 4, -12.6, x, -40); Act.play(r, "carry", T + i, { ph = i }); eyesDown(r)
      list[#list + 1] = r
    end
  end
  return list
end
local DINERS = { { "S4", -13, 9, 0, -1 }, { "S5", -13, 9, 4.6, 1 }, { "S7", -13, 1.5, 0, -1 }, { "S8", 13, 9, 0, 1 },
  { "A1", 13, 1.5, 4.6, -1 }, { "A2", 13, 16.5, 0, -1 }, { "A3", -13, -6, -4.6, 1 }, { "S9", 13, -6, 2.3, 1 }, { "S10", -13, -6, 2.3, -1 } }
local function diners(T, skip)   -- seated either side of their tables, eating with heads down
  local list = {}
  for i, d in DINERS do
    if not (skip and skip[d[1]]) then
      local r = actor(d[1], "F" .. d[1]); local x, z = FA.X + d[2] + d[4], d[3] + 2.4 * d[5]
      sit(r, x, 1.9, z, x, d[3] + 40 * -d[5], T + i * 0.37)
      local ph = i * 1.7; local bite = math.max(0, math.sin(T * 2.2 + ph))
      pose(r, { RA = { 40 + 34 * bite, -10 }, LA = { 28, 4 }, BF = 12, HU = -18 + 8 * bite })
      list[#list + 1] = r
    end
  end
  return list
end
local function cafEli(T, o)
  local es = workspace.SetCafeteria:GetAttribute("EliSeat")
  local e = actor("Eli"); sit(e, es.X, es.Y, es.Z, es.X, 40, T); face(e, "Eli", (o and o.emo) or "worried2")
  return e
end
-- a bounce card: a soft light in front of a face that has a window behind it (Nate faces away from the windows)
local function fill(r, b)
  local f = P.EDFill; used[f] = true
  after(function() f.CFrame = r.Head.CFrame * CFrame.new(0, 0.3, -1.3); f.PointLight.Brightness = b or 1.1 end)
end
local function cafNate(T)
  local ns = workspace.SetCafeteria:GetAttribute("NateSeat")
  local n = actor("Nate"); sit(n, ns.X, ns.Y, ns.Z, ns.X, -40, T + 0.6); fill(n)
  return n
end

-- s20 Lunch is fish sticks: the hall from the middle aisle, the line shuffling under TODAY: FISH STICKS, tables full
sh("s20", "cafeteria wide", "cafeteria", function(t, u, d, T)
  local ll = lunchLady(T); pose(ll, { RA = { 60 + 20 * math.sin(T * 3), 10 }, BF = 8, HU = -10 })
  local ln = line(T); local dn = diners(T)
  local e = actor("Eli"); put(e, FA.X - 15.2, 4, -13.4, FA.X - 15.2, -40); Act.play(e, "carry", T); face(e, "Eli", "worried2")
  return fix("s20", FA, { -1.5, 5.4, 3.5 }, { -11, 5.6, -18 }, { fov = 44, push = 0.1, pan = 1.0 }, u, d, T)
end)
-- s21 and the one on the left is always: four fish sticks slapped onto Eli's tray with tongs, over the counter
sh("s21", "served", "cafeteria", function(t, u, d, T)
  local ll = lunchLady(T); local ln = line(T)
  local slap = ease((u - 0.2) / 0.25) - ease((u - 0.5) / 0.2)   -- reach over the glass, slap, back
  pose(ll, { RA = { 70 + 30 * slap, 4 }, BF = 10 + 12 * slap, HU = -14 })
  local e = actor("Eli"); put(e, FA.X - 15.7, 4, -13.6, FA.X - 15.7, -40); Act.play(e, "carry", T); face(e, "Eli", "worried2")
  after(function()
    local tr = P.EDTrayHeld; used[tr] = true; tr:PivotTo(Act.handsCF(e, 0.15) * CFrame.Angles(0, math.pi, 0))
    local on = u > 0.42
    for _, f in tr:GetChildren() do if f.Name:match("FishStick") then f.Transparency = on and 0 or 1 end end
    local tg = P.EDTongs; used[tg] = true
    local hand = (ll["Right Arm"].CFrame * CFrame.new(0, -1.05, -0.1)).Position
    tg.CFrame = CFrame.lookAt(hand, hand + (tr:GetPivot().Position - hand).Unit) * CFrame.new(0, 0, -0.6)
  end)
  return fix("s21", FA, { -11.2, 5.2, -9.6 }, { -16.2, 4.4, -17.0 }, { fov = 38, push = 0.16 }, u, d, T)
end)
-- s22 burnt.: the insert at tray height, the black stick on the left, Eli's spork pokes it
sh("s22", "burnt", "cafeteria", function(t, u, d, T)
  local e = cafEli(T, { emo = "sad2" }); pose(e, { RA = { 62, -6 }, BF = 14, HU = -26 })
  local sp = workspace.SetCafeteria.Tables.EliTable.EliTray.Spork
  local h0 = sp:GetAttribute("Home") or sp.CFrame; sp:SetAttribute("Home", h0)
  local poke = 0.5 + 0.5 * math.sin(u * math.pi * 4)
  local tip = FA + V(-12.31, 3.42 + 0.05 * poke, 15.45)
  sp.CFrame = CFrame.lookAt(tip + V(-0.25, 0.32, -0.42), tip) * CFrame.new(0, 0, -0.3)
  return fix("s22", FA, { -10.7, 3.95, 16.9 }, { -12.4, 3.45, 15.55 }, { fov = 40, push = 0.14, hand = 0.2 }, u, d, T)
end)
-- s23 And my best friend Nate: Nate drops into the seat opposite with his tray, grinning; side two-shot from the aisle
sh("s23", "Nate sits", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); pose(e, { RA = { 30, -4 }, BF = 8, HU = -10 })
  local ns = workspace.SetCafeteria:GetAttribute("NateSeat")
  local n = actor("Nate"); put(n, ns.X, 4, ns.Z + 0.9, ns.X, -40); Act.play(n, "sitDown", t, { seat = ns.Y, back = 0 })
  face(n, "Nate", "happy"); fill(n)
  return fix("s23", FA, { 5.5, 4.9, 16.5 }, { -13, 4.0, 16.5 }, { fov = 40, push = 0.12 }, u, d, T)
end)
-- s24 tells the same cow joke: Nate leans in, hands up, telling it; from Eli's side
sh("s24", "cow joke", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(n, { RA = { 78 + 10 * math.sin(T * 3), 26 }, LA = { 78 + 10 * math.sin(T * 3 + 1), 26 }, BF = 14, HU = 6, HT = 8 * math.sin(T * 1.5) })
  talk(n, "Nate", "happy", T)
  return fix("s24", FA, { -9.4, 4.6, 13.0 }, { -13, 4.3, 18.9 }, { fov = 36, push = 0.18 }, u, d, T)
end)
-- s25 and laughs before the punchline: over Eli's shoulder, Nate cracks up and slaps the table; Eli does not laugh
sh("s25", "Nate laughs", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local slap = math.abs(math.sin(u * math.pi * 3)) * ease((u - 0.3) / 0.1)
  pose(n, { RA = { 70 - 40 * slap, 10 }, LA = { 50, 20 }, BF = 18 + 6 * math.sin(T * 9), HU = 14 })
  talk(n, "Nate", "happy", T)
  return OSCam.ots("s25", { speaker = n, listener = e, side = 1, fov = 46, back = 3.2, off = 2.6, push = 0.15, avoid = dn }, u, d, T)
end)

-- the question (s38-s46): Eli grabs Nate's sleeve; the lunch lady comes down the aisle and whispers to Eli
sh("s38", "grabs Nate", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local g = ease(u / 0.3); pose(e, { RA = { 30 + 62 * g, -6 }, BF = 8 + 16 * g, HU = -4 })
  pose(n, { RA = { 60, 8 }, LA = { 30, 4 }, BF = 10, HU = -8 + 12 * g }); face(n, "Nate", g > 0.5 and "worried2" or "happy")
  return fix("s38", FA, { 5.0, 4.7, 16.5 }, { -13, 3.4, 16.5 }, { fov = 44, push = 0.12 }, u, d, T)
end)
sh("s39", "why", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(e, { RA = { 92, -6 }, BF = 22, HU = 2 }); talk(e, "Eli", "worried", T); face(n, "Nate", "worried2")
  return OSCam.ots("s39", { speaker = e, listener = n, side = 1, fov = 46, back = 3.2, off = 2.6, push = 0.15, avoid = dn }, u, d, T)
end)
sh("s40", "floor", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(n, { RA = { 30, 4 }, LA = { 30, 4 }, BF = 10, HU = -30 * ease(u / 0.4) }); face(n, "Nate", "worried2")
  return fix("s40", FA, { -9.4, 4.6, 13.0 }, { -13, 4.2, 18.9 }, { fov = 36, push = 0.14 }, u, d, T)
end)
sh("s41", "please", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T)
  pose(n, { RA = { 46, 14 + 6 * math.sin(T * 6) }, LA = { 46, 14 + 6 * math.sin(T * 6 + 2) }, BF = 12, HU = 10 }); talk(n, "Nate", "worried", T)
  return fix("s41", FA, { -9.6, 3.9, 13.0 }, { -13, 4.5, 18.9 }, { fov = 36, push = 0.16 }, u, d, T)
end)
sh("s42", "like yesterday", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  pose(n, { RA = { 40, 10 }, LA = { 40, 10 }, BF = 26, HU = 8 }); talk(n, "Nate", "worried", T)
  return OSCam.ots("s42", { speaker = n, listener = e, side = -1, fov = 46, back = 3.2, off = 2.6, push = 0.15, avoid = dn }, u, d, T)
end)
local function ladyWalk(T)   -- down the aisle toward their table, wiping her hands
  local t0 = CUTS[IDX.s43]; local k = clamp((T - t0) / (CUTS[IDX.s44] - t0))
  local p = V(FA.X - 2.6, 0, 7.6):Lerp(V(FA.X - 4.2, 0, 10.6), k)
  local ll = actor("LunchLady"); put(ll, p.X, 4, p.Z, p.X - 1.6, p.Z + 3); clip(ll, "walk_in_place", T - t0)
  pose(ll, { RA = { 34, -24 + 6 * math.sin(T * 8) }, LA = { 34, -24 } }); face(ll, "LunchLady", "worried2")
  return ll
end
sh("s43", "lunch lady comes", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T); local n = cafNate(T); local ll = ladyWalk(T)
  for _, r in dn do pose(r, { RA = { 30, -6 }, LA = { 28, 4 }, BF = 18, HU = -30 }) end
  return fix("s43", FA, { -3.2, 3.8, 20.2 }, { -3.4, 4.2, 6 }, { fov = 42, push = 0.1 }, u, d, T)
end)
local function ladyBend(T, k01)
  local ll = actor("LunchLady"); put(ll, FA.X - 11.0, 4, 13.3, FA.X - 13, 14.1); clip(ll, "breathing_idle", T)
  pose(ll, { RA = { 24, -6 }, LA = { 30, -6 }, BF = 30 * (k01 or 1), HU = 10 * (k01 or 1) }); face(ll, "LunchLady", "worried2")
  return ll
end
sh("s44", "leans in", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local ll = ladyBend(T, ease(u / 0.5)); pose(n, { RA = { 30, 4 }, BF = -6, HU = -6 }); face(n, "Nate", "worried2")
  return OSCam.push("s44", { sub = ll, size = "waist", yaw = 25, push = 0.12, avoid = avoidAll(dn, n) }, u, d, T)
end)
sh("s45", "eyes down sugar", "cafeteria", function(t, u, d, T)
  local e = cafEli(T, { emo = "worried2" }); local n = cafNate(T)
  local ll = ladyBend(T, 1); local up = ease((u - 0.45) / 0.15) - ease((u - 0.7) / 0.15)
  pose(ll, { RA = { 24, -6 }, LA = { 30, -6 }, BF = 30, HU = 10 + 28 * up }); talk(ll, "LunchLady", "worried", T); fill(ll, 0.8)
  return fix("s45", FA, { -12.9, 4.6, 16.0 }, { -11.2, 4.4, 13.5 }, { fov = 36, push = 0.1, hand = 0.2 }, u, d, T)
end)
sh("s46", "what Mom says", "cafeteria", function(t, u, d, T)
  local dn = diners(T); local e = cafEli(T, { emo = "shocked2" }); pose(e, { RA = { 20, -4 }, LA = { 20, -4 }, BF = 0, HU = 2 })
  local ll = ladyBend(T, 1 - ease(u / 0.6)); local n = cafNate(T)
  return fix("s46", FA, { -9.4, 4.8, 18.6 }, { -13, 4.5, 14.1 }, { fov = 38, push = 0.14 }, u, d, T)
end)

---------------------------------------------------------------- STREET again (SetSuburb, 32000): s26-s27
-- s26 the loop: the exact s3 framing, the same walkers in the same places (block() at s3's own time)
sh("s26", "loop", "street", function(t, u, d, T)
  local e, avoid = block(CUTS[3] + t); avoid[#avoid + 1] = e
  return OSCam.wide("s26", { center = V(O.X - 4, 0.5, 14), yaw = 180, dist = 29, lens = 3.4, fov = 40, aim = 3.35, push = 0.05, pan = 0.12, avoid = avoid }, u, d, T)
end)
-- s27 and only I knew: Eli stops, turns his head and watches the eyes-down walkers go by
sh("s27", "only I knew", "street", function(t, u, d, T)
  local x = -3.0
  local e = actor("Eli"); put(e, O.X + x, 4, 14.4, O.X + x + 20, 14.4); clip(e, "breathing_idle", T)
  pose(e, { HT = 50 * ease((u - 0.15) / 0.4), HU = 2 }); face(e, "Eli", "worried2")
  local ws = walkers(T + 6)
  return OSCam.push("s27", { sub = e, size = "full", yaw = 30, push = 0.14, avoid = ws }, u, d, T)
end)

-- the town is scared (s58-s61)
sh("s58", "nobody looked up", "street", function(t, u, d, T)
  local ws = walkers(T - 62); local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x, 30); clip(m, "breathing_idle", T); pose(m, { HU = -20, BF = 8 })
  return OSCam.wide("s58", { center = V(O.X + 6, 0.5, 14), yaw = 200, dist = 34, lens = 3.4, fov = 42, aim = 3.6, push = 0.06, pan = 0.12, avoid = ws }, u, d, T)
end)
sh("s59", "guard", "street", function(t, u, d, T)
  local z = 16 - 0.9 * ease(u)
  local g = actor("Guard"); put(g, O.X + 101, 4, z, O.X + 101, -20); clip(g, u > 0.2 and "walk_in_place" or "breathing_idle", T); pose(g, { RA = { 150, 6 }, HU = -26 })
  local lens = V(O.X + 100.2, 1.0, 9.2); SUNOVR = ((V(O.X + 101, 10.5, 16.6) - lens).Unit)
  return fix("s59", V(O.X, 0, 0), { 100.2, 1.0, 9.2 }, { 101, 6.8, 16.2 }, { fov = 46, push = 0.06, free = true }, u, d, T)
end)
sh("s60", "Mom scared", "street", function(t, u, d, T)
  local e, m, nb = porch(T); park(e); used[e] = nil
  put(m, O.X + MOM.x + 1.2, 4, MOM.z - 1.6, O.X + MOM.x + 1.2, 0); clip(m, "breathing_idle", T + 1)
  pose(m, { RA = { 50 + 4 * math.sin(T * 2), 6 }, LA = { 46, 6 }, BF = 12, HU = -24 }); face(m, "Mom", "sad2")
  return OSCam.push("s60", { sub = m, size = "waist", yaw = 34, push = 0.14, avoid = { nb } }, u, d, T)
end, "porch")
sh("s61", "orange man scared", "street", function(t, u, d, T)
  local ws = walkers(T); local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x - 2, 30); clip(m, "breathing_idle", T)
  local fl = math.sin(clamp((u - 0.25) / 0.3) * math.pi)
  pose(m, { RA = { 60 + 4 * math.sin(T * 40), 8 }, LA = { 60 + 4 * math.sin(T * 37), 8 }, BF = 8, HU = -18 + 44 * fl })
  return OSCam.push("s61", { sub = m, size = "full", yaw = 10, push = 0.14, avoid = ws }, u, d, T)
end)

---------------------------------------------------------------- BEHIND THE GYM (SetSuburb pad x 190..212): s62-s70
-- Nate's back to the gym wall by the back door (191.6, 90.2), Eli in front of him (195, 91)
local G = V(O.X, 0, 0)
local function gymNate(T, o)
  o = o or {}
  local n = actor("Nate"); put(n, O.X + 191.6, 4, 90.2, O.X + 195, 91); clip(n, "breathing_idle", T)
  local sh2 = (o.shake or 0)
  pose(n, { RA = { 10 + 4 * math.sin(T * 31) * sh2, -6 }, LA = { 10 + 4 * math.sin(T * 29) * sh2, -6 }, HU = (o.hu or -12) + 2 * math.sin(T * 27) * sh2, HT = 2 * math.sin(T * 23) * sh2 })
  face(n, "Nate", o.emo or "worried2"); return n
end
local function gymEli(T, x, z) local e = actor("Eli"); put(e, O.X + (x or 195), 4, z or 91, O.X + 191.6, 90.2); clip(e, "breathing_idle", T); face(e, "Eli", "worried2"); return e end
sh("s62", "behind the gym", "behindgym", function(t, u, d, T)
  local n = gymNate(T, { hu = -20 }); pose(n, { RL = 18 * math.max(0, math.sin(T * 5)), HU = -20 })
  return fix("s62", G, { 207, 5.2, 100 }, { 193, 4, 90 }, { fov = 42, push = 0.1, pan = 0.8 }, u, d, T)
end)
sh("s63", "walks up", "behindgym", function(t, u, d, T)
  local k = ease(u / 0.75); local e = actor("Eli"); local x, z = 201 - 6 * k, 96 - 5 * k
  put(e, O.X + x, 4, z, O.X + 191.6, 90.2); clip(e, k < 1 and "walk_in_place" or "breathing_idle", T); face(e, "Eli", "worried2")
  local n = gymNate(T, { shake = 0.4 })
  return fix("s63", G, { 198, 4.4, 84 }, { 193.3, 4.2, 91 }, { fov = 42, push = 0.1 }, u, d, T)
end)
sh("s64", "shaking", "behindgym", function(t, u, d, T)
  local e = gymEli(T); local n = gymNate(T, { shake = 1 }); pose(n, { RA = { 14 + 5 * math.sin(T * 31), -16 }, LA = { 14 + 5 * math.sin(T * 29), -16 } })
  return fix("s64", G, { 195.6, 4.5, 88.4 }, { 191.6, 4.2, 90.2 }, { fov = 40, push = 0.12 }, u, d, T)
end)
sh("s65", "it likes this day", "behindgym", function(t, u, d, T)
  local e = gymEli(T); local n = gymNate(T, { shake = 0.8, hu = -18 }); talk(n, "Nate", "worried", T)
  return fix("s65", G, { 197.2, 4.9, 89.9 }, { 191.6, 4.4, 90.2 }, { fov = 36, push = 0.14 }, u, d, T)
end)
sh("s66", "do it right", "behindgym", function(t, u, d, T)
  local e = gymEli(T); local dart = math.sin(clamp((u - 0.3) / 0.45) * math.pi)
  local n = gymNate(T, { shake = 0.8, hu = -10 + 12 * dart }); talk(n, "Nate", "worried", T)
  return fix("s66", G, { 194.4, 4.3, 89.0 }, { 191.6, 4.6, 90.2 }, { fov = 34, push = 0.1, hand = 0.2 }, u, d, T)
end)
sh("s67", "the kid", "behindgym", function(t, u, d, T)
  local e = gymEli(T); pose(e, { BF = 8 * ease(u), HU = 2 }); talk(e, "Eli", "worried", T); local n = gymNate(T, { shake = 0.6 })
  return fix("s67", G, { 191.0, 5.3, 88.7 }, { 195, 4.3, 91 }, { fov = 36, push = 0.14 }, u, d, T)
end)
sh("s68", "he looked up", "behindgym", function(t, u, d, T)
  local e = gymEli(T); local n = gymNate(T, { shake = 1, emo = "sad2", hu = -6 }); talk(n, "Nate", "sad", T)
  return fix("s68", G, { 195.2, 4.4, 88.6 }, { 191.6, 4.5, 90.2 }, { fov = 34, push = 0.1, hand = 0.2 }, u, d, T)
end)
sh("s69", "points up", "behindgym", function(t, u, d, T)
  local e = gymEli(T); pose(e, { HU = 30 * ease((u - 0.4) / 0.4) })
  local n = gymNate(T, { shake = 0.5, emo = "sad2" }); local up = ease(u / 0.8)
  pose(n, { RA = { 20 + 155 * up, 4 }, HU = -10 + 10 * up })
  return fix("s69", G, { 197.4, 1.8, 88.0 }, { 192, 5.6, 90.4 }, { fov = 46, push = 0.08, free = true }, u, d, T)
end)
sh("s70", "hand back", "behindgym", function(t, u, d, T)
  local e = gymEli(T); local fl = ease((u - 0.12) / 0.1); pose(e, { BF = -8 * fl, HU = 6 })
  local n = gymNate(T, { shake = 1, emo = "shocked2" }); local back = ease(u / 0.15)
  pose(n, { RA = { 175 - 105 * back, 4 - 40 * back }, LA = { 60 * back, -30 * back }, BF = 10 * back, HU = -14 })
  return fix("s70", G, { 197.4, 4.6, 86.8 }, { 192.4, 4.4, 90.6 }, { fov = 40, push = 0.12 }, u, d, T)
end)

---------------------------------------------------------------- PORCH, next morning (s71-s75): the same morning, Mom is scared now
sh("s71", "next morning", "street", function(t, u, d, T)
  local e, m, nb = porch(T, { step = u / 0.45 })
  put(m, O.X + MOM.x - 0.5, 4, MOM.z - 0.1, O.X + ELIP.x, ELIP.z)   -- half a step back: his walking legs crossed hers
  local k = ease((u - 0.45) / 0.3)
  pose(m, { RA = { 20 + 56 * k, -14 * k }, LA = { 20 + 56 * k, -14 * k }, BF = 14 * k, HU = -10 * k })
  face(m, "Mom", "sad2"); face(e, "Eli", "worried2")
  return OSCam.push("s71", { sub = m, size = "full", yaw = 38, dist = 11, aim = 4.45, push = 0.12, avoid = { e, nb }, fg = "Bush" }, u, d, T)
end, "porch")
local function shaky(m, T) pose(m, { RA = { 76 + 3 * math.sin(T * 33), -14 + 2 * math.sin(T * 29) }, LA = { 76 + 3 * math.sin(T * 31), -14 }, BF = 14, HU = -10 }) end
sh("s72", "hands shook", "street", function(t, u, d, T)
  local e, m, nb = porch(T); shaky(m, T); face(m, "Mom", "sad2"); face(e, "Eli", "sad2"); pose(e, { HU = -4 })
  return OSCam.push("s72", { sub = e, size = "waist", yaw = -60, push = 0.12, avoid = { m, nb } }, u, d, T)
end, "porch")
sh("s73", "eyes red", "street", function(t, u, d, T)
  local e, m, nb = porch(T); shaky(m, T); pose(m, { HU = -2 + 2 * math.sin(T * 2) }); face(m, "Mom", "sad2")
  return OSCam.push("s73", { sub = m, size = "close", yaw = -25, push = 0.1, avoid = { e, nb } }, u, d, T)
end, "porch")
sh("s74", "longer than me", "street", function(t, u, d, T)
  local e, m, nb = porch(T); pose(m, { RA = { 70 + 4 * math.sin(T * 2), -10 }, LA = { 70, -10 }, BF = 12, HU = -14 }); face(m, "Mom", "sad2"); face(e, "Eli", "sad2")
  return OSCam.push("s74", { sub = e, size = "waist", yaw = 150, push = 0.12, avoid = { m, nb } }, u, d, T)
end, "porch")
sh("s75", "eyes down Eli", "street", function(t, u, d, T)
  local e, m, nb = porch(T); local drop = ease((u - 0.6) / 0.3)
  pose(m, { RA = { 70 - 50 * drop, -10 }, LA = { 70 - 50 * drop, -10 }, BF = 10, HU = -8 }); talk(m, "Mom", "sad", T); face(e, "Eli", "sad2")
  return OSCam.push("s75", { sub = m, size = "waist", yaw = 28, push = 0.14, avoid = { e, nb } }, u, d, T)
end, "porch")

---------------------------------------------------------------- THE ENDING (SetSuburb street): s76-s98
-- Eli lets the orange roll, walks into the road (ER), stops dead and looks up; the sun grins; the sky cracks and falls
local ER = V(O.X - 8, 0, 0.6)
local FREEZE = CUTS[IDX.s79]   -- the town stops mid-step when he looks up
local function crackPlane() local f = SUNDIR; local r = f:Cross(Vector3.yAxis).Unit; local up = r:Cross(f).Unit; return ER + V(0, 8, 0) + f * 260, r, up end
local function cracks(p1, p2)
  local c0, r, up = crackPlane(); local m = P.EDCracks; used[m] = true; m:PivotTo(CFrame.new())
  for _, sg in m:GetChildren() do
    local pr = sg.Name == "C1" and p1 or p2; local k = sg:GetAttribute("k")
    local a, b = sg:GetAttribute("a"), sg:GetAttribute("b")
    if k <= pr then
      local A, B = c0 + r * a.X + up * a.Y, c0 + r * b.X + up * b.Y
      sg.CFrame = CFrame.lookAt((A + B) / 2, B); sg.Transparency = 0
    else sg.CFrame = CFrame.new(0, -950, 0) end
  end
end
local function shards(T)
  local t0 = CUTS[IDX.s89]; local m = P.EDShards; used[m] = true; m:PivotTo(CFrame.new())
  for _, w in m:GetChildren() do
    local tt = T - t0 - w:GetAttribute("t"); local y = w:GetAttribute("y") * 0.32 - 22 * math.max(tt, 0) ^ 2 - 10 * math.max(tt, 0)   -- starts 19-35 up: in the low street lens
    local x, z = ER.X + w:GetAttribute("x"), w:GetAttribute("z")
    if tt < -0.8 or y < ground(x, z, 40) then w.CFrame = CFrame.new(0, -950, 0)
    else w.CFrame = CFrame.new(x, math.max(y, 1), z) * CFrame.Angles(tt * 3 + w:GetAttribute("r"), tt * 2, tt * 4) end
  end
end
local function split(k)
  local m = P.EDSplit; used[m] = true; m:PivotTo(CFrame.new())
  for _, sg in m:GetChildren() do
    local a, b = sg:GetAttribute("a"), sg:GetAttribute("b")
    if sg:GetAttribute("k") <= k then
      local A, B = V(O.X + a.X, 0, a.Y), V(O.X + b.X, 0, b.Y); local g = ground(A.X, A.Z, 6) + 0.04
      sg.CFrame = CFrame.lookAt(V((A.X + B.X) / 2, g, (A.Z + B.Z) / 2), V(B.X, g, B.Z)); sg.Size = V(sg.Size.X, 0.06, (B - A).Magnitude + 0.1)
    else sg.CFrame = CFrame.new(0, -950, 0) end
  end
end
local function frozen(up01)   -- the town crowd stopped mid-step round Eli; up01 lifts their faces to the sky one after another
  local ws = town(FREEZE, FREEZE)
  for i, r in ws do pose(r, { HU = -18 + 62 * clamp(up01 * 1.6 - i * 0.1) }) end
  return ws
end
local function roadEli(T, hu, emo)
  local e = actor("Eli"); put(e, ER.X, 4, ER.Z, ER.X + 20, ER.Z); clip(e, "breathing_idle", T)
  pose(e, { HU = hu or 0, RA = { 4, 4 }, LA = { 4, 4 } }); face(e, "Eli", emo or "worried2"); return e
end
local function manAt(T) local m = actor("OrangeMan"); put(m, O.X + MAN.x, 4, MAN.z, O.X + MAN.x - 2, 8); clip(m, "breathing_idle", T); return m end
local function skyCam(key, fov, u, d, T, from, push)   -- straight at the sun from where Eli stands
  local p = from or (ER + V(-0.6, 4.6, 3.5)); local a = p + SUNDIR * 60
  return fix(key, V(0, 0, 0), { p.X, p.Y, p.Z }, { a.X, a.Y, a.Z }, { fov = fov, push = push or 0.0, free = true, hand = 0.15 }, u, d, T)
end
sh("s76", "orange drops", "street", function(t, u, d, T)
  local ws = walkers(T); local m = manAt(T); local e = actor("Eli"); put(e, O.X - 10.4, 4, 14.4, O.X - 12.4, 16.3); clip(e, "breathing_idle", T); face(e, "Eli", "worried2")
  pose(m, { RA = { 70 - 30 * ease((u - 0.3) / 0.3), 6 }, HU = -16 }); face(m, "OrangeMan")
  local o = P.EDOrange; used[o] = true
  after(function()
    local h = palm(m, "R"); local f = clamp((u - 0.35) / 0.25); local g = ground(h.X, h.Z, 6) + 0.31
    o.CFrame = CFrame.new(h.X + 0.6 * f, h.Y + (g - h.Y) * f * f, h.Z - 1.2 * f) * CFrame.Angles(u * 9, 0, 0)
  end)
  return OSCam.push("s76", { sub = m, size = "full", yaw = -40, push = 0.14, avoid = { e, table.unpack(ws) } }, u, d, T)
end)
local function rollingOrange(T)   -- off the curb, past his sneakers, into the road
  local f = clamp((T - CUTS[IDX.s77]) / 3.2); local o = P.EDOrange; used[o] = true
  local x, z = O.X - 11.4 + 2.2 * f, 13.6 - 11 * f; o.CFrame = CFrame.new(x, ground(x, z, 6) + 0.31, z) * CFrame.Angles(-T * 9, 0, 0)
end
sh("s77", "let it roll", "street", function(t, u, d, T)
  local ws = walkers(T); local m = manAt(T); local e = actor("Eli"); put(e, O.X - 10.4, 4, 14.4, O.X - 10.4, 0); clip(e, "breathing_idle", T); face(e, "Eli", "worried2")
  rollingOrange(T)
  return fix("s77", V(O.X, 0, 0), { -8.4, 1.5, 8.2 }, { -10.6, 1.3, 14.0 }, { fov = 44, push = 0.1, free = true }, u, d, T)
end)
sh("s78", "stops in the road", "street", function(t, u, d, T)
  local ws = walkers(T); rollingOrange(T); local k = ease(u / 0.75)
  local p = V(O.X - 10.4, 0, 14.4):Lerp(ER, k); local e = actor("Eli"); put(e, p.X, 4, p.Z, p.X + 2, p.Z - 13 * (1 - k)); clip(e, k < 1 and "walk_in_place" or "breathing_idle", T); face(e, "Eli", "worried2")
  return fix("s78", V(O.X, 0, 0), { 4.0, 4.4, 1.4 }, { -9, 4.0, 4.0 }, { fov = 40, push = 0.1, pan = 0.6 }, u, d, T)
end)
sh("s79", "looks up", "street", function(t, u, d, T)
  local ws = frozen(0); local e = roadEli(T, 55 * ease(u / 0.8), "worried2"); fill(e, 0.3 + 0.8 * ease(u))
  return fix("s79", V(0, 0, 0), { ER.X + 2.4, 7.2, ER.Z + 0.5 }, { ER.X, 4.9, ER.Z }, { fov = 40, push = 0.08, free = true }, u, d, T)
end)
sh("s80", "sun POV", "street", function(t, u, d, T)
  local ws = frozen(0); local e = roadEli(T, 55, "shocked2")
  local p = ER + V(-7.5, 4.4, -0.5); local a = p + SUNDIR * 30
  return fix("s80", V(0, 0, 0), { p.X, p.Y, p.Z }, { a.X, a.Y, a.Z }, { fov = 50, push = 0.05, free = true }, u, d, T)
end)
sh("s81", "always was", "street", function(t, u, d, T) local ws = frozen(0); return skyCam("s81", 22 - 6 * u, u, d, T) end)
sh("s82", "then slowly", "street", function(t, u, d, T)
  local ws = frozen(0); local e = roadEli(T, 55, "shocked2"); fill(e, 1.0 + 0.5 * math.sin(T * 23) * math.sin(T * 7))
  return fix("s82", V(0, 0, 0), { ER.X + 2.6, 7.0, ER.Z - 0.9 }, { ER.X, 4.9, ER.Z }, { fov = 38, push = 0.08, free = true }, u, d, T)
end)
sh("s83", "it smiled", "street", function(t, u, d, T) local ws = frozen(0); GRIN = ease(u / 0.55); return skyCam("s83", 15 - 2 * u, u, d, T) end)
sh("s84", "wide", "street", function(t, u, d, T) GRIN = 1; GRINW = 1.12 + 0.1 * u; return skyCam("s84", 10, u, d, T) end)
sh("s85", "waiting for me", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); local e = roadEli(T, 55, "shocked2"); fill(e, 1.2 + 0.4 * math.sin(T * 19))
  pose(e, { HU = 55, BF = -2 * math.sin(T * 9) })
  return fix("s85", V(0, 0, 0), { ER.X + 1.7, 6.9, ER.Z - 0.3 }, { ER.X, 5.1, ER.Z }, { fov = 34, push = 0.06, free = true }, u, d, T)
end)
local function streetSky(key, p, a, fov, u, d, T, push) return fix(key, V(O.X, 0, 0), p, a, { fov = fov, push = push or 0.06, free = true }, u, d, T) end
sh("s86", "crack", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); local e = roadEli(T, 55, "shocked2"); park(e); used[e] = nil; cracks(0.35 * ease(u / 0.5), 0)   -- sky only
  return streetSky("s86", { -20, 3.2, 1.5 }, { 20, 26, -6 }, 52, u, d, T)
end)
sh("s87", "line across", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); local e = roadEli(T, 55, "shocked2"); cracks(0.35 + 0.6 * ease(u), 0)
  return streetSky("s87", { -36, 3.0, 10 }, { 14, 18, -4 }, 54, u, d, T)
end)
sh("s88", "broken window", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); local e = roadEli(T, 55, "shocked2"); cracks(1, ease(u / 0.8))
  return streetSky("s88", { -14, 1.6, 4 }, { 20, 34, -8 }, 56, u, d, T)
end)
sh("s89", "pieces of sky", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); for _, r in ws do pose(r, { BF = 30, HU = -30, DY = -0.5 }) end
  local e = roadEli(T, 55, "shocked2"); cracks(1, 1); shards(T)
  return streetSky("s89", { -30, 2.6, 8 }, { 4, 12, 0 }, 52, u, d, T)
end)
sh("s90", "like glass", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); local m = manAt(T); local duck = ease((u - 0.3) / 0.25)
  pose(m, { BF = 45 * duck, DY = -0.3 * duck, RA = { 150 * duck, 20 }, LA = { 150 * duck, 20 }, HU = 10 }); face(m, "OrangeMan")
  cracks(1, 1); shards(T)
  local sp = P.EDShards.Shard; local land = V(O.X - 14.6, ground(O.X - 14.6, 13.2, 6) + 0.1, 13.2)   -- one shard smashes beside him
  local fz = clamp((u - 0.15) / 0.2); sp.CFrame = fz <= 0 and CFrame.new(0, -500, 0) or CFrame.new(land + V(0, 16 * (1 - fz) ^ 2, 0)) * CFrame.Angles(fz * 4, 0, fz * 2)
  return OSCam.push("s90", { sub = m, size = "full", yaw = 40, push = 0.12, avoid = ws }, u, d, T)
end)
sh("s91", "street split", "street", function(t, u, d, T)
  GRIN = 1; local e = roadEli(T, 30, "shocked2"); split(0.12 * ease(u)); cracks(1, 1)
  return fix("s91", V(0, 0, 0), { ER.X - 4.2, 2.2, ER.Z - 3.0 }, { ER.X, 0.2, ER.Z }, { fov = 46, push = 0.1, free = true }, u, d, T)
end)
sh("s92", "under my feet", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0); local e = roadEli(T, 20, "shocked2"); split(0.12 + 0.88 * ease(u)); cracks(1, 1); shards(T)
  return streetSky("s92", { -3.0, 3.2, -2.2 }, { -34, 0.4, 0.6 }, 46, u, d, T)
end)
sh("s93", "all down the block", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(ease((u - 0.6) / 0.4) * 0.3); local e = roadEli(T, 50, "shocked2"); split(1); cracks(1, 1); shards(T)
  return streetSky("s93", { -34, 3.4, 4.0 }, { 6, 11, 2 }, 50, u, d, T)
end)
sh("s94", "Mom looks up", "street", function(t, u, d, T)
  GRIN = 1; local e, m, nb = porch(T); park(e); used[e] = nil
  put(m, O.X + MOM.x + 1.2, 4, MOM.z - 1.6, O.X + MOM.x + 1.2, 0); clip(m, "breathing_idle", T); local up = ease(u / 0.6)
  pose(m, { HU = -20 + 60 * up, RA = { 46 * (1 - up), 6 }, LA = { 20, 6 } }); face(m, "Mom", "worried2"); pose(nb, { HU = 30 * up })
  return OSCam.push("s94", { sub = m, size = "full", yaw = 20, push = 0.12, avoid = { nb } }, u, d, T)
end, "porch")
sh("s95", "first time", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(0.3 + 0.7 * ease(u)); local e = roadEli(T, 50, "shocked2"); split(1); cracks(1, 1)
  return streetSky("s95", { -12, 1.4, -7 }, { 16, 6, 2 }, 50, u, d, T, 0.05)
end)
sh("s96", "Kemp wrong", "street", function(t, u, d, T)
  GRIN = 1; cracks(1, 1)
  local k = actor("Kemp"); put(k, O.X + 131.8, 4, 0.4, O.X + 110, 0.4); clip(k, "breathing_idle", T)
  pose(k, { HU = 40 * ease(u / 0.4), RA = { 30 - 26 * ease((u - 0.3) / 0.2), 8 } }); face(k, "Kemp", "shocked")
  return streetSky("s96", { 122.6, 2.2, 4.6 }, { 131.8, 5.4, 0.4 }, 44, u, d, T)
end)
sh("s97", "ninety-three", "street", function(t, u, d, T)
  GRIN = 1; local ws = frozen(1); local e = roadEli(T, 40, "shocked2"); split(1); cracks(1, 1); shards(T)
  SUNOVR = V(1, 0.22, 0.05).Unit; SUNDIST = 110
  return streetSky("s97", { -50, 1.0, 1.8 }, { 0, 6.5, 0.4 }, 50, u, d, T, 0.04)
end)
sh("s98", "million miles", "street", function(t, u, d, T)
  GRIN = 1; GRINW = 1.2; cracks(1, 1); SUNDIST = 300 - 200 * ease(u)
  return skyCam("s98", 22 - 8 * u, u, d, T)
end)

table.sort(S, function(a, b) return a.t0 < b.t0 end)   -- sets are written in blocks, not in time order

---------------------------------------------------------------- driver (studio_rec.py: count / frame / finish; overlap_check: ACTORS/PROPS)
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
  local mug = workspace.SetClassUS.TeacherDesk:FindFirstChild("CoffeeMug"); if mug and mug:GetAttribute("Home") then mug:PivotTo(mug:GetAttribute("Home")) end   -- upright unless a shot tips it
  for m in MOVED do m:PivotTo(m:GetAttribute("Home")) end; table.clear(MOVED); SUNOVR = nil; GRIN, GRINW, SUNDIST, SUNSIZE = 0, 1, 300, 63
  local sk = workspace.SetCafeteria.Tables.EliTable.EliTray.Spork; if sk:GetAttribute("Home") then sk.CFrame = sk:GetAttribute("Home") end
  local cf, vf, focus = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf, focus
end
function M.frame(i)
  ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace.OSFG; OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  local lu = workspace:FindFirstChild("ED_Lineup"); if lu then lu.Parent = SS end
  if not loaded then
    -- preload through real instances: PreloadAsync on bare id strings fails in Edit mode (a new face then rendered as a grey head)
    -- and keep them resident: one tiny part per face far under the world, in Workspace (a texture first used in a still
    -- otherwise loads after the capture: grey faceless heads in s36 s42 s45 s46 s65 s69 s70 s75, reviewer 2026-12-20)
    local old = SS:FindFirstChild("EDFacePreload"); if old then old:Destroy() end
    local f = workspace:FindFirstChild("EDFaceWarm") or Instance.new("Folder"); f.Name = "EDFaceWarm"; f.Parent = workspace
    local list, i = {}, 0
    for k, v in FACES do
      i += 1
      local pt = f:FindFirstChild(k) or Instance.new("Part"); pt.Name = k; pt.Size = Vector3.new(1, 1, 1); pt.Anchored = true
      pt.CanCollide = false; pt.CanQuery = false; pt.CastShadow = false; pt.Position = Vector3.new(i * 2, -480, 0); pt.Parent = f
      local dc = pt:FindFirstChildOfClass("Decal") or Instance.new("Decal"); dc.Texture = v; dc.Face = Enum.NormalId.Top; dc.Parent = pt
      list[#list + 1] = dc
    end
    game:GetService("ContentProvider"):PreloadAsync(list); task.wait(1); loaded = true
  end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.mood)
  -- OSCam solves a shot on the pose it first sees: always its first frame (a resumed or --frames render too)
  if not s.warm then s.warm = true; if t > 0 then run(s, 0, 0, s.t0) end end
  table.clear(FACEWAIT)
  local cf, vf = run(s, t, u, T)
  if #FACEWAIT > 0 then game:GetService("ContentProvider"):PreloadAsync(FACEWAIT); task.wait(0.5) end
  local sun = workspace:FindFirstChild("EDSun")   -- the skybox sun rides the lens: plain face, grin hidden until s83
  if sun then local g = sun.Anchor.SunGui; sun.Anchor.Position = cf.Position + (SUNOVR or SUNDIR) * SUNDIST; g.Grin.ImageTransparency = 1 - GRIN; g.Plain.ImageTransparency = GRIN; g.Grin.Size = UDim2.fromScale(0.3333 * GRINW, 0.3333); g.Size = UDim2.fromScale(SUNSIZE, SUNSIZE)
    for _, im in g:GetChildren() do if im:IsA("ImageLabel") then im.Rotation = SUNROT end end end   -- the recorder rolls the camera 90: billboards turn with it
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.tag or s.mood)   -- set= picks the REC_SETGRADE entry
end
-- where each posed head lands in the 9:16 frame (% from the top, % from the left): the cookbook's face gate (~47%)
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
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
