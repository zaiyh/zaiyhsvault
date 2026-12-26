-- Written by build_all.py: change shots.py, player.lua or driver.lua, never this file.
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
local Moods = (function()
-- Raffle light, one setting per set (stage 3). First values, taken from Memory Shop's approved moods and turned to Raffle's
-- weather. NOT YET SEEN in Studio: tune_check and look_check decide. Colour road: grey wet morning, sun only on the hill,
-- grey afternoon, warm lamp against blue water, black rain, pale dawn.
local M = {}
M.moods = {
  square = { ClockTime = 14.4, Lat = 12, Brightness = 1.9, Ambient = { 118, 122, 130 }, OutdoorAmbient = { 146, 152, 162 }, Exposure = 0.04, Tint = { 244, 248, 253 }, Contrast = 0.1, Sat = 0.06, Haze = 1.6, AtmCol = { 196, 204, 214 }, Decay = { 176, 184, 194 }, Clouds = 0.85, Water = { 74, 92, 96 }, Rain = 90 },
  hill = { ClockTime = 14.6, Lat = 14, Brightness = 3.2, Ambient = { 112, 116, 120 }, OutdoorAmbient = { 150, 160, 172 }, Exposure = 0.02, Tint = { 255, 252, 243 }, Contrast = 0.09, Sat = 0.16, Haze = 0.6, AtmCol = { 205, 222, 240 }, Decay = { 196, 186, 156 }, Clouds = 0.35, Water = { 74, 96, 104 } },
  street = { ClockTime = 15.4, Lat = 12, Brightness = 2.1, Ambient = { 118, 120, 126 }, OutdoorAmbient = { 146, 150, 158 }, Exposure = 0.03, Tint = { 250, 249, 246 }, Contrast = 0.09, Sat = 0.07, Haze = 1.2, AtmCol = { 200, 206, 214 }, Decay = { 184, 180, 170 }, Clouds = 0.7, Water = { 80, 88, 78 } },
  kitchen = { ClockTime = 18.2, Lat = 0, Brightness = 0.9, Ambient = { 74, 76, 94 }, OutdoorAmbient = { 78, 94, 138 }, Exposure = 0.05, Tint = { 252, 250, 250 }, Contrast = 0.1, Sat = 0.1, Haze = 1.4, AtmCol = { 100, 124, 170 }, Decay = { 120, 126, 160 }, Clouds = 0.8, Rain = 110 },
  roofnight = { ClockTime = 18.3, Lat = 0, Brightness = 1.1, Ambient = { 74, 86, 120 }, OutdoorAmbient = { 88, 104, 150 }, Exposure = 0.35, Tint = { 224, 233, 255 }, Contrast = 0.12, Sat = 0.06, Haze = 2.0, AtmCol = { 92, 112, 156 }, Decay = { 104, 112, 150 }, Clouds = 0.9, Water = { 34, 52, 78 }, Rain = 150 },
  roof = { ClockTime = 6.7, Lat = 16, Brightness = 1.7, Ambient = { 116, 122, 136 }, OutdoorAmbient = { 142, 152, 172 }, Exposure = 0.05, Tint = { 246, 248, 253 }, Contrast = 0.08, Sat = 0.05, Haze = 2.6, AtmCol = { 208, 214, 224 }, Decay = { 216, 202, 192 }, Clouds = 0.6, Water = { 92, 106, 108 } },
  ["flooded hill"] = { ClockTime = 8.2, Lat = 14, Brightness = 3.0, Ambient = { 116, 116, 116 }, OutdoorAmbient = { 152, 158, 166 }, Exposure = 0.03, Tint = { 255, 249, 236 }, Contrast = 0.08, Sat = 0.15, Haze = 1.0, AtmCol = { 212, 222, 234 }, Decay = { 226, 204, 168 }, Clouds = 0.4, Water = { 92, 108, 110 } },
}
local function rgb(t) return Color3.fromRGB(t[1], t[2], t[3]) end
function M.apply(name)
  local m = assert(M.moods[name], name); local L = game:GetService("Lighting")
  L.ClockTime = m.ClockTime; L.GeographicLatitude = m.Lat; L.Brightness = m.Brightness
  L.Ambient = rgb(m.Ambient); L.OutdoorAmbient = rgb(m.OutdoorAmbient); L.ExposureCompensation = m.Exposure
  local function one(class, par) local e = par:FindFirstChildOfClass(class); if not e then e = Instance.new(class); e.Parent = par end; return e end
  local cc = one("ColorCorrectionEffect", L); cc.TintColor = rgb(m.Tint); cc.Contrast = m.Contrast; cc.Saturation = m.Sat; cc.Enabled = true
  local bl = one("BloomEffect", L); bl.Intensity = 0.08; bl.Size = 24; bl.Threshold = 2.2; bl.Enabled = true
  local at = one("Atmosphere", L); at.Haze = m.Haze; at.Density = 0.22; at.Color = rgb(m.AtmCol); at.Decay = rgb(m.Decay)
  local sr = L:FindFirstChildOfClass("SunRaysEffect"); if sr then sr.Enabled = false end
  local T = workspace.Terrain; local cl = one("Clouds", T); cl.Cover = m.Clouds; cl.Enabled = true
  T.WaterColor = rgb(m.Water or { 74, 92, 96 }); T.WaterWaveSize = 0.15; T.WaterWaveSpeed = 9; T.WaterTransparency = 0.25; T.WaterReflectance = 0.45
  for _, e in ipairs(L:GetChildren()) do if e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect") then e.Enabled = false end end
  return m
end
return M

end)()
local PL = (function()
-- Raffle player: plays DATA (shots.py, written by export_luau.py) on the real rigs, props and sets. Plain Lua 5.1 on purpose:
-- test_player.py runs this very file on the PC against shots.py, so the maths is proved before Studio is free.
-- Plan space: x east, y north, z up. Studio: X = -x, Y = z, Z = y (a turn, never a mirror).
local PL = {}
local CF, ANG, V3, rad, sin, cos, abs, floor = CFrame.new, CFrame.Angles, Vector3.new, math.rad, math.sin, math.cos, math.abs, math.floor
local function RX(a) return ANG(rad(a), 0, 0) end
local function RY(a) return ANG(0, rad(a), 0) end
local function RZ(a) return ANG(0, 0, rad(a)) end
local WORLD = CFrame.fromMatrix(V3(0, 0, 0), V3(-1, 0, 0), V3(0, 0, 1), V3(0, 1, 0))      -- plan axes seen from Studio
local LOCI = CFrame.fromMatrix(V3(0, 0, 0), V3(1, 0, 0), V3(0, 0, 1), V3(0, -1, 0))       -- a thing's own axes: Studio's to the plan's
local LOC = LOCI:Inverse()
function PL.world(m) return WORLD * m * LOCI end                                          -- a plan matrix as a Studio CFrame
function PL.plan(cf) return WORLD:Inverse() * cf * LOC end
function PL.point(p) return V3(-p[1], p[3], p[2]) end
local world, plan = PL.world, PL.plan

local function clamp(u) if u < 0 then return 0 elseif u > 1 then return 1 end return u end
function PL.ease(u) u = clamp(u); return 0.6 * (1 - (1 - u) * (1 - u)) + 0.4 * u end
local ease = PL.ease
local function mix(a, b, k)
  if type(a) == "table" then local o = {}; for i = 1, #a do o[i] = a[i] + (b[i] - a[i]) * k end; return o end
  return a + (b - a) * k
end
-- DATA values: a number, a word, {x, y}, {f = first, l = last}, or {k = {{share, value}, ...}}
local function keyed(L, u)
  if u <= L[1][1] then return L[1][2] end
  for i = 1, #L - 1 do local a, b = L[i], L[i + 1]
    if u < b[1] then
      if type(a[2]) == "string" then return a[2] end
      local k = (u - a[1]) / (b[1] - a[1]); return mix(a[2], b[2], k * k * (3 - 2 * k))
    end
  end
  return L[#L][2]
end
local function val(v, e, u, d)
  if v == nil then return d end
  if type(v) ~= "table" then return v end
  if v.k then return keyed(v.k, u) end
  if v.f ~= nil then if type(v.f) == "string" then return e < 0.45 and v.f or v.l end; return mix(v.f, v.l, e) end
  return v
end
PL.val = val
local function hash01(s) local h = 0; for i = 1, #s do h = (h * 31 + s:byte(i)) % 1000003 end; return h / 1000003 end

local TAU = 2 * math.pi
function PL.channels(a, u, t, GAIT)
  local p = a.pose; local e = p.gait and u or ease(u); local c = {}
  local q0 = val(a.at, e, u); c.x, c.y, c.z, c.yaw = q0[1], q0[2], q0[3], q0[4]
  for _, k in ipairs({ "BF", "BT", "HU", "HT", "RL", "LL" }) do c[k] = val(p[k], e, u, 0) end
  local ra, la = val(p.RA, e, u, { 6, 5 }), val(p.LA, e, u, { 6, 5 }); c.RA, c.LA = { ra[1], ra[2] }, { la[1], la[2] }
  c.hop, c.sit = 0, p.sit and 1 or 0; local h = hash01(a.who)
  if p.gait then
    local G = GAIT[p.gait[1]]; local q = sin((t * p.gait[2] + h) * TAU); q = (q < 0 and -1 or 1) * abs(q) ^ G.snap
    c.RL, c.LL = G.leg * q + G.kick, -G.leg * q + G.kick; c.BF = c.BF + G.lean; c.BT = c.BT + G.twist * q; c.HU = c.HU + G.head; c.HT = c.HT - G.twist * q
    if not (p.RA and ra[1] >= 25) then c.RA = { ra[1] - G.arm * q, ra[2] + G.out } end
    if not (p.LA and la[1] >= 25) then c.LA = { la[1] + G.arm * q, la[2] + G.out } end
    c.hop = G.hop * abs(q) - 2 * (1 - cos(rad(G.leg * abs(q)))) * G.sink
  else
    c.BF = c.BF + 1.3 * sin((t * 0.45 + h) * TAU); c.HT = c.HT + 2.4 * sin((t * 0.31 + h * 3) * TAU); c.HU = c.HU + 1.2 * sin((t * 0.52 + h * 5) * TAU)
  end
  return c
end

-- the rig: every joint is set so that the part turns as the plan says; the rig keeps its own shoulder, hip and neck places
local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
local function setJoint(r, n, turn)
  local m = joint(r, n); if not m then return end
  local c = m:GetAttribute("RestC0"); if not c then c = m.C0; m:SetAttribute("RestC0", c) end
  local rest = m.C1 - m.C1.Position                                                        -- the joint's own axes
  m.C0 = CF(c.Position) * (LOC * turn * LOCI) * rest; m.Transform = CF()
end
function PL.pose(r, c, s)
  local root = CF(c.x, c.y, c.z) * RZ(c.yaw - 90) * CF(0, 0, ((c.sit == 1 and 1.5 or 3) + c.hop) * s)
  local lean = CF(0, 0, -s) * RX(-c.BF) * CF(0, 0, s)
  r:PivotTo(world(root))
  local m = joint(r, "RootJoint"); if not m:GetAttribute("RestC0") then m:SetAttribute("RestC0", m.C0) end
  local tor = RZ(c.BT) * lean
  m.C0 = (LOC * tor * LOCI) * (m.C1 - m.C1.Position); m.Transform = CF()
  setJoint(r, "Neck", RZ(c.HT) * RX(c.HU))
  setJoint(r, "Right Shoulder", RX(c.RA[1]) * RY(-c.RA[2])); setJoint(r, "Left Shoulder", RX(c.LA[1]) * RY(c.LA[2]))
  local back = (tor - tor.Position):Inverse() * RZ(c.BT * 0.3)                             -- legs hang from the root, not from the leaning body
  setJoint(r, "Right Hip", back * RX(c.RL)); setJoint(r, "Left Hip", back * RX(c.LL))
end

function PL.hand(armCF, s) local m = plan(armCF); return { p = (m * CF(0, 0, -1.05 * s)).Position, m = m - m.Position } end   -- the end of an arm, in the plan
function PL.camera(c)                                                                   -- a move for OSCam.at: its ease, its 6 degree tilt cap
  local L, A = c.lens, c.aim; local k, s = c.push, c.slide
  local p1 = { L[1] + (A[1] - L[1]) * k + s[1], L[2] + (A[2] - L[2]) * k + s[2], L[3] + (A[3] - L[3]) * k + s[3] }; local l1 = A
  if k == 0 then l1 = { A[1] + s[1], A[2] + s[2], A[3] + s[3] } end
  return { p0 = PL.point(L), p1 = PL.point(p1), l0 = PL.point(A), l1 = PL.point(l1), r0 = 0, r1 = c.roll, fov = c.fov }
end

local function yawTo(p, lens) return math.deg(math.atan2(lens[2] - p[2], lens[1] - p[1])) + 90 end
-- where a prop is. hand(who, side) and torso(who) give plan matrices of the real rig's arm and body
function PL.prop(q, u, t, lens, hand, torso, HAND)
  local e = ease(u); local d = { turns = {}, size = 1 }; local pos = val(q.at, e, u); local M
  if q.on then
    local arm = hand(q.on[1], q.on[2]); local hp = arm.p; local H = arm.m; local f = torso(q.on[1])
    M = CF(hp) * H
    if q.upright or q.name == "suitcase" then M = CF(hp) * RZ(math.deg(math.atan2(f.Y, f.X)) - 90 + (q.name == "suitcase" and 90 or 0)) * RX(q.tip or 0)
    elseif q.name == "torch" then M = CF(hp) * H * RX(90) * RZ(q.turn or 0)
    elseif q.name == "card" then local up = H:VectorToWorldSpace(V3(0, 0, 1)); M = CF(hp - up * 0.45) * RZ(yawTo({ hp.X, hp.Y }, lens)) end
  elseif q.rot[1] == "lens" then
    local roll = q.rot[2] + (q.rot2[2] - q.rot[2]) * e; M = CF(pos[1], pos[2], pos[3]) * RZ(yawTo(pos, lens))
    if q.name == "card" then M = M * RY(roll) else M = M * RX(270) * RY(180) * RZ(roll) end
  else
    local r = mix(q.rot, q.rot2, e); M = CF(pos[1], pos[2], pos[3]) * RZ(r[1]) * RX(r[2]) * RY(r[3])
  end
  d.M = M
  if q.leaf then d.turns.leaf = -val(q.leaf, e, u) end
  if q.spin then d.turns[q.spin[1]] = q.spin[2] * t end
  if q.swing then d.turns[q.swing[1]] = q.swing[2] * sin(t * 5 + 0.6) end
  if q.name == "hand" then
    local h
    if q.pose.k then local L = {}; for i, x in ipairs(q.pose.k) do L[i] = { x[1], HAND[x[2]] } end; h = keyed(L, u) else h = mix(HAND[q.pose[1]], HAND[q.pose[2]], e) end
    d.turns.near, d.turns.far, d.turns.thumb = h[1], h[2], h[3] - (q.thumb and q.thumb[2] or 0) * e
    d.size = val(q.size, e, u, 1)
    if q.card then d.card = M * CF(-0.02, -0.8 + val(q.sink, e, u, 0), 0.142) * RX(-92) * RY(180) end
  end
  return d
end
return PL

end)()
local IDS = {}
local DATA = {END=37.311,GAIT={run={leg=60,arm=72,out=10,lean=20,twist=10,hop=0.5,sink=0.5,head=14,snap=0.7,kick=6},walk={leg=38,arm=32,out=4,lean=5,twist=6,hop=0,sink=1,head=3,snap=0.85,kick=0}},HAND={open={0,0,0,0},hold={-5,-6,122,-1},fist={80,90,46,17}},shots={
{n=1,set="square",t0=0,cam={lens={-72.6,92.2,19},aim={-50,82,21.9},push=0.14,fov=40,roll=0,slide={0,0,0}},props={{name="numbers",swing={"cards",5},at={f={-47.521,83.833,18.85},l={-47.521,83.833,18.85}},rot={246,0,0},rot2={246,0,0}},{name="drum",spin={"drum",200},at={f={-50.083,79.063,18.85},l={-50.083,79.063,18.85}},rot={246,0,0},rot2={246,0,0}},{name="umbrella",upright=true,on={"Town2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="card",on={"Boy","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="ball",on={"RaffleMan","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Boy",scale=0.75,at={f={-63.866,88.215,16.1,325.71},l={-63.957,88.257,16.45,325.71}},pose={RA={f={160,-10},l={164,-10}},LA={14,8},HU={k={{0,14},{0.35,14},{0.65,-4},{1,-4}}},HT={k={{0,2},{0.35,2},{0.65,-24},{1,-24}}},RL={f=-6,l=2},LL={f=6,l=-2},face="scared"}},{who="Mum",scale=1,at={f={-61.992,89.936,16.1,330.71},l={-61.992,89.936,16.1,330.71}},pose={HT={f=-6,l=8},face="hopeful"}},{who="RaffleMan",scale=1,at={f={-51.036,81.348,18.85,118},l={-50.589,82.353,18.85,156}},pose={RA={f={150,12},l={165,12}},LA={f={20,20},l={50,30}},gait={"walk",0.9},face="show"}},{who="Town1",scale=1,at={f={-60.632,89.548,16.1,-39.372},l={-60.832,89.648,16.1,-29.372}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={6,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-62.491,84.212,16.1,-10.042},l={-62.491,84.312,16.1,-8.0423}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-58.316,86.171,16.1,-22.637},l={-58.116,86.271,16.1,-28.637}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={10,5},LA={8,5},face="calm"}},{who="Town4",scale=1,at={f={-58.852,83.767,16.1,-13.289},l={-58.952,83.867,16.1,-7.2888}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={7,5},LA={8,5},face="calm"}},{who="Town5",scale=1,at={f={-55.249,88.103,16.1,-47.302},l={-55.149,88.203,16.1,-49.302}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={9,5},LA={8,5},face="calm"}},{who="Town6",scale=1,at={f={-57.634,81.604,16.1,-1.0305},l={-57.834,81.704,16.1,8.9695}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={6,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=2,set="square",t0=1.164,cam={lens={-71,91.3,19.15},aim={-66,89.1,19.35},push=0.25,fov=38,roll=1.5,slide={0,0,0}},props={{name="numbers",swing={"cards",5},at={f={-47.521,83.833,18.85},l={-47.521,83.833,18.85}},rot={246,0,0},rot2={246,0,0}},{name="drum",spin={"drum",200},at={f={-50.083,79.063,18.85},l={-50.083,79.063,18.85}},rot={246,0,0},rot2={246,0,0}},{name="umbrella",upright=true,on={"Town2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="hand",thumb={0,40},card=true,cuff=true,at={f={-66.973,89.528,17.75},l={-66.973,89.528,17.8}},rot={"lens",0},rot2={"lens",0},pose={"hold","hold"}}},actors={{who="RaffleMan",scale=1,at={f={-50.792,81.896,18.85,118},l={-50.67,82.17,18.85,156}},pose={RA={f={60,8},l={150,10}},BF={f=0,l=14},face="show"}},{who="Town1",scale=1,at={f={-59.127,88.488,16.1,-35.407},l={-59.127,88.588,16.1,-33.407}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={8,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-60.064,83.875,16.1,-6.5536},l={-59.864,83.975,16.1,-12.554}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-57.229,82.871,16.1,-8.8703},l={-57.329,82.971,16.1,-2.8703}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={7,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=3,set="square",t0=2.063,cam={lens={-66,86,18.75},aim={-70.2,91,18.9},push=0.18,fov=36,roll=0,slide={0,0,0}},props={{name="umbrella",upright=true,on={"Town2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="umbrella",upright=true,on={"Town4","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="hand",card=true,cuff=true,at={f={-69.3,89.758,17.35},l={-69.3,89.758,17.97}},rot={"lens",-22},rot2={"lens",-22},size={k={{0,1},{0.55,1},{0.78,0.55},{0.9,0.35},{1,0.05}}},sink={k={{0,0},{0.55,0},{0.8,0.3},{1,0.45}}},pose={k={{0,"hold"},{0.55,"hold"},{0.8,"fist"}}}}},actors={{who="Boy",scale=0.75,at={k={{0,{-70.188,90.84,16.1,276.03}},{0.2,{-70.188,90.84,16.1,344.03}},{0.36,{-70.105,90.78,16.1,330.03}},{1,{-70.022,90.718,16.1,318.03}}}},pose={HT={k={{0,-22},{0.2,26},{0.34,26},{0.55,4},{1,-4}}},HU={k={{0,0},{0.22,0},{0.36,24},{0.5,20},{0.62,-8},{1,-12}}},RA={f={66,-26},l={74,-34}},LA={f={40,-18},l={66,-34}},BF={k={{0,0},{0.5,2},{0.7,10},{1,12}}},face="scared"}},{who="Mum",scale=1,at={f={-69.846,92.695,16.1,460.03},l={-69.846,92.695,16.4,460.03}},pose={RA={12,8},LA={20,6},HU={f=4,l=14},HT={f=0,l=12},face="hopeful"}},{who="Town1",scale=1,at={f={-73.691,92.599,16.1,-53.251},l={-73.791,92.699,16.1,-47.251}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={7,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-74.306,94.695,16.1,-55.252},l={-74.206,94.795,16.1,-57.252}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-73.361,96.795,16.1,-73.086},l={-73.561,96.895,16.1,-63.086}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={6,5},LA={8,5},face="calm"}},{who="Town4",scale=1,at={f={-77.117,96.251,16.1,-49.22},l={-77.117,96.351,16.1,-47.22}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town5",scale=1,at={f={-75.843,98.627,16.1,-57.197},l={-75.643,98.727,16.1,-63.197}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={10,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=4,set="square",t0=3.969,cam={lens={-75.2,106.4,19.1},aim={-60.6,100.7,18.6},push=0.12,fov=38,roll=0,slide={0,0,0}},props={{name="umbrella",upright=true,on={"Town1","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="umbrella",upright=true,on={"Town4","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="sandbags",at={f={-64.739,104.32,16.1},l={-64.739,104.32,16.1}},rot={158.67,0,0},rot2={158.67,0,0}}},actors={{who="Mum",scale=1,at={k={{0,{-59.386,101.26,16.1,100.67}},{0.3,{-59.721,101.5,16.1,100.67}},{1,{-59.744,101.44,16.1,128.67}}}},pose={RA={k={{0,{66,4}},{0.35,{66,4}},{0.5,{12,6}},{1,{8,6}}}},LA={8,8},HU=2,face={f="hopeful",l="unsure"}}},{who="Boy",scale=0.75,at={k={{0,{-61.559,100.64,16.1,174.67}},{0.68,{-61.559,100.64,16.1,174.67}},{0.86,{-61.559,100.64,16.1,188.67}},{1,{-61.559,100.64,16.1,188.67}}}},pose={RA={58,-22},LA={12,6},HT={k={{0,0},{0.7,0},{0.86,14},{1,14}}},HU={f=4,l=8},face={f="scared",l="stunned"}}},{who="Town9",scale=1,at={k={{0,{-58.556,102.84,16.1,218.67}},{0.25,{-58.556,102.84,16.1,218.67}},{0.55,{-58.063,103,16.1,38.67}},{1,{-58.015,103.12,16.1,38.67}}}},pose={RA={8,5},LA={8,5},HU={k={{0,0},{0.15,-14},{0.3,0}}},face="calm"}},{who="School",scale=0.78,at={k={{0,{-62.389,97.968,16.1,80.67}},{0.38,{-62.196,99.562,16.1,84.67}},{1,{-62.186,99.589,16.1,88.67}}}},pose={BF={k={{0,2},{0.4,14},{0.65,14},{0.8,4}}},RA={k={{0,{10,4}},{0.4,{70,-10}},{0.65,{70,-10}},{0.8,{20,6}}}},LA={8,6},HT={k={{0,0},{0.65,0},{0.8,40},{1,40}}},face="sly"}},{who="Town1",scale=1,at={f={-57.291,102.78,16.1,-68.663},l={-57.191,102.88,16.1,-70.663}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-55.936,100.75,16.1,-76.433},l={-56.136,100.85,16.1,-66.433}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={6,5},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-55.712,98.573,16.1,-70.983},l={-55.712,98.673,16.1,-68.983}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={8,5},LA={8,5},face="calm"}},{who="Town4",scale=1,at={f={-53.435,96.156,16.1,-72.361},l={-53.235,96.256,16.1,-78.361}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town5",scale=1,at={f={-58.813,96.131,16.1,-60.05},l={-58.913,96.231,16.1,-54.05}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={7,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=5,set="hill",t0=5.859,cam={lens={-80.549,40.52,16.6},aim={-41.431,49.209,24},push=0.14,fov=40,roll=0,slide={0,0,0}},props={{name="gate",at={f={-70,40,14},l={-70,40,14}},rot={-74.042,0,0},rot2={-74.042,0,0},leaf={f=-98,l=-96}},{name="suitcase",on={"Win1","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="suitcase",on={"Win2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="suitcase",on={"Big","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="suitcase",on={"Small","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Win1",scale=1,at={f={-54.072,45.835,17.486,372.52},l={-52.136,46.345,17.873,372.52}},pose={gait={"walk",0.9},LA={4,6},face="solemn"}},{who="Win2",scale=1,at={f={-56.673,43.71,16.965,372.52},l={-54.729,44.183,17.354,372.52}},pose={gait={"walk",0.9},LA={4,6},face="solemn"}},{who="Big",scale=0.76,at={f={-62.063,42.609,15.887,372.52},l={-60.318,43.055,16.236,372.52}},pose={gait={"walk",1},LA={4,6},face="solemn"}},{who="Small",scale=0.56,at={k={{0,{-67.824,43.183,14.735,312.52}},{0.14,{-67.726,43.203,14.755,200.52}},{0.48,{-66.833,43.332,14.933,200.52}},{0.66,{-66.428,43.355,15.014,367.52}},{1,{-65.224,43.466,15.255,372.52}}}},pose={gait={"walk",1},RA={4,6},LA={k={{0,{10,10}},{0.45,{20,16}},{0.55,{80,20}},{1,{70,10}}}},face="worried"}}},flood=false,older=false,life=false},
{n=6,set="hill",t0=7.758,cam={lens={-80.273,33.006,17},aim={-69.739,39.087,17.6},push=0.12,fov=38,roll=0,slide={0,0,0}},props={{name="gate",at={f={-70,40,14},l={-70,40,14}},rot={-74.042,0,0},rot2={-74.042,0,0},leaf={k={{0,-50},{0.15,0},{0.22,-2},{0.3,0}}}}},actors={{who="Child",scale=0.68,at={k={{0,{-73.709,39.876,14,0}},{0.3,{-71.202,39.292,14,-42}},{0.72,{-71.202,39.292,14,-42}},{0.92,{-71.785,38.969,14,190}},{1,{-72.17,38.859,14,196}}}},pose={RA={k={{0,{30,6}},{0.3,{88,-14}},{0.72,{88,-14}},{0.85,{10,6}}}},LA={k={{0,{50,6}},{0.3,{86,52}},{0.72,{86,52}},{0.85,{10,6}}}},HT={k={{0,0},{0.35,12},{0.7,12},{0.85,0}}},HU={f=6,l=4},face="worried"}}},flood=false,older=false,life=false},
{n=7,set="square",t0=9.783,cam={lens={-81.6,98,19},aim={-69.8,91.4,18.8},push=0.12,fov=38,roll=0,slide={0,0,0}},props={{name="numbers",swing={"cards",5},at={f={-47.521,83.833,18.85},l={-47.521,83.833,18.85}},rot={246,0,0},rot2={246,0,0}},{name="drum",spin={"drum",200},at={f={-50.083,79.063,18.85},l={-50.083,79.063,18.85}},rot={246,0,0},rot2={246,0,0}},{name="umbrella",upright=true,on={"Town4","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Mum",scale=1,at={k={{0,{-69.345,92.051,16.1,174.78}},{0.34,{-69.345,92.051,16.1,174.78}},{0.6,{-69.37,92.005,16.1,130.78}},{0.75,{-69.37,92.005,16.45,210.78}},{1,{-69.37,92.005,16.45,216.78}}}},pose={LA={k={{0,{22,-4}},{0.12,{34,-10}},{0.3,{10,10}},{1,{10,10}}}},RA={k={{0,{8,10}},{0.32,{22,-4}},{0.45,{34,-10}},{0.62,{10,10}},{1,{10,10}}}},HU={k={{0,-16},{0.55,-16},{0.75,12},{1,12}}},face="hopeful"}},{who="Boy",scale=0.75,at={f={-71.915,91.143,16.1,136.78},l={-71.889,90.984,16.1,160.78}},pose={RA={50,-24},LA={40,-20},HT={f=-4,l=-14},HU=2,face="set"}},{who="Town1",scale=1,at={f={-65.558,91.857,16.1,-34.357},l={-65.658,91.957,16.1,-28.357}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={7,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-66.656,87.844,16.1,-17.334},l={-66.556,87.944,16.1,-19.334}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={9,5},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-64.145,88.237,16.1,-27.794},l={-64.345,88.337,16.1,-17.794}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={6,5},LA={8,5},face="calm"}},{who="Town4",scale=1,at={f={-64.063,84.286,16.1,-9.2329},l={-64.063,84.386,16.1,-7.2329}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town5",scale=1,at={f={-70.864,88.515,16.1,-13.342},l={-70.664,88.615,16.1,-19.342}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={10,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=8,set="square",t0=11.249,cam={lens={-66.9,90.6,18.9},aim={-70,87,18.9},push=0.1,fov=38,roll=1.5,slide={0,0,0.35}},props={{name="umbrella",upright=true,on={"Town2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="basket",at={f={-70.346,87.365,18.95},l={-70.346,87.365,18.91}},rot={200,0,0},rot2={210,0,-5}},{name="hand",card=true,cuff=true,at={f={-69.016,87.539,17},l={-69.314,87.796,18.15}},rot={"lens",-38},rot2={"lens",-14},pose={"hold","hold"}}},actors={{who="Mum",scale=1,at={f={-70.914,84.291,16.1,169.27},l={-70.806,84.198,16.1,209.27}},pose={RA={14,10},LA={14,10},HU=8,face="hopeful"}},{who="Pike",scale=1,at={f={-71.982,86.662,16.1,-70.73},l={-71.982,86.662,16.1,-62.73}},pose={LA={84,-4},RA={20,14},face="cross"}},{who="Town1",scale=1,at={f={-72.544,80.944,16.1,70.174},l={-72.544,81.044,16.1,72.174}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={8,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-74.202,81.052,16.1,62.835},l={-74.002,81.152,16.1,56.835}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-76.337,81.57,16.1,43.417},l={-76.437,81.67,16.1,49.417}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={7,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=9,set="square",t0=12.029,cam={lens={-65.8,88.8,19.6},aim={-70,85.8,19.9},push=0.2,fov=38,roll=1.5,slide={0,0,0}},props={{name="umbrella",upright=true,on={"Town2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="basket",at={f={-70.092,85.174,19.75},l={-70.092,85.174,19.75}},rot={210,-12,0},rot2={218,-9,0}},{name="hand",cuff=true,at={k={{0,{-69.357,85.35,19.9}},{0.12,{-69.357,85.35,19.9}},{0.4,{-68.663,84.894,19.5}}}},rot={"lens",-80},rot2={"lens",-80},pose={k={{0,"hold"},{0.06,"open"}}}},{name="card",at={k={{0,{-69.786,85.433,20.2}},{0.16,{-69.565,85.813,19.2}},{0.52,{-69.565,85.813,19.2}},{0.75,{-70.291,85.797,19.5}},{1,{-70.634,85.933,19.35}}}},rot={"lens",8},rot2={"lens",-6}}},actors={{who="Pike",scale=1,at={k={{0,{-72.241,84.742,16.1,-64.46}},{0.35,{-72.224,84.718,16.1,11.54}},{1,{-72.022,84.779,16.1,27.54}}}},pose={LA={74,2},RA={k={{0,{20,16}},{0.4,{30,10}},{0.62,{60,-20}},{1,{70,-10}}}},BF={k={{0,0},{0.45,12},{0.65,14},{1,6}}},HU={k={{0,0},{0.45,-18},{1,-12}}},face={k={{0,"cross"},{0.5,"puzzled"}}}}},{who="Kid1",scale=0.7,at={f={-74.086,84.916,16.1,-4.46},l={-74.086,84.916,16.1,-4.46}},pose={RA={70,0},LA={20,6},face="calm"}},{who="Kid2",scale=0.58,at={f={-73.093,81.806,16.1,65.54},l={-73.093,81.806,16.1,65.54}},pose={RA={80,0},LA={20,6},face="calm"}},{who="Town1",scale=1,at={f={-73.637,80.846,16.1,65.052},l={-73.537,80.946,16.1,63.052}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={9,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-75.479,80.845,16.1,48.557},l={-75.679,80.945,16.1,58.557}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-77.696,83.088,16.1,32.548},l={-77.696,83.188,16.1,34.548}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={8,5},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=10,set="square",t0=13.275,cam={lens={-67.2,89.9,20.3},aim={-70.4,85.4,20.65},push=0.22,fov=34,roll=1.5,slide={0,0,0}},props={{name="umbrella",upright=true,on={"Town3","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="card",at={k={{0,{-70.72,85.532,19.5}},{0.35,{-71.016,85.497,20.3}},{1,{-71.066,85.409,20.35}}}},rot={"lens",14},rot2={"lens",-10}}},actors={{who="Pike",scale=1,at={f={-70.932,84.456,16.1,60.58},l={-71.026,84.277,16.1,64.58}},pose={BF={k={{0,8},{0.25,-4},{1,-6}}},HU={k={{0,-10},{0.25,5},{1,7}}},RA={f={40,10},l={60,20}},LA={f={80,6},l={120,18}},face={k={{0,"stunned"},{0.24,"scream"}}}}},{who="Town1",scale=1,at={f={-72.341,80.058,16.1,60.3},l={-72.541,80.158,16.1,70.3}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={6,5},LA={8,5},face="calm"}},{who="Town2",scale=1,at={f={-75.416,81.018,16.1,42.995},l={-75.416,81.118,16.1,44.995}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={8,5},LA={8,5},face="calm"}},{who="Town3",scale=1,at={f={-74.921,78.212,16.1,60.029},l={-74.721,78.312,16.1,54.029}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={f={62,0},l={66,0}},LA={8,5},face="calm"}}},flood=false,older=false,life=false},
{n=11,set="square",t0=14.253,cam={lens={-67,92,19.4},aim={-70.6,85.4,19.4},push=-0.13,fov=38,roll=0,slide={0,0,0}},props={{name="card",at={f={-70.322,86.18,17.7},l={-70.322,86.18,17.7}},rot={"lens",10},rot2={"lens",10}}},actors={{who="Pike",scale=1,at={f={-71.214,84.275,16.1,61.39},l={-71.244,84.291,16.1,67.39}},pose={BF={k={{0,4},{0.35,14},{1,14}}},RA={f={40,24},l={56,4}},LA={f={40,24},l={56,4}},HU=-6,BT={f=-6,l=8},face="tears"}},{who="Kid1",scale=0.7,at={f={-69.19,85.335,16.1,101.39},l={-69.85,85.239,16.1,87.39}},pose={BF={f=0,l=4},RA={20,10},LA={50,-10},HT={f=0,l=-6},HU={f=6,l=10},face="cry"}},{who="Kid2",scale=0.58,at={f={-71.325,86.727,16.1,21.39},l={-71.028,86.109,16.1,35.39}},pose={RA={50,-10},LA={20,10},HT={f=0,l=6},HU={f=6,l=10},face="cry"}},{who="Town1",scale=1,at={f={-70.845,80.998,16.1,78.411},l={-70.945,81.098,16.1,84.411}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={f={64,-18},l={74,-8}},LA={f={64,-18},l={74,-8}},face="calm"}},{who="Town2",scale=1,at={f={-74.379,82.356,16.1,41.766},l={-74.279,82.456,16.1,39.766}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={f={64,-18},l={74,-8}},LA={f={64,-18},l={74,-8}},face="calm"}},{who="Town3",scale=1,at={f={-72.871,79.255,16.1,62.943},l={-73.071,79.355,16.1,72.943}},pose={HT={f=-8,l=10},BT={f=-3,l=4},RA={f={64,-18},l={74,-8}},LA={f={64,-18},l={74,-8}},face="calm"}},{who="Town4",scale=1,at={f={-74.806,79.741,16.1,52.481},l={-74.806,79.841,16.1,54.481}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={f={64,-18},l={74,-8}},LA={f={64,-18},l={74,-8}},face="calm"}},{who="Town5",scale=1,at={f={-75.14,77.076,16.1,64.059},l={-74.94,77.176,16.1,58.059}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={f={64,-18},l={74,-8}},LA={f={64,-18},l={74,-8}},face="calm"}}},flood=false,older=false,life=false},
{n=12,set="square",t0=15.364,cam={lens={-44.5,69.4,20},aim={-35.4,50.6,23},push=0.1,fov=38,roll=0,slide={0,0,0}},props={{name="suitcase",on={"Pike","L"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="suitcase",on={"Kid1","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Mum",scale=1,at={f={-43.154,63.83,16.1,329.83},l={-43.02,63.562,16.1,329.83}},pose={RA={14,0},LA={14,0},HU={f=0,l=12},HT={f=0,l=8},face="unsure"}},{who="Pike",scale=1,at={k={{0,{-36.604,49.55,22.028,60}},{0.25,{-36.422,49.602,22.07,150}},{0.76,{-36.422,49.602,22.07,150}},{1,{-36.12,49.688,22.14,30}}}},pose={RA={k={{0,{6,6}},{0.3,{6,6}},{0.42,{78,22}},{0.78,{78,22}},{1,{10,6}}}},LA={6,6},HU=-4,face="flat"}},{who="Kid1",scale=0.7,at={f={-32.408,51.582,23.05,16},l={-30.593,52.101,23.47,16}},pose={gait={"walk",1},RA={4,6},LA={4,6},face="calm"}},{who="Kid2",scale=0.58,at={f={-33.424,49.419,22.7,16},l={-31.912,49.851,23.05,16}},pose={gait={"walk",1.1},RA={4,6},LA={4,6},face="calm"}}},flood=false,older=false,life=false},
{n=13,set="square",t0=16.914,cam={lens={-60.4,88,20.6},aim={-64,92.4,20.3},push=0.16,fov=36,roll=0,slide={0,0,0}},props={{name="umbrella",upright=true,on={"Town1","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="umbrella",upright=true,on={"Town3","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Mum",scale=1,at={k={{0,{-65.363,93.759,16.1,239.29}},{0.3,{-65.342,93.777,16.1,315.29}},{1,{-65.255,93.718,16.1,321.29}}}},pose={BF={k={{0,0},{0.3,8},{1,10}}},RA={k={{0,{10,6}},{0.45,{20,4}},{0.62,{80,-34}},{1,{84,-36}}}},LA={10,8},HU={k={{0,0},{0.3,-8},{1,-10}}},face="smile_talk"}},{who="Boy",scale=0.75,at={f={-62.995,92.467,16.1,471.29},l={-62.995,92.467,16.1,471.29}},pose={RA={6,5},LA={6,5},HU=18,HT=8,face="unsure"}},{who="Town1",scale=1,at={f={-71.384,98.394,16.1,175.07},l={-71.384,98.494,16.1,177.07}},pose={HT={f=0,l=0},BT={f=-1,l=2},RA={f={62,0},l={66,0}},LA={8,5},face="calm",gait={"walk",0.8}}},{who="Town2",scale=1,at={f={-70.925,101.35,16.1,-171.94},l={-70.725,101.45,16.1,-177.94}},pose={HT={f=8,l=-10},BT={f=1,l=0},RA={10,5},LA={8,5},face="calm",gait={"walk",0.8}}},{who="Town3",scale=1,at={f={-70.819,104.03,16.1,-170.15},l={-70.919,104.12,16.1,-164.15}},pose={HT={f=-4,l=5},BT={f=-2,l=3},RA={f={62,0},l={66,0}},LA={8,5},face="calm",gait={"walk",0.8}}},{who="Town4",scale=1,at={f={-74.589,103.52,16.1,-165.12},l={-74.489,103.62,16.1,-167.12}},pose={HT={f=4,l=-5},BT={f=0,l=1},RA={9,5},LA={8,5},face="calm",gait={"walk",0.8}}}},flood=false,older=false,life=false},
{n=14,set="square",t0=17.914,cam={lens={-79,90.4,19.1},aim={-70.4,92,18.9},push=0,fov=38,roll=0,slide={-1.9,-0.35,0}},props={},actors={{who="Mum",scale=1,at={f={-67.938,93.267,16.1,198.54},l={-70.376,92.706,16.1,198.54}},pose={gait={"walk",1.3},RA={8,6},LA={34,14},HU=2,face="wistful"}},{who="Boy",scale=0.75,at={f={-68.361,91.168,16.1,194.54},l={-70.87,90.987,16.1,194.54}},pose={gait={"walk",1.6},RA={50,14},LA={10,6},BT={k={{0,0},{0.6,0},{1,16}}},HT={k={{0,6},{0.6,6},{1,50}}},face="puzzled"}}},flood=false,older=false,life=false},
{n=15,set="square",t0=18.601,cam={lens={-60.6,69,19.4},aim={-55.6,69.2,19.35},push=0.1,fov=34,roll=0,slide={0,0,0}},props={},actors={{who="Boy",scale=0.75,at={f={-54.606,69.26,16.1,174.29},l={-54.605,69.24,16.1,192.29}},pose={HU={k={{0,16},{0.45,16},{0.8,4},{1,4}}},HT={k={{0,-20},{0.45,-20},{0.85,30},{1,32}}},BF={f=3,l=-2},RA={10,5},LA={6,5},face={k={{0,"puzzled"},{0.55,"worried"}}}}},{who="Mum",scale=1,at={f={-54.906,71.773,16.1,352.29},l={-54.908,71.823,16.1,352.29}},pose={RA={8,6},LA={6,6},face="wistful"}}},flood=false,older=false,life=false},
{n=16,set="street",t0=19.372,cam={lens={24.5,24.8,4},aim={0,2.6,6.2},push=0.14,fov=44,roll=0,slide={0,0,0}},props={{name="board",swing={"plate",9},at={f={12.921,11.517,0},l={12.921,11.517,0}},rot={-215.82,0,0},rot2={-215.82,0,0}}},actors={{who="Mum",scale=1,at={k={{0,{12.881,15.284,0,214.18}},{0.45,{10.969,13.82,0,218.18}},{0.75,{10.447,13.502,0,72.18}},{1,{10.447,13.502,0,66.18}}}},pose={RA={8,6},LA={k={{0,{8,6}},{0.5,{10,8}},{0.8,{60,24}},{1,{60,24}}}},gait={"walk",1.1},HU=2,face="proud"}},{who="Boy",scale=0.75,at={f={13.971,17.655,0,226.18},l={12.103,16.143,0,226.18}},pose={gait={"walk",1.4},RA={6,5},LA={6,5},HU={f=-6,l=8},face="unsure"}}},flood=false,older=false,life=false},
{n=17,set="street",t0=20.321,cam={lens={21.6,6.8,4.9},aim={13.6,0.4,5},push=0.09,fov=38,roll=0,slide={0,0,0}},props={{name="board",swing={"plate",7},back=true,at={f={13.036,0.217,0},l={13.036,0.217,0}},rot={-45.34,0,0},rot2={-45.34,0,0}}},actors={{who="Mum",scale=1,at={f={14.215,-2.218,0,100.66},l={13.952,-1.729,0,100.66}},pose={RA={8,6},LA={k={{0,{60,0}},{0.28,{96,6}},{0.42,{80,4}},{1,{92,6}}}},BF={f=0,l=6},HT={f=0,l=6},HU=2,face="proud"}}},flood=false,older=false,life=false},
{n=18,set="street",t0=21.355,cam={lens={13.4,-11.9,3.7},aim={0,-13.9,3.35},push=0.12,fov=38,roll=0,slide={0,0,0}},props={{name="box",at={f={-2.439,-11.454,0.5},l={-2.439,-11.454,0.5}},rot={-261.51,0,0},rot2={-261.51,0,0}}},actors={{who="Mum",scale=1,at={k={{0,{0.063,-13.313,0,68.49}},{0.35,{0.07,-13.365,0,22.49}},{1,{0.07,-13.365,0,18.49}}}},pose={RA={k={{0,{30,-20}},{0.45,{86,58}},{1,{86,62}}}},LA={10,10},face="proud"}},{who="Boy",scale=0.75,at={f={2.477,-11.881,0,-21.51},l={2.662,-11.759,0,-17.51}},pose={RA={8,6},LA={8,6},HT={f=-10,l=-14},HU=2,face="unsure"}}},flood=false,older=false,life=false},
{n=19,set="kitchen",t0=22.058,cam={lens={199,7.5,4},aim={200.15,-8,3.4},push=0.22,fov=52,roll=1.5,slide={0,0,0}},props={{name="box",at={f={193.6,-4.4,0},l={193.6,-4.4,0}},rot={12,0,0},rot2={12,0,0}}},actors={{who="Boy",scale=0.75,at={f={199.19,-6.123,0,134.24},l={199.49,-2.893,0,126.24}},pose={gait={"walk",1.6},BF={f=0,l=-10},RA={f={40,8},l={60,24}},LA={f={40,8},l={56,24}},HT={f=14,l=4},face="scared"}}},flood=false,older=false,life=false,outside={1,2.3},table={3.9,1.9}},
{n=20,set="kitchen",t0=22.821,cam={lens={196.6,-4.7,0.95},aim={201.95,-8,0.9},push=0.2,fov=42,roll=1.5,slide={0,0,0}},props={{name="slipper",at={f={201.09,-7.334,0.05},l={199.02,-6.495,0.24}},rot={30,0,0},rot2={75,0,6}},{name="mat",at={f={201.95,-6.9,0.1},l={201.95,-6.9,0.1}},rot={0,0,0},rot2={6,12,0}}},actors={{who="Boy",scale=0.75,at={f={201.99,-8.529,0,168.33},l={202.1,-9.877,0,168.33}},pose={gait={"walk",1.6},RA={150,20},LA={150,20},face="scared"}}},flood=false,older=false,life=false,water={0.05,0.26},outside={2.2,2.3},table={3,4.6}},
{n=21,set="kitchen",t0=23.652,cam={lens={202.7,-4.4,1.6},aim={202.6,8,2.9},push=-0.22,fov=54,roll=1.5,slide={0,0,0}},props={{name="chair",at={f={202.37,3.298,0},l={202.37,3.298,0}},rot={0,0,0},rot2={0,0,0}},{name="box",at={f={207,1.8,0.4},l={206,1,0.5}},rot={12,0,0},rot2={50,0,4}},{name="slipper",at={f={201.3,-1.6,0.42},l={202,-1,0.45}},rot={75,0,0},rot2={75,0,0}},{name="torch",beam=true,on={"Mum","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Boy",scale=0.75,at={k={{0,{202.73,0.6,0,270.46}},{0.4,{202.44,2.598,0,274.46}},{0.62,{202.37,3.298,2,274.46}},{1,{202.37,3.298,2,270.46}}}},pose={gait={"walk",1.8},RA={f={30,20},l={50,40}},LA={f={30,20},l={50,40}},face="stunned"}},{who="Mum",scale=1,at={f={203.9,11.6,0,-90},l={203.8,7.6,0,-92}},pose={gait={"walk",1.7},RA={74,0},LA={30,26},BF=6,face="set"}}},flood=false,older=false,life=false,water={0.4,0.5},outside={2.4,2.4},table={-1,1}},
{n=22,set="kitchen",t0=24.304,cam={lens={202.9,7.6,3.9},aim={201,-2.4,4.2},push=0.22,fov=48,roll=1.5,slide={0,0,0}},props={{name="chair",at={f={204.6,-3.4,0.6},l={204.6,-3.4,0.6}},rot={190,20,0},rot2={210,80,0}},{name="torch",beam=true,turn=-38,on={"Boy","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="slipper",at={f={200.6,1.726,1.45},l={201,2.261,1.5}},rot={20,0,0},rot2={20,0,0}}},actors={{who="Mum",scale=1,at={f={200.74,-3.796,0,79.24},l={201.3,-1.054,0,79.24}},pose={gait={"walk",1.7},RA={-24,18},LA={-24,18},BF=12,HU=8,face="set"}},{who="Boy",scale=0.75,at={f={200.54,-4.828,2.3,79.24},l={201.11,-2.086,2.35,79.24}},pose={RA={92,8},LA={92,8},RL=56,LL=56,BF=8,HU=4,HT={f=0,l=14},face="scared"}}},flood=false,older=false,life=false,water={1.4,1.5},outside={2.6,2.6},table={-0.6,0.4}},
{n=23,set="roofnight",t0=24.999,cam={lens={13,1.9,23.9},aim={-6,2.4,21.6},push=0.2,fov=44,roll=1.5,slide={0,0,0}},props={{name="torch",beam=true,on={"Town1","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="torch",beam=true,on={"Town2","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="torch",beam=true,on={"Town3","R"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}}},actors={{who="Boy",scale=0.75,at={k={{0,{0,2.7,17.4,30}},{0.35,{-0.2,2.2,18.8,30}},{0.7,{-0.8,1.6,19.8,24}},{1,{-1,1.4,19.9,20}}}},pose={BF={k={{0,10},{0.4,40},{0.75,70},{1,74}}},RL={f=0,l=-60},LL={f=0,l=-60},RA={f={150,10},l={165,10}},LA={f={130,10},l={150,10}},HU={f=10,l=40},face="scared"}},{who="Mum",scale=1,at={k={{0,{0.2,3.4,13.4,60}},{0.6,{0.2,3.3,14.2,50}},{1,{0.2,3.2,15.2,30}}}},pose={RA={158,6},LA={158,6},HU=20,face="set"}},{who="Town1",scale=1,at={f={-16,2.6,16.4,60},l={-16,2.4,17.6,40}},pose={RA={150,16},LA={60,20},face="calm"}},{who="Town2",scale=1,at={f={-32,2.6,16.4,60},l={-32,2.4,17.6,40}},pose={RA={150,16},LA={60,20},face="calm"}},{who="Town3",scale=1,at={f={-48,2.6,16.4,60},l={-48,2.4,17.6,40}},pose={RA={150,16},LA={60,20},face="calm"}}},flood=true,older=false,life=false},
{n=24,set="roof",t0=26.271,cam={lens={11.4,5.4,24.1},aim={-9,-2.6,22.4},push=-0.2,fov=44,roll=1.5,slide={0,0,0}},props={{name="kettle",at={f={-20,0.6,24.6},l={-23.4,0.6,24.8}},rot={0,0,0},rot2={0,0,0}},{name="floatdoor",at={f={-14,15,14.1},l={-10,14,14.1}},rot={20,0,0},rot2={20,0,0}}},actors={{who="Mum",scale=1,at={f={-1.6,0.35,22.6,56},l={-1.6,0.35,21.3,66}},pose={sit=1,RL={f=30,l=52},LL={f=30,l=52},RA={f={40,20},l={30,4}},LA={f={40,20},l={30,4}},HT={f=-10,l=0},face="tired_talk"}},{who="Boy",scale=0.75,at={f={1.7,0.35,21.3,72},l={1.7,0.35,21.3,72}},pose={RA={26,0},LA={26,0},HT={f=14,l=0},BF={f=12,l=4},blanket=1,face="stunned",sit=1,RL=52,LL=52}},{who="Town1",scale=1,at={f={-13.2,0.35,22.1,90},l={-13.2,0.35,22.1,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town2",scale=1,at={f={-17.6,0.35,22.1,102},l={-17.6,0.35,22.1,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town3",scale=1,at={f={-31,0.35,22.8,114},l={-31,0.35,22.8,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town4",scale=1,at={f={-35,0.35,22.8,78},l={-35,0.35,22.8,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town5",scale=1,at={f={-50,0.35,21.6,90},l={-50,0.35,21.6,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town6",scale=1,at={f={-62.4,0.35,20.6,102},l={-62.4,0.35,20.6,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}}},flood=true,older=true,life=false},
{n=25,set="roof",t0=27.351,cam={lens={19.5,7,15.7},aim={6,-5.3,15.3},push=0.12,fov=42,roll=0,slide={0,0,0}},props={{name="chair",at={k={{0,{9.6,-5.9,12}},{0.36,{7.4,-6.9,12.1}},{0.5,{7.8,-7,12.1}},{1,{7.6,-7.1,12.05}}}},rot={205,24,10},rot2={196,14,-8}},{name="floatdoor",at={f={-6,-24,14.1},l={-3,-23.6,14.1}},rot={50,0,0},rot2={50,0,0}}},actors={},flood=true,older=true,life=false},
{n=26,set="roof",t0=28.171,cam={lens={3.4,9.9,24.2},aim={-0.15,0.3,23.8},push=0.09,fov=38,roll=0,slide={0,0,0}},props={},actors={{who="Mum",scale=1,at={f={-1.5,0.35,21.3,82},l={-1.5,0.35,21.3,82}},pose={RA={f={30,0},l={40,34}},LA={f={26,0},l={40,-10}},BT={f=-8,l=6},BF={f=0,l=5},HU=-3,HT={f=4,l=8},blanket=1,face="tired",sit=1,RL=52,LL=52}},{who="Boy",scale=0.75,at={f={1.2,0.35,21.3,96},l={0.8,0.35,21.3,100}},pose={RA={28,0},LA={28,0},HT={f=18,l=30},HU={f=10,l=18},blanket=1,face="stunned",sit=1,RL=52,LL=52}},{who="Town1",scale=1,at={f={-13.2,0.35,22.1,102},l={-13.2,0.35,22.1,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town2",scale=1,at={f={-17.6,0.35,22.1,114},l={-17.6,0.35,22.1,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town3",scale=1,at={f={-31,0.35,22.8,78},l={-31,0.35,22.8,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town4",scale=1,at={f={-35,0.35,22.8,90},l={-35,0.35,22.8,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town5",scale=1,at={f={-50,0.35,21.6,102},l={-50,0.35,21.6,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town6",scale=1,at={f={-62.4,0.35,20.6,114},l={-62.4,0.35,20.6,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}}},flood=true,older=true,life=false},
{n=27,set="roof",t0=29.031,cam={lens={5.2,10.4,24},aim={-0.45,0.2,23.9},push=-0.13,fov=40,roll=0,slide={0,0,0}},props={},actors={{who="Mum",scale=1,at={f={-1.7,0.35,21.3,86},l={-1.7,0.35,21.3,70}},pose={RA={k={{0,{50,4}},{0.2,{108,26}},{1,{110,28}}}},LA={28,4},BT={k={{0,12},{0.2,2},{1,0}}},HT={f=6,l=14},HU=4,face="tired_talk",sit=1,RL=52,LL=52}},{who="Boy",scale=0.75,at={f={1.7,0.35,21.3,92},l={1.7,0.35,21.3,74}},pose={RA={28,2},LA={28,2},HT={k={{0,24},{0.45,6},{1,0}}},BT={f=6,l=-10},blanket=1,face="worried",sit=1,RL=52,LL=52}},{who="Town1",scale=1,at={f={-13.2,0.35,22.1,114},l={-13.2,0.35,22.1,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town2",scale=1,at={f={-17.6,0.35,22.1,78},l={-17.6,0.35,22.1,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town3",scale=1,at={f={-31,0.35,22.8,90},l={-31,0.35,22.8,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town4",scale=1,at={f={-35,0.35,22.8,102},l={-35,0.35,22.8,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town5",scale=1,at={f={-50,0.35,21.6,114},l={-50,0.35,21.6,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town6",scale=1,at={f={-62.4,0.35,20.6,78},l={-62.4,0.35,20.6,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}}},flood=true,older=true,life=false},
{n=28,set="flooded hill",t0=29.851,cam={lens={-81.015,34.146,17.2},aim={-69.354,39.561,17.7},push=0.12,fov=38,roll=0,slide={0,0,0}},props={{name="gate",at={f={-70,40,14},l={-70,40,14}},rot={-74.042,0,0},rot2={-74.042,0,0},leaf={k={{0,0},{0.3,1.5},{0.5,-1},{0.7,1.5},{1,0}}}}},actors={{who="Kid1",scale=0.7,at={k={{0,{-68.674,39.911,14.2,206}},{0.45,{-68.915,39.842,14.2,204}},{1,{-68.915,39.842,14.2,204}}}},pose={RA={88,6},LA={88,6},BF={k={{0,0},{0.4,0},{0.55,10},{1,10}}},HU={f=2,l=-10},pyjamas=1,face="curious"}},{who="Kid2",scale=0.58,at={k={{0,{-69.19,41.532,14.2,206}},{0.12,{-69.382,41.477,15.2,206}},{1,{-69.382,41.477,15.2,206}}}},pose={RA={92,6},LA={k={{0,{92,6}},{0.78,{92,6}},{0.9,{62,6}},{1,{62,6}}}},HU={k={{0,0},{0.75,0},{0.9,-14},{1,-14}}},pyjamas=1,face="curious"}}},flood=true,older=false,life=false},
{n=29,set="flooded hill",t0=31.331,cam={lens={4.4,36,43.2},aim={0.1,45.4,43.3},push=0.22,fov=38,roll=0,slide={0,0,0}},props={{name="mug",upright=true,on={"PikeHome","L"},at={f={0,0,0},l={0,0,0}},rot={0,0,0},rot2={0,0,0}},{name="basket",at={f={4.1,44.1,43.55},l={4.1,44.1,43.55}},rot={20,0,0},rot2={20,0,0}}},actors={{who="PikeHome",scale=1,at={f={-0.3,46.9,39,-80},l={-0.2,45.9,39,-72}},pose={gait={"walk",0.8},RA={k={{0,{150,6}},{0.25,{158,34}},{0.45,{152,0}},{0.7,{158,34}},{1,{152,4}}}},LA={64,-4},BT={f=-8,l=8},HU={f=0,l=-4},face="cheerful"}}},flood=true,older=false,life=false},
{n=30,set="roof",t0=32.671,cam={lens={0,-16.2,24.5},aim={0,20,28.4},push=0.14,fov=34,roll=0,slide={0,0,0}},props={},actors={{who="Mum",scale=1,at={f={-1.45,0.35,21.3,90},l={-1.45,0.35,21.3,90}},pose={LA={20,6},RA={k={{0,{30,6}},{0.45,{30,6}},{1,{150,4}}}},HU=6,face="polite",sit=1,RL=52,LL=52}},{who="Boy",scale=0.75,at={f={1.35,0.35,21.3,90},l={1.35,0.35,21.3,90}},pose={RA={20,6},LA={20,6},HT={f=30,l=66},BF={f=0,l=12},blanket=1,face="unsure",sit=1,RL=52,LL=52}},{who="PikeHome",scale=1,at={f={0,45.4,39,-90},l={0,45.4,39,-90}},pose={RA={f={130,10},l={160,40}},LA={60,4},BT={f=-6,l=8},face="cheerful"}}},flood=true,older=false,life=false},
{n=31,set="roof",t0=33.291,cam={lens={9.4,12.4,24.6},aim={-0.4,0.4,23.2},push=0.12,fov=38,roll=0,slide={0,0,0}},props={{name="stove",at={f={4.4,2.7,19.3},l={4.4,2.7,19.3}},rot={40,0,0},rot2={40,0,0}}},actors={{who="Mum",scale=1,at={f={-1.9,0.35,21.3,74},l={-1.9,0.35,21.3,74}},pose={BF={f=6,l=-6},RA={k={{0,{140,24}},{0.3,{146,40}},{0.6,{140,20}},{1,{146,38}}}},LA={24,4},HU=6,face="polite",sit=1,RL=52,LL=52}},{who="Boy",scale=0.75,at={k={{0,{2,0.35,21.3,74}},{0.33,{2,0.35,21.85,74}},{0.55,{2,0.35,21.8,74}},{0.72,{2,0.35,21.3,74}},{1,{2,0.35,21.3,74}}}},pose={sit=1,RL={k={{0,52},{0.33,34},{0.55,36},{0.72,52}}},LL={k={{0,52},{0.33,34},{0.55,36},{0.72,52}}},RA={k={{0,{24,6}},{0.35,{92,10}},{0.52,{88,10}},{0.72,{24,4}},{1,{24,4}}}},LA={24,4},HU={f=6,l=0},face="guilty"}},{who="Town1",scale=1,at={f={-13.2,0.35,22.1,90},l={-13.2,0.35,22.1,90}},pose={sit=1,RL=52,LL=52,RA={f={120,10},l={150,20}},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town2",scale=1,at={f={-17.6,0.35,22.1,102},l={-17.6,0.35,22.1,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town3",scale=1,at={f={-31,0.35,22.8,114},l={-31,0.35,22.8,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town4",scale=1,at={f={-35,0.35,22.8,78},l={-35,0.35,22.8,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town5",scale=1,at={f={-50,0.35,21.6,90},l={-50,0.35,21.6,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town6",scale=1,at={f={-62.4,0.35,20.6,102},l={-62.4,0.35,20.6,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}}},flood=true,older=true,life=true},
{n=32,set="roof",t0=34.511,cam={lens={4.3,6.2,23.75},aim={1.35,0.5,23.6},push=0.08,fov=34,roll=0,slide={0,0,0}},props={},actors={{who="Boy",scale=0.75,at={f={1.8,0.35,21.3,72},l={1.6,0.35,21.3,76}},pose={BF={k={{0,4},{0.4,10},{0.75,8},{1,0}}},HT={k={{0,0},{0.4,24},{0.7,22},{1,8}}},HU={f=0,l=3},RA={24,4},LA={24,4},face={k={{0,"unsure"},{0.6,"guilty"}}},sit=1,RL=52,LL=52}},{who="Mum",scale=1,at={f={-0.95,0.35,21.3,82},l={-0.95,0.35,21.3,82}},pose={RA={f={46,-10},l={54,-4}},LA={30,4},BT={f=-4,l=6},blanket=1,face="tired",sit=1,RL=52,LL=52}},{who="Town1",scale=1,at={f={-13.2,0.35,22.1,102},l={-13.2,0.35,22.1,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town2",scale=1,at={f={-17.6,0.35,22.1,114},l={-17.6,0.35,22.1,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town3",scale=1,at={f={-31,0.35,22.8,78},l={-31,0.35,22.8,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town4",scale=1,at={f={-35,0.35,22.8,90},l={-35,0.35,22.8,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town5",scale=1,at={f={-50,0.35,21.6,102},l={-50,0.35,21.6,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town6",scale=1,at={f={-62.4,0.35,20.6,114},l={-62.4,0.35,20.6,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}}},flood=true,older=true,life=true},
{n=33,set="roof",t0=35.331,cam={lens={5,14.2,24.1},aim={-0.15,0.4,22.8},push=0.14,fov=38,roll=0,slide={0,0,0}},props={{name="stove",at={f={4.6,2.9,19.2},l={4.6,2.9,19.2}},rot={140,0,0},rot2={140,0,0}}},actors={{who="Mum",scale=1,at={f={-1.9,0.35,21.3,80},l={-1.6,0.35,21.3,78}},pose={RA={k={{0,{18,0}},{0.15,{26,-4}},{0.24,{20,4}},{0.42,{92,56}},{1,{92,58}}}},LA={24,4},BF={k={{0,4},{0.25,4},{0.45,-4},{1,-4}}},HT={k={{0,-4},{0.4,-4},{0.6,-14},{1,-14}}},face="wistful",sit=1,RL=52,LL=52}},{who="Boy",scale=0.75,at={k={{0,{2,0.35,21.3,78}},{0.3,{2,0.35,21.3,78}},{0.46,{1.35,0.35,21.3,82}},{1,{1.3,0.35,21.3,82}}}},pose={RA={30,2},LA={20,4},BF={k={{0,2},{0.45,4},{0.65,9},{1,9}}},HT={k={{0,0},{0.12,30},{0.34,30},{0.52,-14},{1,-16}}},HU={k={{0,0},{0.12,-10},{0.34,-10},{0.52,-20},{1,-22}}},face="guilty",sit=1,RL=52,LL=52}},{who="Town1",scale=1,at={f={-13.2,0.35,22.1,114},l={-13.2,0.35,22.1,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town2",scale=1,at={f={-17.6,0.35,22.1,78},l={-17.6,0.35,22.1,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town3",scale=1,at={f={-31,0.35,22.8,90},l={-31,0.35,22.8,90}},pose={sit=1,RL=52,LL=52,RA={42,-6},LA={30,-6},HT={f=-4,l=7},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town4",scale=1,at={f={-35,0.35,22.8,102},l={-35,0.35,22.8,102}},pose={sit=1,RL=52,LL=52,RA={50,-6},LA={30,-6},HT={f=2,l=2},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town5",scale=1,at={f={-50,0.35,21.6,114},l={-50,0.35,21.6,114}},pose={sit=1,RL=52,LL=52,RA={58,-6},LA={30,-6},HT={f=8,l=-3},BF={f=2,l=8},blanket=1,face="calm"}},{who="Town6",scale=1,at={f={-62.4,0.35,20.6,78},l={-62.4,0.35,20.6,78}},pose={sit=1,RL=52,LL=52,RA={34,-6},LA={30,-6},HT={f=-10,l=12},BF={f=2,l=8},blanket=1,face="calm"}}},flood=true,older=true,life=true}}}
-- Raffle driver: the 33 shots on the real rigs. build_all.py puts OSCam, Moods, PL (player.lua), DATA (shots_data.json), IDS (faces)
-- in front of this file and writes RaffleShots.lua. Same calls as Memory Shop: count / cuts / frame(i) / tile / finish, ACTORS, PROPS.
-- Plain Lua 5.1 on purpose: test_driver.py plays every shot of the finished file on a pretend Roblox before Studio is free.
local SS = game:GetService("ServerStorage")
local V3, CF, ANG, rad, sin, cos = Vector3.new, CFrame.new, CFrame.Angles, math.rad, math.sin, math.cos
local cam = workspace.CurrentCamera
local FPS, S, END = 30, DATA.shots, DATA.END
local FAR = CF(0, -950, 0)
local function rgb(a, b, c) return Color3.fromRGB(a, b, c) end
local function folder(n) local f = workspace:FindFirstChild(n); if not f then f = Instance.new("Folder"); f.Name = n; f.Parent = workspace end; return f end
local A, P = folder("RFActors"), folder("RFProps")
local function box(par, name, size, col, mat, shape) local q = Instance.new("Part"); q.Name = name; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; if shape then q.Shape = shape end; q.Size = size; q.Color = col; q.Material = mat or Enum.Material.SmoothPlastic; q.CFrame = FAR; q.Parent = par; return q end
local BALL, CYL = Enum.PartType.Ball, Enum.PartType.Cylinder

---------------------------------------------------------------- people
local function master(who, n)                                                               -- who wears what, by shot (cast.md)
  if who == "Boy" then return n >= 19 and "Boy_pj" or "Boy" end
  if who == "Mum" then return n >= 21 and "Mum_night" or "Mum" end
  if who == "Kid1" or who == "Kid2" then return n >= 28 and who .. "_pj" or who end
  if who:sub(1, 4) == "Town" then local i = (tonumber(who:sub(5)) - 1) % 3 + 1; return "Town" .. ("ABC"):sub(i, i) end
  return who
end
local FACEOF = { PikeHome = "Pike", Win1 = "Win", Win2 = "Win", Big = "Win", Boy_pj = "Boy", Mum_night = "Mum", Kid1_pj = "Kid1", Kid2_pj = "Kid2" }
local RIGS, used = {}, {}
local function actor(who, n, scale)
  local m = master(who, n); local key = who .. (m ~= who and "_" .. m or ""); local r = RIGS[key]
  if not r then
    local src = SS.RF_Cast:FindFirstChild(m); if not src then error("no cast master " .. m) end
    local old = A:FindFirstChild(key); if old then old:Destroy() end
    r = src:Clone(); r.Name = key; r:ScaleTo(scale); r.Parent = A; r:SetAttribute("Master", m)
    for _, p in ipairs(r:GetDescendants()) do if p:IsA("BasePart") then p.Anchored = true end end
    RIGS[key] = r
  end
  used[r] = true; return r
end
local LINKS = {}
local function solve(r)                                                                     -- anchored rig: walk the joints out from the root
  local root = r:FindFirstChild("HumanoidRootPart"); if not root then return end
  local js = LINKS[r]
  if not js then js = {}; for _, j in ipairs(r:GetDescendants()) do
      if (j:IsA("JointInstance") or j:IsA("WeldConstraint")) and j.Part0 and j.Part1 then js[#js + 1] = { j, j:IsA("WeldConstraint") and j.Part0.CFrame:ToObjectSpace(j.Part1.CFrame) or nil } end end; LINKS[r] = js end
  local done, changed = { [root] = true }, true
  while changed do changed = false
    for _, q in ipairs(js) do local j = q[1]; local a, b = j.Part0, j.Part1
      if (done[a] and not done[b]) or (done[b] and not done[a]) then local off = q[2] or (j.C0 * j.C1:Inverse())
        if done[a] then b.CFrame = a.CFrame * off; done[b] = true else a.CFrame = b.CFrame * off:Inverse(); done[a] = true end; changed = true end
    end
  end
end
local MISSING = {}
local function face(r, emo)
  local m = r:GetAttribute("Master"); local id = IDS[(FACEOF[m] or m) .. "_" .. emo]; local a = r:FindFirstChild("TownFace"); local h = a and a:FindFirstChild("Handle")
  if id and h then if h.TextureID ~= id then h.TextureID = id end else MISSING[(FACEOF[m] or m) .. "_" .. emo] = true end
end
local function show(r, name, on) for _, p in ipairs(r:GetChildren()) do if p.Name == name then p.Transparency = on and 0 or 1 end end end
local function preFaces()                                                                   -- every face loaded before the first frame (a fresh one renders blank)
  local f = workspace:FindFirstChild("RFFacePre"); if f then f:Destroy() end
  f = Instance.new("Part"); f.Name = "RFFacePre"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Size = V3(1, 1, 1); f.Transparency = 1; f.CFrame = FAR
  local list = {}; for k, v in pairs(IDS) do local d = Instance.new("Decal"); d.Name = k; d.Texture = v; d.Parent = f; list[#list + 1] = d end
  f.Parent = workspace; if #list > 0 then game:GetService("ContentProvider"):PreloadAsync(list); task.wait(1) end
end

---------------------------------------------------------------- props
local HELD, seen = {}, {}
local function label(m, id, w, h, str, ink)                                                 -- lettering on a thin clear plate; its +Z side is read
  local q = box(m, "Text_" .. id, V3(w, h, 0.02), rgb(255, 255, 255)); q.Transparency = 1; q.CastShadow = false
  local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 90; g.LightInfluence = 1; g.Parent = q
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = str; t.TextScaled = true; t.Font = Enum.Font.GothamBlack; t.TextColor3 = rgb(ink[1], ink[2], ink[3]); t.Parent = g
  return q
end
-- lettering on library props: { the part it moves with, place in the prop (plan axes), turn, width, height, words, ink }
local INK = { 30, 28, 34 }
local TEXT = {
  gate = { { "body", { -4.5, -0.87, 5 }, 0, 1.2, 0.8, "HILL HOUSE", { 30, 50, 40 } }, { "leaf", { 1.75, -0.32, 5.25 }, 0, 2.4, 0.7, "WINNERS ONLY", { 150, 30, 30 } } },
  board = { { "plate", { 0.05, -0.09, 5.35 }, 0, 2.8, 1.05, "SOLD", { 250, 246, 236 } }, { "plate", { 0.05, -0.09, 4.17 }, 0, 2.8, 0.62, "RIVER VIEW!", { 30, 60, 48 } },
    { "plate", { 0.05, 0.09, 5.35 }, 180, 2.8, 1.05, "SOLD", { 250, 246, 236 } }, { "plate", { 0.05, 0.09, 4.17 }, 180, 2.8, 0.62, "RIVER VIEW!", { 30, 60, 48 } } },
  numbers = { { "cards", { -0.96, -0.2, 4.35 }, 0, 1.6, 2.5, "4", INK }, { "cards", { 0.96, -0.2, 4.35 }, 0, 1.6, 2.5, "2", INK } },
}
local ORANGE = rgb(250, 130, 32)
local MAKE = {
  card = function(m) box(m, "body__card", V3(0.95, 0.68, 0.05), ORANGE).CFrame = CF(); label(m, "a", 0.86, 0.6, "42", { 40, 30, 26 }).CFrame = CF(0, 0, 0.04); label(m, "b", 0.86, 0.6, "42", { 40, 30, 26 }).CFrame = CF(0, 0, -0.04) * ANG(0, rad(180), 0) end,
  ball = function(m) box(m, "body__ball", V3(0.5, 0.5, 0.5), rgb(246, 244, 236), nil, BALL).CFrame = CF(0, -0.3, 0) end,
  box = function(m)
    box(m, "body__box", V3(2.4, 1.9, 1.9), rgb(176, 146, 108), Enum.Material.Cardboard).CFrame = CF(0, 0.95, 0); box(m, "body__tape", V3(2.42, 0.02, 0.3), rgb(206, 184, 146)).CFrame = CF(0, 1.905, 0)
    for i, y in ipairs({ 0, 180 }) do label(m, "k" .. i, 2.0, 0.5, "KITCHEN", { 60, 44, 36 }).CFrame = ANG(0, rad(y), 0) * CF(0, 1.0, 0.97) end end,
  floatdoor = function(m) box(m, "body__door", V3(3, 0.3, 6.4), rgb(104, 66, 60), Enum.Material.Wood).CFrame = CF(); for i, z in ipairs({ -1.6, 1.6 }) do box(m, "body__panel" .. i, V3(2.2, 0.04, 2.3), rgb(84, 52, 48), Enum.Material.Wood).CFrame = CF(0, 0.16, z) end; box(m, "body__knob", V3(0.26, 0.26, 0.26), rgb(196, 170, 96), Enum.Material.Metal, BALL).CFrame = CF(1.2, 0.26, 0) end,
  sandbags = function(m) for i = 0, 4 do local top = i > 2; local q = box(m, "body__bag" .. i, V3(1.6, 0.8, 1.2), rgb(166 - i * 3, 150 - i * 3, 118), Enum.Material.Fabric); q.CFrame = CF(-1.1 + i % 3 + (top and 0.5 or 0), 0.42 + (top and 0.76 or 0), 0) * ANG(0, rad(i * 7 - 12), rad(i * 2 - 4)) end end,
  mat = function(m) box(m, "body__mat", V3(2.6, 0.1, 1.5), rgb(120, 96, 84), Enum.Material.Fabric).CFrame = CF(); box(m, "body__stripe", V3(2.2, 0.02, 1.1), rgb(150, 128, 108), Enum.Material.Fabric).CFrame = CF(0, 0.05, 0) end,
  cuff = function(m) box(m, "body__sleeve", V3(0.98, 0.8, 1.7), rgb(44, 74, 58), Enum.Material.Fabric).CFrame = CF(); box(m, "body__band", V3(1.04, 0.86, 0.26), rgb(31, 54, 43), Enum.Material.Fabric).CFrame = CF(0, 0, 0.74) end,
  pole = function(m) box(m, "body__pole", V3(16, 0.14, 0.14), rgb(110, 90, 70), Enum.Material.Wood).CFrame = CF(6, 0, 0) end,
}
local function get(name)                                                                    -- the k-th prop of this name in the shot
  seen[name] = (seen[name] or 0) + 1; local id = name .. "_" .. seen[name]; local h = HELD[id]
  if not h then
    local m; if MAKE[name] then m = Instance.new("Model"); m.WorldPivot = CF(); MAKE[name](m) else
      local src = SS.RF_Props:FindFirstChild("raffle_" .. name); if not src then error("no prop raffle_" .. name) end
      m = src:Clone()
      for i, t in ipairs(TEXT[name] or {}) do local q = label(m, t[1] .. i, t[4], t[5], t[6], t[7]); q:SetAttribute("Group", t[1]); q.CFrame = CF(t[2][1], t[2][3], -t[2][2]) * ANG(0, rad(t[3]), 0) end
    end
    m.Name = id; h = { m = m, parts = {}, at = {}, axis = {} }
    for _, p in ipairs(m:GetDescendants()) do if p:IsA("BasePart") then p.Anchored = true; p.CanQuery = false; h.parts[#h.parts + 1] = { p, p.CFrame, p:GetAttribute("Group") or p.Name:match("^(.-)__") or p.Name, p.Size } end end
    m.Parent = P; HELD[id] = h
  end
  h.on = true; return h
end
local FOLLOW = { sign = "leaf", thumbtip = "thumb" }
local function place(h, cf, turns, size)                                                    -- cf = the prop's place; turns = { part = degrees about its own pivot }
  local T = {}
  local function pivot(part, deg) local at, ax = h.m:GetAttribute(part .. "_at"), h.m:GetAttribute(part .. "_axis"); if not at then error(h.m.Name .. " has no pivot " .. part) end; return CF(at) * CFrame.fromAxisAngle(ax, rad(deg)) * CF(at * -1) end
  for part, deg in pairs(turns or {}) do T[part] = pivot(part, deg) end
  if T.near and T.far then T.far = T.near * T.far end
  local k = size or 1
  for _, q in ipairs(h.parts) do local t = T[q[3]] or T[FOLLOW[q[3]]]; local c = q[2]; if k ~= 1 then c = CF(c.Position * k) * (c - c.Position); q[1].Size = q[4] * k end; q[1].CFrame = t and cf * t * c or cf * c end
end

---------------------------------------------------------------- the world: water, rain, wind, smoke
local TOWN = workspace.RaffleTown
local LEVEL
local function water(level)                                                                 -- terrain water up to a height: -1 the river in its bed, 14 the gutters
  if LEVEL == level then return end; LEVEL = level
  local T = workspace.Terrain; local lo, hi = V3(-120, -12, -120), V3(180, 16, 172); local reg = Region3.new(lo, hi); local mats, occ = T:ReadVoxels(reg, 4); local s = mats.Size
  local AIR, WAT = Enum.Material.Air, Enum.Material.Water
  for x = 1, s.X do for y = 1, s.Y do local base = lo.Y + (y - 1) * 4; local o = math.max(0, math.min(1, (level - base) / 4))
    for z = 1, s.Z do local m = mats[x][y][z]; if m == AIR or m == WAT then if o > 0 then mats[x][y][z] = WAT; occ[x][y][z] = o else mats[x][y][z] = AIR; occ[x][y][z] = 0 end end end end end
  T:WriteVoxels(reg, 4, mats, occ)
end
local KIT = { 200, 0 }
local KW, KO, LAMP, KEYL, SPOT
local function lightPart(name, col, range, bright, class) local q = box(P, name, V3(0.1, 0.1, 0.1), col); q.Transparency = 1; q.CastShadow = false; local l = Instance.new(class or "PointLight"); l.Color = col; l.Range = range; l.Brightness = bright; l.Shadows = class ~= nil; l.Parent = q; return { q, l } end
local function world(s, u, T, mood, cf)
  local e = PL.ease(u); local kit = s.set == "kitchen"
  if kit then
    local d = s.table; TOWN.table:PivotTo(CF(-d[1], 0, d[2])); LAMP[1].CFrame = CF(-(KIT[1] - 2.9 + d[1]), 5.2, 1 + d[2]); LAMP[2].Enabled = true
    if s.water then KW.CFrame = CF(-KIT[1], s.water[1] + (s.water[2] - s.water[1]) * e - 1 + 0.03 * sin(T * 3.1), 4) * ANG(rad(0.25 * sin(T * 2.3)), 0, rad(0.3 * sin(T * 1.9))) end
    KO.CFrame = CF(-KIT[1], s.outside[1] + (s.outside[2] - s.outside[1]) * e - 1 + 0.06 * sin(T * 2.2), -45)
  end
  if mood.Rain then for i = 1, mood.Rain do local h1, h2, h3 = (i * 0.618034) % 1, (i * 0.754878) % 1, (i * 0.569840) % 1; local fall = (h3 + T * 1.9) % 1
      local p = kit and V3(-KIT[1] + (h1 - 0.5) * 26, 13 - 13 * fall, -13.5 - h2 * 12) or cf.Position + V3((h1 - 0.5) * 34, 11 - 24 * fall, 0) + V3(cf.LookVector.X, 0, cf.LookVector.Z) * (5 + h2 * 30) + V3(0, 0, (h2 * 7 % 1 - 0.5) * 10)
      local q = P.Rain:FindFirstChild("r" .. i); if q then q.CFrame = CF(p) * ANG(0, 0, rad(6)) end end end
end
local SWAY = { Flag = 16, Washing = 12, LawnWashing = 14, RoofWashing = 14, ShopSign = 5 }
local swing, puffs
local function wind(T)
  if not swing then swing, puffs = {}, {}
    for _, p in ipairs(TOWN:GetDescendants()) do if p:IsA("BasePart") then if SWAY[p.Name] then swing[#swing + 1] = { p, p.CFrame, SWAY[p.Name], #swing * 0.37 } elseif p.Name == "BigChimneyCap" then puffs[#puffs + 1] = p.CFrame.Position end end end
  end
  for _, q in ipairs(swing) do local h = q[1].Size.Y / 2; q[1].CFrame = q[2] * CF(0, h, 0) * ANG(rad(q[3] * (0.35 + sin(T * 3.4 + q[4]))), 0, rad(q[3] * 0.2 * sin(T * 2.7 + q[4] * 2))) * CF(0, -h, 0) end
  for c, p in ipairs(puffs) do for i = 1, 5 do local u = (T * 0.35 + i / 5 + c * 0.13) % 1; local q = P.Smoke["p" .. c .. "_" .. i]; local s = 0.8 + 2.6 * u; q.Size = V3(s, s, s); q.Transparency = 0.45 + 0.55 * u; q.CFrame = CF(p + V3(-3.4 * u * u + 0.3 * sin(T * 2 + i), 0.6 + 6.5 * u, 0.4 * sin(T + i * 2))) end end
end
local HILLSETS = { street = true, hill = true, square = true, stage = true, bunting = true }
local function setup()
  P:ClearAllChildren(); A:ClearAllChildren(); RIGS, LINKS, HELD, LEVEL, swing = {}, {}, {}, nil, nil
  KW = box(P, "KitchenWater", V3(20, 2, 24), rgb(58, 84, 100), Enum.Material.Glass); KW.Transparency = 0.25; KW.Reflectance = 0.08
  KO = box(P, "OutsideWater", V3(120, 2, 73), rgb(44, 62, 78), Enum.Material.Glass); KO.Transparency = 0.05; KO.Reflectance = 0.1
  LAMP = lightPart("LampLight", rgb(255, 200, 128), 26, 1.9); KEYL = lightPart("FaceKey", rgb(255, 238, 214), 16, 0.8); SPOT = {}
  for i = 1, 3 do SPOT[i] = lightPart("Torch" .. i, rgb(255, 244, 214), 40, 3.2, "SpotLight"); SPOT[i][2].Angle = 34; SPOT[i][2].Face = Enum.NormalId.Front; local b = box(P, "Beam" .. i, V3(9, 0.35, 0.35), rgb(255, 244, 206), Enum.Material.Neon, CYL); b.Transparency = 0.86; b.CastShadow = false; SPOT[i][3] = b end
  local r = Instance.new("Folder"); r.Name = "Rain"; r.Parent = P; for i = 1, 150 do local q = box(r, "r" .. i, V3(0.035, 1.5, 0.035), rgb(206, 216, 228)); q.Transparency = 0.55; q.CastShadow = false end
  local m = Instance.new("Folder"); m.Name = "Smoke"; m.Parent = P; for c = 1, 3 do for i = 1, 5 do box(m, "p" .. c .. "_" .. i, V3(1, 1, 1), rgb(226, 228, 232), nil, BALL).CastShadow = false end end
  preFaces()
end
local HOLD = SS:FindFirstChild("RF_Hold"); if not HOLD then HOLD = Instance.new("Folder"); HOLD.Name = "RF_Hold"; HOLD.Parent = SS end
local function group(n, on) local g = TOWN:FindFirstChild(n) or HOLD:FindFirstChild(n); if not g then error("no set group " .. n) end; local to = on and TOWN or HOLD; if g.Parent ~= to then g.Parent = to end end

---------------------------------------------------------------- the calls the recorder and the checks use
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
function M.cuts() local o = {}; for i, s in ipairs(S) do o[#o + 1] = "s" .. s.n .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4)) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
local function shotAt(T) local k = 1; for j, s in ipairs(S) do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded, lastSet = false, nil
local FACELIT = { square = 0.7, hill = 0, street = 0.6, kitchen = 0.5, roofnight = 0.7, roof = 0.6, ["flooded hill"] = 0.3 }
function M.frame(i)
  if not loaded then for _, g in ipairs(HOLD:GetChildren()) do g.Parent = TOWN end; setup(); loaded = true end
  local T = i / FPS; local k = shotAt(T); local s = S[k]; local t = T - s.t0; local d = (S[k + 1] and S[k + 1].t0 or END) - s.t0; local u = math.min(1, t / d)
  local mood = Moods.apply(s.set); local kit = s.set == "kitchen"
  if lastSet ~= k then lastSet = k
    for g in pairs(HILLSETS) do group(g, not kit) end; for _, g in ipairs({ "kitchen", "table", "kitchenout" }) do group(g, kit) end
    group("older", s.older == true); group("rooflife", s.life == true); if not kit then water(s.flood and 14 or -1) end
  end
  for _, q in ipairs(P.Rain:GetChildren()) do q.CFrame = FAR end
  KW.CFrame, KO.CFrame = FAR, FAR; LAMP[2].Enabled = false; for _, q in ipairs(SPOT) do q[1].CFrame = FAR; q[2].Enabled = false; q[3].CFrame = FAR end
  for _, h in pairs(HELD) do h.was = h.on; h.on = false end; seen = {}; used = {}
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.prep = solve
  local mv = PL.camera(s.cam); local cf = OSCam.at(mv, u); local lens = { -cf.Position.X, cf.Position.Z, cf.Position.Y }
  if not kit then wind(T) end; world(s, u, T, mood, cf)
  local rigs = {}
  for _, a in ipairs(s.actors) do
    local r = actor(a.who, s.n, a.scale); rigs[a.who] = { r, a.scale }; PL.pose(r, PL.channels(a, u, t, DATA.GAIT), a.scale); solve(r)
    face(r, PL.val(a.pose.face, u, u, "calm")); show(r, "Blanket", a.pose.blanket == true)
  end
  local function hand(who, side) local q = rigs[who]; return PL.hand(q[1][side == "R" and "Right Arm" or "Left Arm"].CFrame, q[2]) end
  local function torso(who) return PL.plan(rigs[who][1].Torso.CFrame):VectorToWorldSpace(V3(0, 1, 0)) end
  local torch = 0
  for _, q in ipairs(s.props) do
    local w = PL.prop(q, u, t, lens, hand, torso, DATA.HAND); local c = PL.world(w.M)
    if q.name == "kettle" then place(get("pole"), c); place(get("stove"), c * CF(0, -2.2, 0), nil, 0.7) else place(get(q.name), c, w.turns) end
    if w.card and q.card then place(get("card"), PL.world(w.card), nil, w.size) end
    if q.cuff then place(get("cuff"), c * CF(0.05, 0, -1.5) * ANG(0, rad(180), 0)) end
    if q.beam then torch = torch + 1; local L = SPOT[torch]; local tip = c * CF(0, 0, 1.1); L[1].CFrame = tip * ANG(0, rad(180), 0); L[2].Enabled = true; L[3].CFrame = c * CF(0, 0, 5.5) * ANG(0, rad(90), 0) end
  end
  for _, h in pairs(HELD) do if h.was and not h.on then for _, q in ipairs(h.parts) do q[1].CFrame = FAR end end end
  for _, r in pairs(RIGS) do if not used[r] then r:PivotTo(FAR) end end
  KEYL[1].CFrame = CF((cf * CF(-2.4, 2.6, -0.5)).Position); KEYL[2].Brightness = 0.8 * FACELIT[s.set]
  cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf * ANG(0, 0, rad(90)); cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(mv.fov) / 2) * 9 / 16)); M.view = { cf = cf, vfov = mv.fov }
  return string.format("%d s%d set=%s", i, s.n, s.set)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * ANG(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.missing() local o = {}; for k in pairs(MISSING) do o[#o + 1] = k end; table.sort(o); return table.concat(o, " ") end     -- faces not uploaded yet
function M.finish()
  cam.CameraType = Enum.CameraType.Fixed; for _, q in ipairs(swing or {}) do q[1].CFrame = q[2] end; for _, g in ipairs(HOLD:GetChildren()) do g.Parent = TOWN end
  local tb = TOWN:FindFirstChild("table"); if tb then tb:PivotTo(CF()) end; water(-1); P:ClearAllChildren(); A:ClearAllChildren(); loaded, lastSet = false, nil
end
return M
