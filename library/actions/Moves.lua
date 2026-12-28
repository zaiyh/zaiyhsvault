-- Moves: walk, run, stop, turn, stand, talk and listen for R6 people, made to flow (zaiyh 2026-12-28: "some of the characters just walk and they just stop").
-- Why the old way looked stiff: the body was slid to its spot with lerp() while the leg swing faded out, so feet skated and everything ended on one frame.
-- Here: 1. legs come from the distance covered, so a planted foot stays planted and the last step is a real step.
--       2. body, arms and head chase their targets on springs, so each arrives late, passes it a little and settles.
--       3. standing is a stance (one foot back, weight on one hip, arms uneven) that breathes and shifts weight now and then, never constant wobble.
-- One score per person, pose any second of it alone:
--   local S = Mv.new({ at = Vector3 (ground), yaw = deg (0 = -Z, 90 = -X), seed = 1 }, {
--     { 0.0, "go", to = Vector3, kind = "walk" | "jog" | "run", speed = studs/s },   -- turns the body to the path by itself
--     { 3.0, "turn", yaw = deg },  { 3.0, "look", HT = deg, HU = deg },              -- look: left +, up +; stays until the next look
--     { 3.2, "talk", len = 2, arms = "R"|"L"|"both" }, { 4, "listen", len = 2 }, { 5, "nod" }, { 5, "start" (startled) },
--     { 6, "pose", RA = {up, out}, LA = {up, out}, BF = lean, BT = twist, len = 1 } })
--   Mv.pose(rig, S, t)            -- places the root and every joint; then the caller's solve(), or Mv.solve(rig) on anchored parts
--   Mv.at(S, t)                   -- the numbers: x, z, yaw, mouth, blink, moving
-- Distances are for a scale 1 body; o.scale in new() for others.
local Mv = {}
local rad, sin, cos, clamp, floor = math.rad, math.sin, math.cos, math.clamp, math.floor
local V, CF, A = Vector3.new, CFrame.new, CFrame.Angles
local function sm(u) u = clamp(u, 0, 1); return u * u * (3 - 2 * u) end
local function lerp(a, b, u) return a + (b - a) * u end
local function hash(n) local x = sin(n * 127.1 + 11.7) * 43758.5453; return x - floor(x) end
local function near(a, b) return a + ((b - a + 180) % 360 - 180) end            -- the short way round

-- step = ground covered per step; swing = arm swing (deg); lean; hop = lift at full split (a run leaves the ground)
Mv.GAIT = {
  walk = { step = 2.5, speed = 4.2, swing = 34, out = 5, lean = 4, hop = 0, twist = 7, up = 0.35, down = 0.55, lift = 0.16 },
  jog  = { step = 3.9, speed = 8.5, swing = 46, out = 8, lean = 10, hop = 0.35, twist = 8, up = 0.3, down = 0.6, lift = 0.3, split = 46 },
  run  = { step = 5.0, speed = 13, swing = 58, out = 11, lean = 17, hop = 0.6, twist = 10, up = 0.3, down = 0.6, lift = 0.4, split = 58 },
}
-- a stiff leg rolling heel to toe: the angle that keeps the foot where it landed when the hip is d behind (+) or past (-) it
local PHI = math.atan(0.25)
local function legAngle(d) local s = d < 0 and -1 or 1; local x = clamp((math.abs(d) - 0.5) / 2.0616, -1, 0.95); return s * (PHI + math.asin(x)) end
local function legHeight(a) return 2 * cos(a) + 0.5 * math.abs(sin(a)) - 2 end
local BACK = -0.42                                                               -- the foot left behind when standing

local function plan(o, list)
  local S = { o = o, k = o.scale or 1, seed = o.seed or 1, ev = {}, go = {}, turn = {}, look = {}, talk = {}, act = {} }
  local pos, yaw, back = o.at, o.yaw or 0, (o.back or "R")
  table.sort(list, function(a, b) return a[1] < b[1] end)
  for _, e in list do
    local t0, k = e[1], e[2]
    if k == "go" then
      local g = Mv.GAIT[e.kind or "walk"]; local d = (e.to - pos) * V(1, 0, 1); local D = d.Magnitude / S.k
      local v = e.speed or g.speed; local up, dn = g.up, g.down
      local n = math.max(1, math.round(D / g.step)); local st = D / n
      if D < v * (up + dn) / 2 then v = 2 * D / (up + dn) end
      local cruise = (D - v * (up + dn) / 2) / v
      local py = near(yaw, math.deg(math.atan2(-d.X, -d.Z)))
      local tn = math.abs(py - yaw) > 8
      if tn then table.insert(S.turn, { t0 = t0 - 0.12, t1 = t0 + 0.3, a = yaw, b = py }) end
      table.insert(S.go, { t0 = t0, t1 = t0 + up + cruise + dn, from = pos, dir = d.Unit, D = D, v = v, up = up, dn = dn, cr = cruise, n = n, st = st, g = g, back = back, kind = e.kind or "walk", through = e.through })
      if n % 2 == 1 then back = back == "R" and "L" or "R" end
      pos, yaw = e.to, py
    elseif k == "turn" then
      local b = near(yaw, e.yaw); table.insert(S.turn, { t0 = t0, t1 = t0 + (e.len or math.max(0.35, math.abs(b - yaw) / 260)), a = yaw, b = b, foot = true }); yaw = b
    elseif k == "look" then table.insert(S.look, e)
    elseif k == "talk" or k == "listen" then e.t1 = t0 + (e.len or 1.5); table.insert(S.talk, e)
    else e.t1 = t0 + (e.len or (k == "nod" and 0.6 or 0.8)); table.insert(S.act, e) end
  end
  S.len = 0; for _, e in list do S.len = math.max(S.len, (e.t1 or e[1]) + 3) end
  for _, g in S.go do S.len = math.max(S.len, g.t1 + 3) end
  S.back0 = o.back or "R"; S.at0, S.yaw0 = o.at, o.yaw or 0
  return S
end

-- distance after x seconds of a go: eases up to speed, cruises, eases down through the last step
local function dist(g, x)
  local function ramp(u) return u ^ 3 - u ^ 4 / 2 end
  if x <= 0 then return 0 end
  if x < g.up then return g.v * g.up * ramp(x / g.up) end
  if x < g.up + g.cr then return g.v * (g.up / 2 + x - g.up) end
  local u = clamp((x - g.up - g.cr) / g.dn, 0, 1); return g.D - g.v * g.dn * ramp(1 - u)
end

-- where everything WANTS to be at time t (no lag yet)
local function want(S, t)
  local w = { x = S.at0.X, y = S.at0.Y, z = S.at0.Z, yaw = S.yaw0, legR = 0, legL = 0, liftR = 0, liftL = 0, yR = 0, yL = 0, DY = 0, SX = 0, spd = 0,
    BF = 0, BT = 0, BR = 0, HU = 0, HT = 0, HR = 0, RAu = 3, RAo = 4, LAu = 3, LAo = 4, mouth = 0, mood = nil }
  local back, moving, last = S.back0, 0, -9
  local off = { R = back == "R" and BACK or 0, L = back == "L" and BACK or 0 }
  local lift, hop = { R = 0, L = 0 }, 0
  for _, g in S.go do if t >= g.t0 then
    local s = dist(g, t - g.t0); local p = g.from + g.dir * s * S.k; w.x, w.y, w.z = p.X, p.Y, p.Z
    local v = (dist(g, t - g.t0 + 0.02) - dist(g, t - g.t0 - 0.02)) / 0.04; local q = clamp(v / g.v, 0, 1)
    back = g.back; local u = s / g.st; local n = math.min(floor(u), g.n - 1); u = u - n                    -- step n, u = 0..1 through it
    local swingLeg = (n % 2 == 0) == (back == "R") and "R" or "L"; local stand = swingLeg == "R" and "L" or "R"
    local first, lastS = n == 0, n == g.n - 1
    -- a step: the standing foot stays on the ground (its offset falls by exactly what the body travels), the other passes it and lands ahead
    local half = g.st / 2
    if g.g.split then                                                               -- run: the feet cannot reach a whole step, the body flies the rest
      half = math.min(half, 2 * sin(rad(g.g.split)))
    end
    local land = lastS and 0 or half                                              -- the last step closes up beside, one foot stays a little back
    local begin = first and 0 or half
    local fin = lastS and BACK or -half
    off[stand] = lerp(begin, fin, u)
    local from = first and BACK or -half
    off[swingLeg] = lerp(from, land, lerp(u, sm(u), 0.65))
    lift[swingLeg], lift[stand] = g.g.lift * sin(math.pi * u) * math.min(1, q * 1.6 + 0.25), 0
    hop = g.g.hop * (math.abs(cos(math.pi * u)) ^ 1.5) * q * ((first and u < 0.5 or lastS and u > 0.5) and 0 or 1)
    if t >= g.t1 then off[stand], off[swingLeg], hop = BACK, 0, 0; lift[swingLeg] = 0 end
    if g.n % 2 == 1 then back = back == "R" and "L" or "R" end
    moving = q; w.spd = v; w.kind = g.kind
    if t >= g.t1 then last = g.t1 end
    -- arms go against the legs; shoulders turn with them
    local sw = (off.R - off.L) / math.max(g.st, 0.1) * q
    w.RAu, w.LAu = w.RAu - g.g.swing * sw * 1.0, w.LAu + g.g.swing * sw * 1.0
    w.RAo, w.LAo = w.RAo + g.g.out * q, w.LAo + g.g.out * q
    w.BT = g.g.twist * sw; w.HT = -g.g.twist * sw * 0.8
    -- into the walk the body leads; braking it sits back
    local a = (dist(g, t - g.t0 + 0.05) - 2 * dist(g, t - g.t0) + dist(g, t - g.t0 - 0.05)) / 0.0025
    w.BF = g.g.lean * q + clamp(a * 0.55, -9, 9); w.HU = g.g.lean * q * 0.7
    if t < g.t1 then break end
  end end
  w.moving, w.back = moving, back
  -- turning: head first, then the body, then one foot after the other
  for _, r in S.turn do if t >= r.t0 - 0.15 then
    local u = sm((t - r.t0) / (r.t1 - r.t0)); w.yaw = lerp(r.a, r.b, u); local d = r.b - r.a
    w.HT += clamp(d, -65, 65) * (sm((t - r.t0 + 0.15) / 0.22) - u); w.BT += clamp(d, -22, 22) * (sm((t - r.t0 + 0.05) / 0.25) - u)
    if r.foot and t < r.t1 + 0.12 then
      local T = r.t1 - r.t0
      local a, b = (t - r.t0 - 0.02) / (T * 0.6), (t - r.t0 - T * 0.45) / (T * 0.6)
      w.yR, w.yL = r.a + d * sm(a) - w.yaw, r.a + d * sm(b) - w.yaw
      if d > 0 then w.yR, w.yL = w.yL, w.yR; a, b = b, a end
      lift.R, lift.L = 0.2 * sin(math.pi * clamp(a, 0, 1)), 0.2 * sin(math.pi * clamp(b, 0, 1))
    end
  end end
  -- standing: weight on the front leg, one arm forward, and every 2-3 s the weight moves over (slow, then held)
  local still = 1 - sm(moving * 2.5)
  local fr = back == "R" and 1 or -1                                             -- +1: the right foot is back
  local wt, tt, i = 1, t + hash(S.seed) * 2, 0
  while tt > 0 do local d = 2.1 + 1.6 * hash(S.seed + i * 3.3); if tt < d then local u = sm(tt / 0.7); local a, b = hash(S.seed + i * 5.1 - 5.1), hash(S.seed + i * 5.1); wt = lerp(a, b, u); w.sh = i; break end; tt -= d; i += 1 end
  local side = -fr * (0.05 + 0.13 * wt)
  w.SX += side * still; w.BR += -fr * (0.8 + 1.7 * wt) * still; w.BT += -fr * (5 + 5 * wt) * still; w.HT += fr * (4 + 4 * wt) * still; w.HR += fr * 2.5 * wt * still
  local ra, la = 5 + 7 * wt, 9 - 9 * wt; if fr < 0 then ra, la = la, ra end
  w.RAu += ra * still; w.LAu += la * still; w.RAo += (2 + 3 * wt) * still; w.LAo += (5 - 3 * wt) * still
  local br = sin(2 * math.pi * (t * 0.36 + hash(S.seed + 9)))                       -- breath: chest and shoulders, 22 a minute
  w.DYb = 0.055 * br * lerp(0.3, 1, still); w.BF += -1.3 * br * lerp(0.4, 1, still); w.RAo += 2.6 * br * still; w.LAo += 2.6 * br * still; w.HU += 1.0 * br * still
  -- looks
  local L, prev; for _, e in S.look do if t >= e[1] then L = e end end
  if L then w.HT += (L.HT or 0); w.HU += (L.HU or 0); w.BT += clamp((L.HT or 0) * 0.18, -9, 9) * still end
  -- talk and listen
  for _, e in S.talk do if t >= e[1] and t < e.t1 then
    local x = t - e[1]; local k = math.min(1, (e.t1 - t) / 0.25)
    if e[2] == "talk" then
      local b, b0 = 0, 0; while true do local d = 0.55 + 0.4 * hash(S.seed + b * 2.3 + 40); if x < b0 + d then break end; b0 += d; b += 1 end   -- one gesture per phrase, held
      local h, h2 = hash(S.seed + b * 7.7), hash(S.seed + b * 3.1 + 5); local arms = e.arms or (h2 > 0.55 and "both" or h > 0.5 and "R" or "L")
      local up, out = 52 + 46 * h, -4 + 24 * h2; local hit = math.exp(-(x - b0) * 9) * 12                                   -- a small beat on the first word of the phrase
      if arms ~= "L" then w.RAu, w.RAo = lerp(w.RAu, up - hit, k), lerp(w.RAo, out, k) end
      if arms ~= "R" then w.LAu, w.LAo = lerp(w.LAu, (arms == "both" and up * 0.82 or up) - hit, k), lerp(w.LAo, out + 5, k) end
      w.BF += (3 + 5 * h) * k; w.BT += (h2 - 0.5) * 14 * k; w.HR += (h - 0.5) * 12 * k; w.HU += (4 - 9 * math.exp(-(x - b0) * 7)) * k; w.HT += (h - 0.5) * 10 * k
      local syl = x * 6.5; w.mouth = (e.t1 - t > 0.12 and (syl % 1) < 0.6 and hash(floor(syl) + S.seed) > 0.15) and 1 or 0
    else                                                                          -- listening: leans in, head to one side, a nod now and then
      local kk = math.min(sm(x / 0.3), k); w.BF += 4 * kk; w.HR += 5 * fr * kk; local c = (x + hash(S.seed) * 0.6) % 1.5; if c < 0.45 and x > 0.4 then w.HU += -11 * sin(math.pi * c / 0.45) * kk end
    end
  end end
  for _, e in S.act do if t >= e[1] and t < e.t1 then
    local x = t - e[1]
    if e[2] == "nod" then w.HU -= 14 * sin(math.pi * clamp(x / 0.35, 0, 1))
    elseif e[2] == "start" then w.BF -= 9; w.HU += 3; w.RAu += 28; w.LAu += 34; w.RAo += 22; w.LAo += 22; hop += 0.35 * sin(math.pi * clamp(x / 0.22, 0, 1)); w.mouth = 2
    elseif e[2] == "pose" then
      if e.RA then w.RAu, w.RAo = e.RA[1], e.RA[2] end; if e.LA then w.LAu, w.LAo = e.LA[1], e.LA[2] end
      if e.wave then w.RAo += e.wave * sin(x * 2 * math.pi * 1.9) end
      for _, c in { "BF", "BT", "BR", "HU", "HT", "HR" } do w[c] += e[c] or 0 end
    end
  end end
  -- the legs: exact, never on a spring. The body rides on the lowest foot
  w.legR, w.legL = legAngle(off.R), legAngle(off.L)
  local hR, hL = legHeight(w.legR), legHeight(w.legL)
  if lift.R > 0 and lift.L <= 0 then w.DY = hL elseif lift.L > 0 and lift.R <= 0 then w.DY = hR else w.DY = math.max(hR, hL) end
  w.liftR, w.liftL = lift.R - (w.DY - hR), lift.L - (w.DY - hL)   -- the foot that is up clears the floor, the planted one touches it
  w.HOP = hop
  local b = (t + hash(S.seed + 3) * 2.5) % 2.9; w.blink = b < 0.12
  return w
end

-- springs: { speed in swings per second, damping (1 = no overshoot) }
local SPR = { BF = { 2.4, 0.5 }, BT = { 2.6, 0.62 }, BR = { 2.0, 0.7 }, HU = { 3.4, 0.6 }, HT = { 3.4, 0.68 }, HR = { 2.8, 0.65 }, SX = { 2.0, 0.9 },
  RAu = { 2.7, 0.42 }, LAu = { 2.5, 0.42 }, RAo = { 2.4, 0.5 }, LAo = { 2.3, 0.5 }, DY = { 9, 0.8 } }
local HZ = 120
function Mv.new(o, list)
  local S = plan(o, list); S.f = {}
  local st, dt = {}, 1 / HZ
  local w0 = want(S, 0); for c in SPR do st[c] = { w0[c], 0 } end
  for i = 0, math.ceil(S.len * HZ) do
    local w = want(S, i * dt); local fr = {}
    for c, p in SPR do
      local s = st[c]; local om = 2 * math.pi * p[1] * (w.kind == "run" and w.moving > 0.2 and c:sub(2, 2) == "A" and 1.35 or 1)
      s[2] += (om * om * (w[c] - s[1]) - 2 * p[2] * om * s[2]) * dt; s[1] += s[2] * dt; fr[c] = s[1]
    end
    S.f[i] = fr
  end
  return S
end
function Mv.at(S, t)
  local w = want(S, t); local x = clamp(t, 0, S.len) * HZ; local i = floor(x); local a, b = S.f[i], S.f[math.min(i + 1, #S.f)]
  for c in SPR do if c ~= "DY" then w[c] = lerp(a[c], b[c], x - i) end end
  return w
end

local function joint(r, n) return r.Torso:FindFirstChild(n) or r.HumanoidRootPart:FindFirstChild(n) end
function Mv.pose(r, S, t)
  local w = Mv.at(S, t); local k = r:GetScale()
  local yaw = rad(w.yaw)
  local root = CF(w.x, w.y + 3 * k, w.z) * A(0, yaw, 0); r.HumanoidRootPart.CFrame = root
  local h = w.DY + w.HOP
  local hip = CF(w.SX, h - 1, 0)                                                  -- the body bends at the hips, so the feet do not move with it
  local sink = 0.03 + 0.55 * math.max(0, sin(rad(-w.BF)))                         -- leaning back opens the waist at the front: the body sits down into the legs
  local torso = hip * A(0, rad(w.BT), 0) * A(-rad(w.BF), 0, rad(w.BR)) * CF(0, 1 + (w.DYb or 0) - sink, 0)
  local function arm(s, u, o) return torso * CF(1.5 * s, 0.5, 0) * A(rad(u), 0, 0) * A(0, 0, rad(o) * s) * CF(0, -0.5, 0) end
  local function leg(s, a, y, l) return CF(0, h - 1 + l, 0) * A(0, rad(y), 0) * CF(0.5 * s, 0, 0) * A(a, 0, 0) * CF(0, -1, 0) end
  local head = torso * CF(0, 1, 0) * A(0, rad(w.HT), 0) * A(rad(w.HU), 0, rad(w.HR)) * CF(0, 0.5, 0)
  local function set(n, p0, p1)
    local m = joint(r, n); if not m:GetAttribute("RestC0") then m:SetAttribute("RestC0", m.C0) end
    local rel = p0:Inverse() * p1; m.C0 = CF(rel.Position * k) * rel.Rotation * m.C1; m.Transform = CFrame.identity
  end
  set("RootJoint", CFrame.identity, torso); set("Neck", torso, head)
  set("Right Shoulder", torso, arm(1, w.RAu, w.RAo)); set("Left Shoulder", torso, arm(-1, w.LAu, w.LAo))
  set("Right Hip", torso, leg(1, w.legR, w.yR, w.liftR)); set("Left Hip", torso, leg(-1, w.legL, w.yL, w.liftL))
  if w.moving > 0.05 then r:SetAttribute("QA_Walk", true) end
  return w
end
-- for a rig with every part anchored: put each part where its joints say (Edit mode does not do it)
function Mv.solve(r)
  local by = {}; for _, d in r:GetDescendants() do if (d:IsA("Motor6D") or d:IsA("Weld")) and d.Part0 and d.Part1 then by[#by + 1] = d end end
  local done, n = { [r.HumanoidRootPart] = true }, 1
  while n > 0 do n = 0
    for _, j in by do
      local a, b = done[j.Part0], done[j.Part1]; local T = j:IsA("Motor6D") and j.Transform or CFrame.identity
      if a and not b then j.Part1.CFrame = j.Part0.CFrame * j.C0 * T * j.C1:Inverse(); done[j.Part1] = true; n += 1
      elseif b and not a then j.Part0.CFrame = j.Part1.CFrame * j.C1 * T:Inverse() * j.C0:Inverse(); done[j.Part0] = true; n += 1 end
    end
  end
end
return Mv
