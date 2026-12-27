-- Class Photo V1: shots s1-s8 (shots.md), 30 fps, all in the classroom. Layout axes: x east, y north, z up (world = x, z, -y).
-- Every pose is a pure function of time, so any frame renders alone. Same pose channels as poser.luau; the set's moving pieces go back home in finish().
assert(workspace:GetAttribute("ClassPhoto"), "not Class Photo's own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CP_Cast; local Moods = require(SS.CPMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local SET = workspace.SET_CLASSROOM
local FACES = { Boy_puzzled = "rbxassetid://120585793843255", Boy_count_a = "rbxassetid://136941298629372", Boy_count_b = "rbxassetid://73558049899273", Boy_worry = "rbxassetid://110588030755917", Boy_afraid = "rbxassetid://138392557986877", Boy_shock = "rbxassetid://136320526087136", Boy_urgent_a = "rbxassetid://128238143409940", Boy_urgent_b = "rbxassetid://94252260432572", Boy_sadsmile = "rbxassetid://112967450767896", Junie_calm = "rbxassetid://87657553279514", Junie_frown = "rbxassetid://128743000942733", Hale_firm = "rbxassetid://111222665478193", Hale_firm_a = "rbxassetid://117345559975751", Hale_firm_b = "rbxassetid://119462886757597", Hale_stern_lid = "rbxassetid://125473930248344", Hale_sad = "rbxassetid://140496068684902" }
local FPS, CUTS = 30, { 0, 1.63, 2.74, 4.45, 6.57, 8.48, 9.86, 11.14, 12.30 }   -- each cut = the first word of its row (words.json)
local END = CUTS[#CUTS]
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function out(x) x = clamp(x); return 1 - (1 - x) ^ 3 end                    -- fast start, soft stop
local function lerp(a, b, k) return a + (b - a) * k end
local function W(x, y, z) return V(x, z, -y) end
local function key(t, k)                                                          -- { t, v, t, v, ... } eased between the keys
  if t <= k[1] then return k[2] end
  for i = 3, #k, 2 do if t <= k[i] then return lerp(k[i - 1], k[i + 1], ease((t - k[i - 2]) / (k[i] - k[i - 2]))) end end
  return k[#k]
end

---------------------------------------------------------------- actors
local A = workspace:FindFirstChild("Actors"); if A then A:Destroy() end
A = Instance.new("Model"); A.Name = "Actors"; A.Parent = workspace
local P = workspace:FindFirstChild("ShotProps"); if P then P:Destroy() end
P = Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local RIG, used = {}, {}
local function rig(who, name)
  name = name or who; local q = RIG[name]
  if not q then
    local r = CAST[who]:Clone(); r.Name = name; local ride = {}
    for _, d in r:GetDescendants() do if d:IsA("BasePart") and d.Parent ~= r then                 -- hair, face, shoes and coat ride a body part
      local a = d; while a.Parent ~= r do a = a.Parent end
      local c = a:GetAttribute("Leg") and r[a:GetAttribute("Leg")] or r.Head; ride[#ride + 1] = { d, c, c.CFrame:ToObjectSpace(d.CFrame) } end end
    r.Parent = A; q = { r = r, ride = ride, k = r:GetScale() }; RIG[name] = q
  end
  used[name] = true; return q
end
-- P: RA/LA = { up, out }, RL/LL hip forward, RO/LO hip out, BF lean forward, BT turn left, BS tip to its right, HU/HT head up / left
local function pose(q, cf, p)
  local r = q.r; r.HumanoidRootPart.CFrame = cf
  local t = cf * CFrame.Angles(-rad(p.BF or 0), rad(p.BT or 0), -rad(p.BS or 0)); r.Torso.CFrame = t
  local function j(n, rot) local m = r.Torso[n]; m.Part1.CFrame = t * m.C0 * rot * m.C1:Inverse() end
  local ra, la = p.RA or { 0, 0 }, p.LA or { 0, 0 }
  j("Right Shoulder", CFrame.Angles(0, 0, rad(ra[1])) * CFrame.Angles(-rad(ra[2]), 0, 0)); j("Left Shoulder", CFrame.Angles(0, 0, -rad(la[1])) * CFrame.Angles(-rad(la[2]), 0, 0))
  j("Right Hip", CFrame.Angles(0, 0, rad((p.RL or 0) + (p.BF or 0))) * CFrame.Angles(-rad(p.RO or 0), 0, 0)); j("Left Hip", CFrame.Angles(0, 0, -rad((p.LL or 0) + (p.BF or 0))) * CFrame.Angles(-rad(p.LO or 0), 0, 0))
  j("Neck", CFrame.Angles(-rad(p.HU or 0), 0, rad(p.HT or 0)))
end
local function settle(q) for _, d in q.ride do d[1].CFrame = d[2].CFrame * d[3] end end
local function put(q, x, y, z, face, p, sit)                                       -- face: compass, 0 north, 90 east; feet (or seat top) on z
  local k = q.k
  if sit then z += 0.02; p = table.clone(p); p.RL, p.LL = (p.RL or 0) + 90, (p.LL or 0) + 90 end
  local dn = 0; if not sit then local a = math.max(math.min(math.abs(p.RL or 0), math.abs(p.LL or 0)), 0); dn = 2 * (1 - math.cos(rad(a))) end   -- both feet stay down when the legs split
  pose(q, CF(x, z + ((sit and 1.42 or 3.02) - dn + (p.HOP or 0)) * k, -y) * CFrame.Angles(0, -rad(face), 0), p); return q
end
-- turn one arm so its hand lies on the line to a point; k blends from the posed arm
local function reach(q, side, target, k)
  local r, s, sg = q.r, q.k, side == "R" and 1 or -1; local to, arm = r.Torso, r[side == "R" and "Right Arm" or "Left Arm"]
  local w = (to.CFrame * CF((to.Size.X / 2 + arm.Size.X / 2) * sg, 0.5 * s, 0)).Position
  local dir = (target - w).Unit; local up = -dir; local fw = to.CFrame.LookVector; fw = fw - up * fw:Dot(up)
  if fw.Magnitude < 0.25 then fw = to.CFrame.UpVector; fw = fw - up * fw:Dot(up) end
  arm.CFrame = arm.CFrame:Lerp(CFrame.fromMatrix(w + dir * 0.5 * s, fw.Unit:Cross(up), up, -fw.Unit), k == nil and 1 or clamp(k))
end
local function hand(q, side) local a = q.r[side == "R" and "Right Arm" or "Left Arm"]; return (a.CFrame * CF(0, -a.Size.Y / 2, 0)).Position end
local SEEN, NEWFACE, SHOT = {}, false, nil
local function face(q, name) local h = q.r.Face.Handle; local id = assert(FACES[name], name); if h.TextureID ~= id then h.TextureID = id end; local k = q.r.Name .. id; if not SEEN[k] then SEEN[k] = true; NEWFACE = true end end   -- a face new to this shot shows blurred for a moment: the recorder waits
-- the Old Souls walk (Memory Shop's measured gait): straight legs on big swings, opposite arms. Driven by the DISTANCE walked, so feet never slide.
local GAIT = { walk = { 38, 32, 5, 6, 0.85 }, jog = { 46, 54, 13, 9, 0.75 } }
local function gait(q, kind, dist, k, o)
  local g = GAIT[kind]; local s = math.sin(dist / (8 * q.k * math.sin(rad(g[1])) * (kind == "jog" and 1.3 or 1)) * math.pi * 2 + (o and o.ph or 0)); local sw = math.sign(s) * math.abs(s) ^ g[5] * k
  local p = { RL = g[1] * sw, LL = -g[1] * sw, BF = g[3] * k, BT = g[4] * sw, HT = -g[4] * sw, HU = g[3] * 0.7 * k, RA = { -g[2] * sw, 5 * k }, LA = { g[2] * sw, 5 * k } }
  if o then for c, v in o do if c ~= "ph" then p[c] = type(v) == "number" and (p[c] or 0) + v or v end end end
  return p
end

---------------------------------------------------------------- the class: nineteen children writing, never two alike, each with one bigger move of its own
local COLS, ROWS, SEAT = { 0, 8, 14, 20, 26 }, { 0, -8, -14, -20 }, 0.75
local ACT = { { RA = { 74, -8 }, LA = { 70, -8 }, HU = -22 }, { RA = { 84, -14 }, LA = { 52, 4 }, HU = -14, HT = 16, BT = 6 }, { RA = { 66, 4 }, LA = { 80, -12 }, HU = -6, HT = -22, BF = 6 }, { RA = { 78, -16 }, LA = { 78, -16 }, HU = -26, BF = 10 }, { RA = { 40, 6 }, LA = { 74, -10 }, HU = 2, HT = 26, BT = -8 }, { RA = { 78, -6 }, LA = { 30, 8 }, HU = -10, HT = -10 } }
local home = {}                                                                    -- set pieces that move: instance -> its built CFrame
local function base(d) local h = home[d]; if not h then h = d:GetAttribute("Home") or d.CFrame; d:SetAttribute("Home", h); home[d] = h end; return h end
local CHAIR = {}                                                                   -- the chair that tips back in s3 (row 3, beside the middle aisle)
for _, d in SET.Desks["r3c4"]:GetChildren() do if d:IsA("BasePart") and (d.Name == "seat" or d.Name:find("^Chair")) then CHAIR[#CHAIR + 1] = d end end
local function class(T)
  local n = 0
  for r, y in ROWS do for c, x in COLS do if not (r == 1 and c == 1) then
    n += 1; local a = ACT[(n * 5 + r) % #ACT + 1]; local ph = n * 1.7
    local w = math.sin(T * 9 + ph) * (math.sin(T * 1.3 + ph) > -0.4 and 1 or 0)    -- writing in bursts
    local big = ease(math.sin(T * 1.15 + n * 2.4) * 2 - 0.9)                       -- now and then: sits up, turns, a page goes over
    local p = { RA = { a.RA[1] + 5 * w - 12 * big, a.RA[2] + 9 * w }, LA = { a.LA[1] + 16 * big, a.LA[2] - 6 * big }, HU = a.HU + 14 * big + 2 * w, HT = (a.HT or 0) + (n % 2 * 2 - 1) * 16 * big, BF = (a.BF or 0) + 7 - 11 * big, BT = (a.BT or 0) + (n % 2 * 2 - 1) * 8 * big + 2 * math.sin(T * 1.6 + ph), RL = 5 + 4 * math.sin(T * 5 + ph), LL = 5 + 4 * math.sin(T * 5 + ph + 2.4) }
    local q = rig("K" .. n)
    if n == 3 and T < CUTS[2] then                                                 -- s1: the girl in the front row leans right down for a pencil and sits up
      local b = key(T, { 0.05, 0, 0.6, 1, 0.95, 1, 1.5, 0 }); p = { RA = { 60 * (1 - b) + 8, 10 + 20 * b }, LA = { 66, 0 }, HU = -10 - 14 * b, HT = -10 * b, BF = 10 + 20 * b, BS = 30 * b, BT = -10 * b }
    end
    if n == 5 and T >= CUTS[4] and T < CUTS[5] then p.HU, p.HT, p.BF = key(T - CUTS[4], { 0.5, a.HU, 0.75, 12, 1.5, 12, 1.8, a.HU }), -20, 0 end
    if T >= CUTS[3] and T < CUTS[4] then local v = T - CUTS[3]                      -- s3, seen from the back: busy with each other. NOBODY looks at him (the planted clue, shots.md); only Miss Hale does, in s24
      if n == 2 then p.HT, p.HU, p.BT = key(v, { 0.2, 0, 0.55, -62, 1.71, -54 }), -4, key(v, { 0.2, 0, 0.55, -14, 1.71, -11 })
      elseif n == 1 then p.HU, p.HT, p.BF = -26, 8, 16 + 3 * w
      elseif n == 6 then p.HT, p.BT = key(v, { 0.1, 0, 0.45, -55, 1.71, -50 }), key(v, { 0.1, 0, 0.45, -15, 1.71, -12 })
      elseif n == 7 then p.HT, p.BT = key(v, { 0.3, 0, 0.7, 55, 1.71, 50 }), key(v, { 0.3, 0, 0.7, 15, 1.71, 13 }) end
    end
    put(q, x + (n == 3 and T < CUTS[2] and 0.3 or 0), y, SEAT, 0, p, true)
  end end end
  local tip = T >= CUTS[3] and T < CUTS[4] and key(T - CUTS[3], { 0, 0.25, 0.4, 1, 0.8, 1, 1.0, 0 }) or 0   -- s3: a boy tips his chair back and drops it forward
  local at = CF(26, 0, 14.86) * CFrame.Angles(rad(17) * tip, 0, 0) * CF(-26, 0, -14.86)
  for _, d in CHAIR do d.CFrame = at * base(d) end
  local k = RIG.K13.r; if tip > 0 then for _, d in { "HumanoidRootPart", "Torso", "Head", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do k[d].CFrame = at * k[d].CFrame end end
end

---------------------------------------------------------------- the room moves: leaves outside, curtains, coats, the door, small things
local function box(name, sz, col, mat, shape)
  local p = P:FindFirstChild(name); if p then return p end
  p = Instance.new("Part"); p.Name = name; p.Size = sz; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic; p.Anchored = true; p.CanCollide = false; p.CanQuery = false; if shape then p.Shape = shape end; p.Parent = P; return p
end
local LEAF = {}
do local rnd = Random.new(7)                                                       -- a bough outside each tall window: its shadow slides over the sun squares
  for w, y in { 0.6, -9.4, -19.4, 12.6 } do for i = 1, 16 do
    local p = Instance.new("Part"); p.Name = "Leaf"; p.Size = V(rnd:NextNumber(0.5, 0.9), 0.05, rnd:NextNumber(0.3, 0.5)); p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.Color = C(96, 150, 66):Lerp(C(190, 190, 80), rnd:NextNumber(0, 0.6)); p.Material = Enum.Material.SmoothPlastic
    local a, r = rnd:NextNumber(0, 6.28), rnd:NextNumber(0.2, 1.7); p.Parent = P
    local u = i / 16; p.Size = V(0.62, 0.06, 0.4)                                  -- they hang in pairs along one drooping bough that comes down past the top of the window
    LEAF[#LEAF + 1] = { p, W(-7.6 + (i % 2 * 2 - 1) * 0.24, y + 3.4 - 2.6 * u, 12.6 - 4.6 * u * u - 0.12), rnd:NextNumber(-0.4, 0.4), w }
    local b = p:Clone(); b.Name = "Twig"; b.Color = C(92, 62, 42); b.Parent = P; local u0 = (i - 1) / 16; local a0, a1 = W(-7.6, y + 3.4 - 2.6 * u0, 12.6 - 4.6 * u0 * u0), W(-7.6, y + 3.4 - 2.6 * u, 12.6 - 4.6 * u * u)
    b.Size = V(0.16 - 0.1 * u, 0.16 - 0.1 * u, (a1 - a0).Magnitude + 0.08); LEAF[#LEAF + 1] = { b, (a0 + a1) / 2, 0, w, CFrame.lookAt(Vector3.zero, a1 - a0) }
  end end end
local LEAFSHADE = { "rbxassetid://116012825707143", "rbxassetid://118247298937961", "rbxassetid://110425085320482" }
local SHADE = {}                                                                   -- leaf shadows (shots.md): the low sun cannot reach the door wall, so soft painted branches hang over it and swing
for i, q in { { "wall", -11, 13, 9 }, { "wall", -4.6, 13.6, 10 }, { "wall", 1.6, 12.8, 9 }, { "wall", 6.6, 13.8, 10 }, { "wall", 11.4, 12.6, 8.5 }, { "wall", 15.6, 15.8, 9 }, { "wall", 20, 13, 8 },
  { "floor", 17, -16, 10 }, { "floor", 24, -9, 9 }, { "floor", 10, -2.4, 9 }, { "floor", 4.6, 7.6, 9 }, { "floor", 17, 5, 10 }, { "floor", 28.6, 9, 9 }, { "floor", 29, 0, 9 }, { "floor", -.4, 10.6, 9 },
  { "floor", 11, -1, 8 }, { "floor", 9, -7, 9 }, { "floor", 17, -10, 9 }, { "floor", 19, -23, 8 }, { "floor", 5, -4, 8 }, { "floor", 25, 3, 8 } } do
  local p = Instance.new("Part"); p.Name = "LeafShade"; p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CanTouch = false; p.CastShadow = false; p.Transparency = 1; p.Size = V(q[4], q[4], 0.01)
  local d = Instance.new("Decal"); d.Texture = LEAFSHADE[i % 3 + 1]; d.Face = Enum.NormalId.Front; d.ZIndex = 2; d.Color3 = Color3.new(0.75, 0.75, 0.8); d.Parent = p; p.Parent = P; SHADE[i] = { p, q[1], q[2], q[3], q[4], i * 1.9 }
end
local function shade(T)
  local gust = 0.7 + 0.3 * math.sin(T * 1.1)
  for _, q in SHADE do
    local a = 0.25 * gust * math.sin(T * 4.4 + q[6]) + 0.07 * math.sin(T * 8.3 + q[6] * 2); local hang = CFrame.Angles(0, 0, a) * CF(0.12 * math.sin(T * 2.2 + q[6]), -q[5] / 2, 0)
    if q[2] == "wall" then q[1].CFrame = CF(W(31.955, q[3], q[4])) * CFrame.Angles(0, rad(90), 0) * hang else q[1].CFrame = CF(W(q[3], q[4], 0.035)) * CFrame.Angles(rad(90), 0, 0) * CFrame.Angles(0, 0, q[6]) * hang end
  end
end
local function parts(m) local o = {}; for _, d in m:GetDescendants() do if d:IsA("BasePart") then o[#o + 1] = d end end; return o end
local COATS, CURT = {}, {}
for i = 1, 20 do COATS[i] = { parts(SET.DoorWall["Coat " .. i]), CF(W(31.7, 7.2 - 1.6 * (i - 1), 4.3)) } end
local DOOR = parts(SET.DoorWall.Door)
for _, m in SET.Windows:GetChildren() do if m.Name:find("Curtain[NS]?$") then for _, d in m:GetDescendants() do if d:IsA("BasePart") then CURT[#CURT + 1] = { d, m.Name:find("Junie") and 1 or 0.7 } end end end end
local JD, DROP = SET.JunieDesk, V(0, 0, 0.62)                                      -- the drawing board stands within her arm's reach
local RAIL = SET.DoorWall["Peg rail"]
local function room(T)
    RAIL.CFrame = base(RAIL) + V(0, 0, 0.42)                                         -- the rail's end ran over the corner of the card
  local gust = 0.6 + 0.4 * math.sin(T * 0.9); shade(T)
  for _, q in LEAF do local low = clamp((12.8 - q[2].Y) / 4.8); q[1].CFrame = CF(q[2] + V(0.2 * low * math.sin(T * 3.1 + q[4]), 0.1 * low * math.sin(T * 2.3 + q[4]), 0.95 * low * gust * math.sin(T * 1.9 + q[4] * 1.3))) * (q[5] or CFrame.Angles(0.5 + q[3] + 0.35 * math.sin(T * 4 + q[3] * 9), q[3], 0.9 + 0.3 * math.sin(T * 3.4 + q[3] * 9))) end
  for _, q in CURT do local b = base(q[1]); local hinge = V(b.Position.X, 11.5, b.Position.Z); local a = q[2] * (T >= CUTS[6] and 0.42 or 1) * (0.12 + 0.13 * math.sin(T * 4.4 + b.Position.Z * 0.8)); q[1].CFrame = CF(hinge) * CFrame.Angles(0, 0, a) * CF(-hinge) * b end
  for i, q in COATS do local s = CFrame.Angles(rad(8.5 * gust * math.sin(T * 5 - i * 0.7)), 0, -rad(3 + 3 * math.sin(T * 4 - i * 0.6))); for _, d in q[1] do d.CFrame = q[2] * s * q[2]:Inverse() * base(d) end end
  local h = CF(W(32, 18.75, 0)); local a = rad(5.5 + 5.5 * math.sin(T * 2.6 + 0.6)); for _, d in DOOR do d.CFrame = h * CFrame.Angles(0, a, 0) * h:Inverse() * base(d) end
  for _, d in JD:GetChildren() do if d:IsA("BasePart") then d.CFrame = base(d) + (d.Name:find("^Name card") and Vector3.zero or DROP) end end
  local pl, pr = box("PlaneL", V(0.03, 0.5, 1.2), C(250, 246, 232), nil, Enum.PartType.Wedge), box("PlaneR", V(0.03, 0.5, 1.2), C(226, 222, 212), nil, Enum.PartType.Wedge)   -- s1: a paper plane crosses the room
  if T < CUTS[2] then
    local function at(u) return W(27.5 - 2.7 * u - 1.6 * u * u, 9.5 - 11.4 * u, 8.6 - 0.8 * u - 1.0 * u * u + 0.4 * math.sin(u * 7)) end
    local u = clamp(T / 1.6); local c = CFrame.lookAt(at(u), at(u + 0.03)) * CFrame.Angles(0, 0, 0.5 * math.sin(T * 5.5)); pl.CFrame = c * CFrame.Angles(0, 0, rad(90) - 0.35) * CF(0, 0.25, 0); pr.CFrame = c * CFrame.Angles(0, 0, 0.35 - rad(90)) * CF(0, 0.25, 0)
  else pl.Position = V(0, -900, 0); pr.Position = V(0, -900, 0) end
end
-- a grown-up's straight legs do not fit between her chair and her desk top: behind the solid front her legs go down and the chair stands a stud back
local HCH = {}; for _, d in SET:GetDescendants() do if d:IsA("BasePart") and d.Name:find("^Chair") and (d.Position - V(23, 2, -16)).Magnitude < 3 then HCH[#HCH + 1] = d end end
local function hale(T)                                                             -- marking at her desk
  for _, d in HCH do d.CFrame = base(d) - V(0, 0, 1.15) end
  local h = rig("Hale"); face(h, "Hale_firm"); local w = math.sin(T * 8)
  return put(h, 23, 15.7, 0.12, 180, { RA = { 62 + 3 * w, -10 + 5 * w }, LA = { 56, -6 }, HU = -14 + 6 * math.sin(T * 1.4), HT = 8 * math.sin(T * 1.1 + 1), BF = 6 + 3 * math.sin(T * 1.4), BT = 3 * math.sin(T * 1.9) })
end
local function junie(T) local j = rig("Junie"); face(j, "Junie_calm"); return put(j, -0.8, 0, SEAT, 0, { RA = { 70, 0 }, LA = { 84 + 4 * math.sin(T * 10), -8 + 7 * math.sin(T * 10) }, HU = -8 + 3 * math.sin(T * 3), HT = 6, BF = 10 + 3 * math.sin(T * 2.2), BT = 5 * math.sin(T * 1.7), RL = 5 * math.sin(T * 7), LL = -5 * math.sin(T * 7) }, true) end
local function clearcard() for _, d in COATS[1][1] do d.CFrame += V(0, 0, 0.6) end end
local GX = 31.72                                                                   -- the glass of the class photo (x), its centre at y 11, z 3.15

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function move(p0, l0, zoom, u, T, amp, l1, roll)                             -- a push (zoom > 0) or a pull (zoom < 0) along the lens line, plus his small handheld drift
  local k = 0.6 * (1 - (1 - u) ^ 2) + 0.4 * u; local a, b = zoom > 0 and 0 or -zoom, zoom > 0 and zoom or 0
  local l = l1 and l0:Lerp(l1, k) or l0; local p = p0 + (l0 - p0) * lerp(a, b, k); amp = amp or 0.4
  return CFrame.lookAt(p, l) * CFrame.Angles(rad(math.noise(T * 0.9, 11) * amp), rad(math.noise(T * 0.9, 23) * amp), rad(math.noise(T * 0.6, 37) * amp * 0.6 + (roll or 0)))
end
-- the drawn boy's jumper is still white until she fills it, from the top down (fill 0 to 1)
local function jumper(fill)
  local bd = JD.Drawing; local w = box("Uncoloured", V(0.2, 1, 0.012), C(249, 244, 226)); local jx = 0.14 * bd.Size.X; local top, bot = 0.06 * bd.Size.Y, -0.165 * bd.Size.Y; local edge = lerp(top, bot, fill)
  w.Transparency = fill >= 1 and 1 or 0; w.Size = V(0.2, math.max(edge - bot, 0.002), 0.012); w.CFrame = bd.CFrame * CF(jx, (edge + bot) / 2, -bd.Size.Z / 2 - 0.004); return bd, jx, edge
end
local function strokes(fill, tick)                                                 -- what is still white, in seven crayon-wide strokes with uneven ends
  local bd, jx = jumper(1); local top, bot = 0.06 * bd.Size.Y, -0.165 * bd.Size.Y; local edge = lerp(top, bot, fill)
  for i = 1, 7 do
    local w = box("Un" .. i, V(0.03, 1, 0.012), C(249, 244, 226)); local e = math.min(top, edge + 0.055 * math.sin(i * 2.4) + 0.03 * math.sin(i * 5.1 + tick)); w.Size = V(0.017 + 0.007 * math.sin(i * 3.7), math.max(e - bot, 0.002), 0.012)
    w.CFrame = bd.CFrame * CF(jx - 0.1 + 0.0286 * (i - 0.5), (e + bot) / 2, -bd.Size.Z / 2 - 0.004)
  end
  return bd, jx, edge
end
-- the counting hand: taps from child to child along the glass
local function tap(T, t0, t1, n, y0, y1, z0, lift) lift = lift or 0.62; local u = clamp((T - t0) / (t1 - t0)) * n; local i = math.floor(u); local f = u - i; local y = lerp(y0, y1, math.min(n, i + ease(f * 1.6)) / n); return W(GX - lift * math.sin(math.pi * clamp(f * 1.6)), y, z0 + 0.48 * lift * math.sin(math.pi * clamp(f * 1.6))) end
local function counting(T) return ({ "Boy_count_a", "Boy_count_b", "Boy_puzzled" })[math.floor(T * 7.5) % 3 + 1] end

shot(1, "s1 counted", function(t, u, d, T)                                         -- WIDE, PULL: the only one on his feet, between two bent heads of the front row; the hand never leaves the photo
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  clearcard(); local g = clamp((t + 0.1) / 1.15); local go = 1 - ease((t - 0.95) / 0.15); local st = math.sin(g * math.pi * 3) * go; local rock = key(t, { 1.12, 0, 1.4, 1 }); local nod = math.abs(math.sin(math.pi * 3 * clamp((t + 0.1) / 1.15)))
  put(b, 29.75, lerp(12.5, 10.9, g) + 0.2 * rock, 0, 176, { RO = 18 * math.abs(st), LO = 18 * math.abs(math.cos(g * math.pi * 3)) * go, BF = 7 - 12 * rock, BS = -6 * st - 4, HU = 14 + 10 * nod - 3 * rock, HT = 34 - 12 * rock, BT = 8 - 7 * nod, RA = { 6 + 16 * rock, 4 }, LA = { 90, 0 }, RL = 6, LL = -4 })
  reach(b, "L", tap(t, -0.1, 1.05, 3, 11.0, 9.4, 2.95, 0.8) - V(0.1, 0, 0)); face(b, t < 1.1 and counting(T) or "Boy_puzzled")
  local c = _G.CAM1 or { 13.0, -17.0, 5.7, 29.1, 10.8, 1.9, 27.5 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), -0.12, u, T, 0.45, nil, -11 * (1 - out(t / 0.25))), c[7]
end)
shot(2, "s2 class photo", function(t, u, d, T)                                     -- WAIST: he counts TOWARDS himself and steps back with it, so every counted child is uncovered and only the hand is over the glass
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  clearcard(); local s = ease((t + 0.12) / 0.75); local land = key(t, { 0.5, 0, 0.7, 1 }); local back = key(t, { 0.88, 0, 1.08, 1 }); local step = math.sin(s * math.pi); local nod = math.abs(math.sin(math.pi * 3 * clamp((t + 0.12) / 0.74)))
  put(b, 29.75, lerp(10.0, 9.5, s), 0, 352, { RO = 4 + 18 * step, LO = 4 + 14 * step, BF = 4 + 6 * land - 12 * back, BS = 4 + 5 * step + 5 * land - 6 * back, BT = -8 + 9 * nod - 10 * back, HT = -34 - 6 * land + 26 * back, HU = 1 + 9 * nod - 1 * land + 6 * back, LA = { 10 - 22 * land + 10 * back, 4 }, RA = { 90, 0 } })
  reach(b, "R", tap(t, -0.12, 0.62, 3, 11.3, 10.75, 2.78, 0.55) - V(0.1 + 0.9 * back, 0.7 * back, 0)); face(b, t < 0.72 and (math.floor((t + 0.12) / 0.74 * 3 * 2) % 2 == 0 and "Boy_count_a" or "Boy_puzzled") or "Boy_puzzled")
  local c = _G.CAM2 or { 26.7, 15.2, 3.4, 31.0, 10.3, 2.95, 54 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.10, u, T, 0.4, W(c[4], c[5] - 0.32, c[6])), c[7]
end)
shot(3, "s3 twenty desks", function(t, u, d, T)                                    -- WIDE: from the back of the room down the aisle, rows of bent heads; he alone is on his feet, walking past the blackboard (20 desks, 20 pegs, 20 of us), looking from desk to desk
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  local q = _G.B3 or { 8.0, 10.0, 2.6, 120 }; local x = q[1] + q[3] * t
  local p = gait(b, "walk", x - q[1], 1.1, { HT = key(t, { 0.1, -72, 0.4, -72, 0.62, -42, 0.92, -42, 1.14, -10, 1.71, -10 }), HU = key(t, { 0, 16, 0.2, 0, 0.4, 16, 0.62, 16, 0.76, 0, 0.92, 16, 1.14, 16, 1.3, 0, 1.5, 16 }) })   -- a sweep in three stops, a nod on each: he counts
  p.RA = { p.RA[1] * 1.2, -7 }; p.LA = { p.LA[1] * 1.2, -7 }; p.BF = 1; p.BT *= 0.5; put(b, x, q[2], 0, q[4], p); face(b, counting(T))
  local c = _G.CAM3 or { 11.0, -26.0, 11.6, 13.1, 4.0, 0.8, 49 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.14, u, T, 0.3), c[7]
end)
shot(4, "s4 never count", function(t, u, d, T)                                     -- WAIST: Miss Hale is already at the card; side-on, her hand on its near edge at the height of the words, and it knocks there twice
  class(T); junie(T); local h = rig("Hale"); local q = _G.B4 or { 30.3, 6.35, 332, 8.4, 3.3 }
  local kn = math.max(math.sin(math.pi * clamp((t - 0.45) / 0.24)), math.sin(math.pi * clamp((t - 0.8) / 0.24))); local look = key(t, { 1.08, 0, 1.36, 1 }); local no = look * math.sin((t - 1.36) * 13)
  put(h, q[1], q[2], 0, q[3], { LA = { 2 + 20 * kn + 8 * look, 0 }, BF = 3 - 5 * kn, BS = 5 * kn, BT = -14 * kn + 4 * look, HT = 8 + 36 * look + 8 * no, HU = -8 + 5 * kn, RL = 5, LL = -5 })
  for _, d in COATS[1][1] do d.CFrame += V(0, -900, 0) end
  reach(h, "R", W(31.7 - 1.1 * kn, q[4] - 0.2 * kn, q[5] - 0.3 * kn), 1); face(h, "Hale_stern_lid")
  local c = _G.CAM4 or { 22.4, 10.6, 4.0, 31.0, 7.1, 3.6, 60 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.14, u, T, 0.4), c[7]
end)
shot(5, "s5 has to go", function(t, u, d, T)                                       -- FULL: from the hall, the whole doorway round him: he faces it, and us, and backs away from it into the room
  class(T); junie(T); local b = rig("BoyCoat", "Boy")
  local w = key(t, { -0.15, 0, 0.75, 0.5, 0.95, 0.56, 1.95, 1 }); local dist = -7.6 * w; local mv = 1; local q = _G.B5 or { 32.4, 16.6, 24.8, 15.6, 82 }
  put(b, lerp(q[1], q[3], w), lerp(q[2], q[4], w), 0, q[5], gait(b, "walk", dist, mv, { BF = -18, HU = 16, HT = 7 * math.sin(t * 7), RA = { key(t, { 0.05, 48, 0.5, 4 }) + 12 * math.sin(dist * 2.2) * ease((t - 0.7) / 0.3), -2 } }))
  face(b, t < 0.3 and "Boy_worry" or "Boy_afraid")
  local c = _G.CAM5 or { 39.4, 16.9, 3.8, 30.0, 16.5, 3.7, 68 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), -0.05, u, T, 0.4), c[7]
end)
shot(6, "s6 told Junie", function(t, u, d, T)                                      -- FULL: he comes round behind her chair and leans in beside her head; she goes on drawing
  class(T); hale(T); junie(T); strokes(0.3, 0); local b = rig("BoyCoat", "Boy"); local q = _G.B6 or { 0.6, -1.75 }
  local w = clamp((t + 0.25) / 0.75); local mv = 1 - ease((t - 0.36) / 0.14); local lean = ease((t - 0.36) / 0.22); local bob = math.sin(T * 9)
  put(b, lerp(2.9, q[1], w), q[2], 0, lerp(285, 352, ease((t - 0.25) / 0.25)), gait(b, "walk", 2.4 * w, mv, { BF = -5 * mv + (17 + 5 * bob) * lean, BS = (-9 - 3 * bob) * lean, HU = 4 + 10 * lean, HT = 34 * lean, LA = { 10 * lean, -3 }, RA = { -10 * lean, -3 } }))
  face(b, "Boy_" .. (t < 0.35 and "worry" or math.floor(T * 7) % 2 == 0 and "urgent_a" or "urgent_b"))
  for _, n in JD:GetChildren() do if n.Name:find("^Name card") then n.CFrame += V(0.75, 0, 0) end end
  local j = RIG.Junie;
  local pw = math.sin(T * 13); local tip = W(-0.3 + 0.3 * pw, 2.35, 2.0)                       -- the sheet she is colouring on, and the yellow crayon that never stops
  local sheet = box("Sheet", V(1.1, 0.02, 0.8), C(250, 247, 236)); sheet.CFrame = CF(W(-0.3, 2.4, 1.93)) * CFrame.Angles(0, 0.12, 0)
  reach(j, "L", tip + V(0.1, 0.35, 0.6), 1); local hd = hand(j, "L"); local cr = box("YellowCrayon", V(0.07, 0.07, 0.5), C(206, 34, 30)); cr.Size = V(0.075, 0.075, (hd - tip).Magnitude + 0.15); cr.CFrame = CFrame.lookAt((hd + tip) / 2, tip)
  local c = _G.CAM6 or { 1.6, 11.6, 3.9, 0.05, 0, 2.5, 50 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.12, u, T, 0.45), c[7]
end)
shot(7, "s7 my class", function(t, u, d, T)                                        -- FULL: brother and little sister on their feet in front of her desk, the same height
  class(T); hale(T); strokes(0.3, 0); local q = _G.B7 or { 1.6, 5.0, 332, -0.8, 5.0, 10 }
  local l = key(t, { 0.05, 1, 0.45, 0 }); local bob = math.sin(T * 8); local nod = key(t, { 0.75, 0, 0.95, 1 })
  local b = rig("BoyCoat", "Boy"); put(b, q[1], q[2], 0, q[3], { BF = 6 * l + 1, HU = 6, HT = 24 + 10 * nod, BT = 8 * nod, BS = -3 * nod, RA = { -4, -7 }, LA = { 0, 0 }, RL = -3, LL = 3 }); local hb = b.r.Head.Position; face(b, "Boy_" .. (math.floor(T * 7) % 2 == 0 and "urgent_a" or "urgent_b"))
  local j = rig("Junie"); face(j, "Junie_calm"); local sw = math.sin(t * 6.5); put(j, q[4], q[5], 0, q[6] + 15 * sw, { BF = 2, BS = 5 * math.cos(t * 6.5), HOP = 0.12 * math.abs(math.sin(t * 6.5)), HT = 20 - 12 * sw, HU = 4 + 4 * nod, RA = { 20 * sw, -8 }, LA = { 20 * sw, -8 }, RL = 6 * sw, LL = -6 * sw })
  local hj = j.r.Head.Position; reach(b, "L", (hb + V(0, 0.95, 0)):Lerp(hj + V(0.05, 1.35, 0), key(t, { 0.25, 0, 0.62, 1 })), 1)
  local c = _G.CAM7 or { 0.6, 14.6, 2.9, 0.42, 4.6, 2.2, 53 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.12, u, T, 0.35), c[7]
end)
shot(8, "s8 kept drawing", function(t, u, d, T)                                    -- INSERT: the board is turned to the aisle, so her arm runs ALONG the paper from the side and hides nothing on it
  class(T); hale(T)
  local st = math.sin(t * 17); local press = ease((t - 0.8) / 0.2); local A8 = rad(50); local n, l = V(math.sin(A8), 0, -math.cos(A8)), V(math.cos(A8), 0, math.sin(A8))   -- n = out of the paper to the lens, l = the picture's left
  local c = JD["Drawing board"].Position; local foot = CF(c.X, 1.9, c.Z); local rock = CFrame.Angles(rad(1.6) * press * math.sin(t * 30), 0, rad(1.2) * press * math.sin(t * 24))
  for _, q in JD:GetChildren() do if q:IsA("BasePart") then
    if q.Name:find("^Drawing") then q.CFrame = foot * CFrame.Angles(0, -A8, 0) * rock * foot:Inverse() * q.CFrame
    elseif q.Name:find("^Crayon") or q.Name:find("^Tin") then q.CFrame += -n * 0.52 - V(0, 0, c.Z - q.Position.Z) * 0 - l * 0.1 + V(0, 0, -0.3) end end end
  for _, q in JD:GetChildren() do if q.Name:find('^Name card') then q.CFrame += V(1.0, 0, 0.3) end end
  local bd, jx, edge = strokes(0.3 + 0.55 * u, math.floor(t * 9))
  local tip = (bd.CFrame * CF(jx + 0.075 * st, edge + 0.01, -bd.Size.Z / 2 - 0.02)).Position
  local grip = tip + l * 0.30 + n * 0.24 + V(0, -0.10, 0)
  local j = rig("Junie"); face(j, "Junie_calm"); local sh = grip + l * 0.98 + V(0, 0.53, 0) + n * 0.22                      -- where her near shoulder has to be
  put(j, 0, 0, SEAT, 8, { BF = 34 + 3 * press + 1.5 * st, BT = 3 * st, HU = -5 + 2 * math.sin(T * 5), HT = -10 + 2 * st, BS = -4, RA = { 70, 0 }, LA = { -30, 0 }, RL = -115, LL = -115 }, true)
  local w = (j.r.Torso.CFrame * CF(j.r.Torso.Size.X / 2 + j.r["Right Arm"].Size.X / 2, 0.5 * j.k, 0)).Position
  for _, q in { "HumanoidRootPart", "Torso", "Head", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do j.r[q].CFrame += sh - w end
  reach(j, "R", grip); local hd = hand(j, "R")
  local cr = box("RedCrayon", V(0.42, 0.055, 0.055), C(206, 34, 30)); local dir = (hd - tip); local len = dir.Magnitude + 0.12; dir = dir.Unit
  for i, q in { { 0.02, 0.02 }, { 0.045, 0.034 }, { 0.07, 0.048 } } do local c = box("CrayonTip" .. i, V(0.03, q[2], q[2]), C(206, 34, 30)); c.CFrame = CFrame.lookAt(tip + dir * (q[1] - 0.005), tip + dir) * CFrame.Angles(0, rad(90), 0) end
  local wrap = box("CrayonWrap", V(0.2, 0.074, 0.074), C(150, 22, 26)); wrap.Size = V(len - 0.13, 0.074, 0.074); wrap.CFrame = CFrame.lookAt(tip + dir * (0.13 + (len - 0.13) / 2), tip + dir) * CFrame.Angles(0, rad(90), 0)
  cr.Size = V(0.07, 0.062, 0.062); cr.CFrame = CFrame.lookAt(tip + dir * 0.105, tip + dir) * CFrame.Angles(0, rad(90), 0)
  local b = rig("BoyCoat", "Boy"); local f = math.sin(t * 5.5); local at = bd.Position + n * 2.1 - l * (1.75 + 0.03 * f - 0.08 * ease(t / 0.6)); local to = -n + l * 0.35; put(b, at.X, -at.Z, 0, math.deg(math.atan2(to.X, -to.Z)), { BF = 14 + 6 * ease(t / 0.6), BS = -5 * f, HT = 4, HU = -6, RA = { 12, 4 }, LA = { 20, 0 }, RL = 5 * f, LL = -5 * f }); face(b, "Boy_worry")
  local m = bd.Position; local v = _G.CAM8 or { 4.4, 0.8, 0.2, 0.24, 44 }                                          -- distance, height over the board, aim left, aim up, fov
  return move(m + n * v[1] + l * v[3] + V(0, v[2], 0), m + l * v[3] + V(0, v[4], 0), 0.12, u, T, 0.35), v[5]
end)

---------------------------------------------------------------- driver (recorder: count / frame / tile / finish; overlap_check: ACTORS / PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4) + 0) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS = M.count(), A, P
local loaded, hold = false, nil
local function preload()
  local list = {}; local q = Instance.new("Part"); q.Name = "FacePre"; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.Size = Vector3.one; q.Transparency = 1; q.CFrame = CF(0, -950, 0); q.Parent = P
  for _, id in FACES do local d = Instance.new("Decal"); d.Texture = id; d.Parent = q; list[#list + 1] = d end
  local bad = 0; game:GetService("ContentProvider"):PreloadAsync(list, function(_, st) if st ~= Enum.AssetFetchStatus.Success then bad += 1 end end)
  if bad > 0 then warn("Class Photo: " .. bad .. " faces not loaded") end; task.wait(0.5)
end
-- Studio stands the camera upright again when a call ends: the sideways view is held on every rendered frame until finish()
local function look(cf, fov) M.held = { cf, fov }; cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov
  if not hold then if _G.CPHold then _G.CPHold:Disconnect() end; hold = game:GetService("RunService").RenderStepped:Connect(function() cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = M.held[1]; cam.FieldOfView = M.held[2] end); _G.CPHold = hold end end
function M.frame(i)
  if not loaded then Moods.apply("class"); for _, g in SET:GetDescendants() do if g.Name == "Glare" and g:IsA("SurfaceGui") then g.Enabled = true end end; preload(); loaded = true end
  local T = i / FPS; local s = S[1]; for _, q in S do if math.ceil(q.t0 * FPS - 1e-4) <= i then s = q end end
  local t = math.max(0, T - s.t0); table.clear(used)
  local pc = SET.Desks.r3c3.Pencil; pc.CFrame = base(pc)
  for _, d in SET.Desks.r1c1.Bag:GetDescendants() do if d:IsA("BasePart") then d.CFrame = base(d) + V(0, s.name:find("^s6") and -900 or 0, 0) end end   -- her bag stands where he does in s6: gone for that shot
  for _, n in { "RedCrayon", "RollCrayon", "Sheet", "YellowCrayon", "Uncoloured", "CrayonWrap", "CrayonTip1", "CrayonTip2", "CrayonTip3", "Un1", "Un2", "Un3", "Un4", "Un5", "Un6", "Un7" } do local q = P:FindFirstChild(n); if q then q.Position = V(0, -900, 0) end end
  if SHOT ~= s or M.last ~= i - 1 then SHOT = s; table.clear(SEEN) end; M.last = i; NEWFACE = false; room(T); local cf, vf = s.fn(t, t / s.d, s.d, T)
  for n, q in RIG do if used[n] then settle(q); if q.away then q.away = nil; q.r.Parent = A end elseif not q.away then q.away = true; q.r.Parent = nil end end
  local who = RIG.Boy; if s.name:find("^s4") then who = RIG.Hale elseif s.name:find("^s8") then who = RIG.Junie end   -- the strong fill on the character (stage 3), as in the approved stills
  local f = box("Fill", Vector3.one * 0.2, C(255, 255, 255)); f.Transparency = 1; local l = f:FindFirstChildOfClass("PointLight"); if not l or l.Brightness ~= 0.75 then if l then l:Destroy() end; l = Instance.new("PointLight"); l.Color = C(255, 246, 236); l.Range = 13; l.Brightness = 0.75; l.Shadows = false; l.Parent = f end
  local h = who.r.Head.Position; f.Position = h + (cf.Position - h).Unit * math.min(4, (cf.Position - h).Magnitude * 0.7) + V(0, 1.2, 0)
  look(cf * CFrame.Angles(0, 0, rad(90)), math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))); M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=class", i, s.name:match("^%S+")) .. (NEWFACE and " newface" or "")
end
function M.tile(p, fov) look(M.view.cf * CFrame.Angles(rad(p), 0, 0), fov); return string.format("%.4f", M.view.vfov) end
function M.finish()
  if hold then hold:Disconnect(); hold = nil end; cam.CameraType = Enum.CameraType.Fixed
  for d, h in home do d.CFrame = h end; P:ClearAllChildren(); for _, q in RIG do q.r:Destroy() end; table.clear(RIG); LEAF = {}
end
return M
