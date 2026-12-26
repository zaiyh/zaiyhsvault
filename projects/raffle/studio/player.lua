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
