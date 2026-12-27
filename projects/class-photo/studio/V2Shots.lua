-- Class Photo V1: shots s1-s8 (shots.md), 30 fps, all in the classroom. Layout axes: x east, y north, z up (world = x, z, -y).
-- Every pose is a pure function of time, so any frame renders alone. Same pose channels as poser.luau; the set's moving pieces go back home in finish().
assert(workspace:GetAttribute("ClassPhoto"), "not Class Photo's own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CP_Cast; local Moods = require(SS.CPMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local SET = workspace.SET_CLASSROOM
local FACES = { Boy_puzzled = "rbxassetid://120585793843255", Boy_count_a = "rbxassetid://136941298629372", Boy_count_b = "rbxassetid://73558049899273", Boy_worry = "rbxassetid://110588030755917", Boy_afraid = "rbxassetid://138392557986877", Boy_shock = "rbxassetid://136320526087136", Boy_urgent_a = "rbxassetid://128238143409940", Boy_urgent_b = "rbxassetid://94252260432572", Boy_sadsmile = "rbxassetid://112967450767896", Junie_calm = "rbxassetid://87657553279514", Junie_frown = "rbxassetid://128743000942733", Hale_firm = "rbxassetid://111222665478193", Hale_firm_a = "rbxassetid://117345559975751", Hale_firm_b = "rbxassetid://119462886757597", Hale_stern_lid = "rbxassetid://125473930248344", Hale_sad = "rbxassetid://140496068684902" }
local FPS, CUTS = 30, { 0, 1.63, 2.74, 4.45, 6.57, 8.48, 9.86, 11.14, 12.292, 13.341, 14.103, 15.439, 16.349, 17.062, 17.866, 18.554, 19.579, 20.374, 21.284, 22.267, 23.21, 24.169, 24.825, 25.655, 27.382, 28.202, 29.342, 30.722, 31.882, 32.742, 34.042, 35.022, 35.682, 37.382 }   -- each cut = the first word of its row (words.json)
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

-- Roblox's own R6 walk (animation 180426354), its limb swings read key by key; led by the distance walked, w scales it to a room's pace (zaiyh 2026-12-27: "We have built-in animations for this stuff")
local WALK = { RL = { 45, 36, 13, -16, -45, -67, -74, -47, 0, 33, 43 }, LL = { -59, -66, -52, -26, 2, 31, 45, 33, 1, -28, -50 }, RA = { -45, -29, 2, 25, 44, 58, 63, 48, 16, -18, -41 }, LA = { 56, 48, 30, 12, -8, -24, -30, -17, 5, 27, 51 } }
local function walk(q, dist, w, k, o)
  local u = (dist / (8 * q.k * math.sin(rad(60 * w)))) % 1 * 11; local i = math.floor(u); local p = {}
  for c, l in WALK do p[c] = lerp(l[i % 11 + 1], l[(i + 1) % 11 + 1], u - i) * w * k end
  p.RA, p.LA = { p.RA * 0.8, 0 }, { p.LA * 0.8, 0 }; for c, v in o or {} do p[c] = v end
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
    local big = ease(math.sin(T * 2.6 + n * 2.4) * 2 - 0.7)                       -- now and then: sits up, turns, a page goes over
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

shot(1, "s1 counted", function(t, u, d, T)                                         -- FULL, PULL: he stands turned to the photo and counts along it with one hand; feet still, no sway
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  clearcard(); local g = clamp((t + 0.1) / 1.6); local q = _G.B1 or { 30.15, 11.7, 142 }
  put(b, q[1], q[2], 0, q[3], { BF = 3, HU = 2 - 5 * math.abs(math.sin(math.pi * 3 * g)), HT = lerp(8, -4, ease(g)), RA = { 0, 0 }, LA = { 80, 0 }, RL = 3, LL = -3 })
  reach(b, "L", tap(t, -0.1, 1.5, 3, 11.9, 10.5, 2.5, 0.22) - V(0.05, 0, 0)); face(b, t < 1.1 and counting(T) or "Boy_puzzled")
  local c = _G.CAM1 or { 13.0, -17.0, 5.7, 29.6, 10.7, 2.1, 23.5 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), -0.12, u, T, 0.45, nil, -11 * (1 - out(t / 0.25))), c[7]
end)
shot(2, "s2 class photo", function(t, u, d, T)                                     -- WAIST: turned to the photo, his hand goes along the front row and rests on the last face; then he looks up at the rest
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  clearcard(); local back = key(t, { 0.66, 0, 0.95, 1 }); local q = _G.B2 or { 30.1, 10.2, 26 }
  put(b, q[1], q[2], 0, q[3], { BF = 4 - 2 * back, HT = -6 + 6 * back, HU = -4 + 10 * back, RA = { 85, 0 }, LA = { 0, 0 }, RL = 3, LL = -3 })
  reach(b, "R", tap(t, -0.12, 0.62, 2, 12.1, 11.4, 2.75, 0.05) - V(0.05, 0, 0)); face(b, t < 0.66 and counting(T) or "Boy_puzzled")
  local c = _G.CAM2 or { 26.7, 15.2, 3.4, 31.0, 10.3, 2.95, 54 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.10, u, T, 0.4, W(c[4], c[5] - 0.32, c[6])), c[7]
end)
shot(3, "s3 twenty desks", function(t, u, d, T)                                    -- WIDE: from the back of the room down the aisle; he alone is on his feet, an ordinary walk past the blackboard, his head turned to the desks
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  local q = _G.B3 or { 7.4, 10.0, 3.7, 92 }; local x = q[1] + q[3] * t
  put(b, x, q[2], 0, q[4], walk(b, x, 0.55, 1, { HT = key(t, { 0.1, -62, 1.4, -34 }), HU = -3, BF = 2 })); face(b, counting(T))
  local c = _G.CAM3 or { 11.0, -26.0, 11.6, 13.1, 4.0, 0.8, 49 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.14, u, T, 0.3), c[7]
end)
shot(4, "s4 never count", function(t, u, d, T)                                     -- WAIST: Miss Hale stands facing along the wall to the card, taps it twice in front of her, then turns her head to the class
  class(T); junie(T); local h = rig("Hale"); local q = _G.B4 or { 30.3, 6.9, 4, 8.48, 3.7 }
  local kn = math.max(math.sin(math.pi * clamp((t - 0.15) / 0.24)), math.sin(math.pi * clamp((t - 0.5) / 0.24))); local turn = key(t, { 0.75, 0, 1.1, 1 })
  put(h, q[1], q[2], 0, q[3], { LA = { 0, 0 }, RA = { 85, 0 }, BF = 3, HT = 26 + 34 * turn, HU = -2 - 3 * turn, RL = 3, LL = -3 })
  for _, d in COATS[1][1] do d.CFrame += V(0, -900, 0) end
  reach(h, "R", W(31.72 - 0.3 * kn, q[4], q[5]), 1); face(h, "Hale_stern_lid")
  local c = _G.CAM4 or { 21.6, 10.8, 4.9, 31.0, 7.9, 3.7, 62 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), 0.14, u, T, 0.4), c[7]
end)
shot(5, "s5 has to go", function(t, u, d, T)                                       -- FULL: from the hall, the whole doorway round him: he faces it, and us, and backs away from it into the room
  class(T); junie(T); local b = rig("BoyCoat", "Boy")
  local w = clamp((t + 0.1) / 2.05); local q = _G.B5 or { 31.8, 16.6, 26.6, 15.85, 82 }
  put(b, lerp(q[1], q[3], w), lerp(q[2], q[4], w), 0, q[5], walk(b, -5.25 * w, 0.42, 1, { BF = -3, HU = 3 }))
  face(b, t < 0.3 and "Boy_worry" or "Boy_afraid")
  local c = _G.CAM5 or { 39.4, 16.9, 3.8, 30.0, 16.5, 3.7, 68 }
  return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), -0.05, u, T, 0.4), c[7]
end)
shot(6, "s6 told Junie", function(t, u, d, T)                                      -- FULL: he comes round behind her chair and leans in beside her head; she goes on drawing
  class(T); hale(T); junie(T); strokes(0.3, 0); local b = rig("BoyCoat", "Boy"); local q = _G.B6 or { 0.6, -1.75 }
  local w = clamp((t + 0.35) / 0.55); local mv = 1 - ease((t - 0.08) / 0.12); local lean = ease((t - 0.22) / 0.24); local bob = math.sin(T * 9)
  put(b, lerp(1.9, q[1], w), q[2], 0, 352, walk(b, 1.3 * w, 0.4, mv, { BF = 16 * lean, BS = -8 * lean, HU = 3 + 8 * lean + 2 * bob * lean, HT = 34 * lean, LA = { -14 * lean, 0 }, RA = { -14 * lean, 0 } }))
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
  class(T); hale(T); strokes(0.3, 0); local q = _G.B7 or { 1.95, 5.0, 332, -1.06, 5.0, 10 }
  local w = key(t, { -0.35, 0, 0.62, 1 }); local mv = 1 - ease((t - 0.42) / 0.2); local st = ease((t - 0.45) / 0.25); local bob = math.sin(T * 8) * st
  local b = rig("BoyCoat", "Boy"); local x = lerp(q[1] + 1.9, q[1], w); put(b, x, q[2], 0, lerp(290, q[3] + 20, st), walk(b, 1.9 * w, 0.45, mv, { HU = 3 + 2 * bob, HT = 26 * st }))
  face(b, "Boy_" .. (math.floor(T * 7) % 2 == 0 and "urgent_a" or "urgent_b"))
  local j = rig("Junie"); face(j, "Junie_calm"); local pw = math.sin(t * 13); put(j, q[4], q[5], 0, q[6], { BF = 2, HU = -16 + 2 * math.sin(t * 4), HT = -4, RA = { 58, -14 }, LA = { 52, -8 }, RL = 2, LL = -2 })   -- on her feet and still drawing: the board on her arm, the red crayon going
  local tc = j.r.Torso.CFrame; local bd = box("HeldBoard", V(1.15, 0.05, 0.85), C(120, 74, 44)); bd.CFrame = tc * CF(0, -0.32 * j.k, -1.62 * j.k) * CFrame.Angles(rad(28), 0, 0); local pg = box("HeldSheet", V(1.03, 0.02, 0.74), C(250, 247, 236)); pg.CFrame = bd.CFrame * CF(0, 0.035, 0)
  local tip = (pg.CFrame * CF(0.12 + 0.12 * pw, 0.01, 0.05)).Position; reach(j, "R", tip + tc.RightVector * 0.28 + V(0, 0.34, 0), 1); local hd = hand(j, "R"); local cr = box("HeldCrayon", V(0.07, 0.07, 0.5), C(206, 34, 30)); cr.Size = V(0.075, 0.075, (hd - tip).Magnitude + 0.1); cr.CFrame = CFrame.lookAt((hd + tip) / 2, tip)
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
  local b = rig("BoyCoat", "Boy"); local f = math.sin(t * 5.5); local at = bd.Position + n * 2.1 - l * (1.75 + 0.03 * f - 0.08 * ease(t / 0.6)); local to = -n + l * 0.35; put(b, at.X, -at.Z, 0, math.deg(math.atan2(to.X, -to.Z)), { BF = 14 + 6 * ease(t / 0.6), HT = 4, HU = -6 + 2 * f, RA = { 4, 0 }, LA = { 4, 0 }, RL = 2, LL = -2 }); face(b, "Boy_worry")
  local m = bd.Position; local v = _G.CAM8 or { 4.4, 0.8, 0.2, 0.24, 44 }                                          -- distance, height over the board, aim left, aim up, fov
  return move(m + n * v[1] + l * v[3] + V(0, v[2], 0), m + l * v[3] + V(0, v[4], 0), 0.12, u, T, 0.35), v[5]
end)

---------------------------------------------------------------- the hall (s9-s20). Wall of photos on x 206.8, he goes north along it. He is always turned TO the glass, so the hand goes forward (zaiyh 2026-12-27)
local HALL = workspace.SET_HALLWAY; local HX, HP, HG, HL = 206.78, {}, {}, {}
for i = 1, 5 do local m = HALL["HallPhoto" .. i]; HP[i] = { parts(m), CF(206.84, 3.15, -(10 + 2.8 * (i - 1))) }; for _, g in m:GetDescendants() do if g:IsA("SurfaceGui") and g.Name == "Glare" then for _, f in g:GetChildren() do if f:IsA("Frame") then local x = f:GetAttribute("HomeX") or f.Position.X.Scale; f:SetAttribute("HomeX", x); HG[#HG + 1] = { f, x, g } end end end end end
for i = 1, 4 do HL[i] = { parts(HALL.Lamps["Lamp" .. i]), CF(W(200, 4 + 12 * (i - 1), 12)) } end
local function hang(i, cf) for _, d in HP[i][1] do d.CFrame = (cf or HP[i][2]) * HP[i][2]:Inverse() * base(d); if cf and d.Name == "Wire" then d.CFrame += V(0, -900, 0) end end end
local function hall(T, clear)                                                      -- lamps sway on their chains; clear 0..1 slides the bar of sun off the glass
  for i, q in HL do local s = q[2] * CFrame.Angles(rad(5 * math.sin(T * 1.9 + i)), 0, rad(3 * math.sin(T * 1.5 + i * 2))) * q[2]:Inverse(); for _, d in q[1] do d.CFrame = s * base(d) end end
  for i = 1, 5 do hang(i) end
  for _, g in HG do g[3].Enabled = clear < 1; g[1].Position = UDim2.new(g[2] - 0.7 * clear, 0, g[1].Position.Y.Scale, 0) end
end
local function carry(b, up, fwd, tilt) hang(2, b.r.Torso.CFrame * CF(0, up, -fwd) * CFrame.Angles(rad(tilt or 0), 0, 0) * CFrame.Angles(0, rad(-90), 0)) end   -- the photo he took down, its picture away from him
local function cams(n, c) return _G["CAM" .. n] or c end
local function lens(c, zoom, u, T, amp, roll) return move(W(c[1], c[2], c[3]), W(c[4], c[5], c[6]), zoom, u, T, amp or 0.4, nil, roll), c[7] end

shot(9, "s9 old photos", function(t, u, d, T)                                      -- WIDE: small in the long hall, a quick ordinary walk along the row of photos; another class files past the far end
  hall(T, 0); local b = rig("BoyCoat", "Boy"); local y = 3.2 + 5.6 * t
  put(b, 204.5, y, 0, 0, walk(b, y, 0.7, 1, { BF = 4, HT = -34 * ease(t / 0.8) })); face(b, "Boy_worry")
  for k = 0, 4 do local f = rig("K" .. k + 3, "Far" .. k); local x = 193 + 3 * k + 3 * t; put(f, x, -9, 0, 90, walk(f, x + k * 1.3, 0.5, 1)) end
  return lens(cams(9, { 201.5, 27, 2.6, 203.9, 8, 3.3, 58 }), 0.14, u, T, 0.35)
end)
shot(10, "s10 in the hall", function(t, u, d, T)                                   -- WAIST: turned to last year's photo, he wipes the dust off the glass
  hall(T, 0); local b = rig("BoyCoat", "Boy"); local w = math.sin(t * 11)
  put(b, 205.1, 9.3, 0, 42, { BF = 4, HT = 2, HU = 1, RA = { 85, 0 }, RL = 3, LL = -3 }); reach(b, "R", W(HX, 10.05 + 0.28 * w, 2.95 + 0.1 * math.cos(t * 11))); face(b, "Boy_worry")
  return lens(cams(10, { 203.6, 14.2, 3.7, 205.6, 9.6, 2.9, 46 }), 0.12, u, T)
end)
shot(11, "s11 last year", function(t, u, d, T)                                     -- FULL: from the other side, he counts along it, three taps
  hall(T, 0); local b = rig("BoyCoat", "Boy"); local g = clamp((t + 0.1) / 1.15); local f = g * 3; local i = math.floor(f); f = clamp((f - i) * 1.6)
  put(b, 205.0, 10.7, 0, 132, { BF = 3, HU = -4 * math.sin(math.pi * f), HT = lerp(8, -2, ease(g)), LA = { 80, 0 }, RL = 3, LL = -3 })
  reach(b, "L", W(HX - 0.22 * math.sin(math.pi * f), lerp(10.8, 9.5, math.min(3, i + ease(f)) / 3), 2.7)); face(b, t < 1.1 and counting(T) or "Boy_puzzled")
  return lens(cams(11, { 204.5, 3.0, 3.6, 205.6, 10.2, 2.4, 47 }), 0.12, u, T)
end)
shot(12, "s12 year before", function(t, u, d, T)                                   -- WIDE: the whole row of photos, him small beside it, on to the next frame
  hall(T, 0); local b = rig("BoyCoat", "Boy"); local y = 9.4 + 3.4 * t
  put(b, 205.0, y, 0, 0, walk(b, y, 0.55, 1, { BF = 3, HT = 4 })); face(b, "Boy_worry")
  return lens(cams(12, { 196.6, 31.0, 3.8, 205.2, 11.5, 3.3, 68 }), 0.14, u, T, 0.35)
end)
shot(13, "s13 twenty-one", function(t, u, d, T)                                    -- FULL, low: his hand goes along the older photo and stops on the last face
  hall(T, 0); local b = rig("BoyCoat", "Boy"); local g = ease((t + 0.1) / 0.42); local r = ease((t - 0.42) / 0.2)
  put(b, 205.1 - 0.12 * r, 12.0, 0, 42, { BF = 4 - 5 * r, HT = 2, HU = 2 + 4 * r, RA = { 85, 0 }, RL = 3, LL = -3 }); reach(b, "R", W(HX, lerp(12.2, 13.1, g), 2.75)); face(b, t < 0.42 and counting(T) or "Boy_afraid")
  return lens(cams(13, { 203.9, 19.3, 3.5, 205.5, 12.2, 2.4, 53 }), 0.12, u, T)
end)
shot(14, "s14 same boy", function(t, u, d, T)                                      -- WIDE from behind: he backs off a step and looks from one photo to the next
  hall(T, 0); local b = rig("BoyCoat", "Boy"); local w = clamp((t + 0.12) / 0.6); local x = 205.2 - 0.95 * w
  put(b, x, 12.9, 0, 78, walk(b, x, 0.35, 1 - ease((t - 0.36) / 0.14), { HT = key(t, { 0.15, -24, 0.55, 40 }), HU = 2 })); face(b, "Boy_afraid")
  return lens(cams(14, { 197.6, -6.5, 5.0, 205.0, 13.4, 3.4, 65 }), 0.10, u, T)
end)
shot(15, "s15 back row", function(t, u, d, T)                                      -- INSERT: the sun slides off the glass and there he is; then the photo tips off its hook in his hands
  hall(T, ease((t + 0.12) / 0.28)); local l = ease((t - 0.44) / 0.25)
  hang(2, HP[2][2] * CF(-0.16 * l, 0.1 * l, 0) * CFrame.Angles(0, 0, rad(-7 * l)))
  return lens(cams(15, { 203.2, 13.7, 3.3, 206.8, 13.98, 3.32, 19 }), 0.14, u, T, 0.35, 4 * (1 - u))
end)
shot(16, "s16 every time", function(t, u, d, T)                                    -- WIDE: he carries it up the hall past the others: the same red jumper in every one
  hall(T, 1); local b = rig("BoyCoat", "Boy"); local y = 15.9 + 1.7 * t; local p = walk(b, y, 0.4, 1, { BF = 1, HT = key(t, { 0.3, 0, 0.6, -38 }) }); p.RA, p.LA = { 46, -2 }, { 46, -2 }
  put(b, 204.7, y, 0, 0, p); carry(b, -0.72, 1.2, 0); face(b, "Boy_afraid")
  return lens(cams(16, { 195.6, 21.2, 3.6, 206.4, 17.2, 2.75, 65 }), -0.14, u, T)
end)
shot(17, "s17 red jumper", function(t, u, d, T)                                    -- WAIST: he leans in to the oldest one, nose to nose with the boy in the red jumper
  hall(T, 1); local b = rig("BoyCoat", "Boy"); local s = ease((t - 0.3) / 0.13)
  put(b, 205.75, 20.9, 0, 26, { BF = 5 + 5 * ease(t / 0.4), HT = 14, HU = 2 + 3 * s, RA = { 10, 0 }, LA = { 10, 0 }, RL = 3, LL = -3 }); hang(2, HP[2][2] * CF(0, -900, 0)); face(b, s < 0.5 and "Boy_worry" or "Boy_shock")
  return lens(cams(17, { 203.5, 23.6, 3.45, 206.6, 21.5, 3.2, 54 }), 0.14, u, T)
end)
shot(18, "s18 never older", function(t, u, d, T)                                   -- INSERT: one year held under another: the same boy, the same size
  hall(T, 1); local b = rig("BoyCoat", "Boy"); local k = out((t + 0.05) / 0.32)
  put(b, 205.6, 24.3, 0, 150, { BF = 5, HU = -4, HT = 6, LA = { 60, 0 }, RA = { 0, 0 }, RL = 3, LL = -3 }); face(b, "Boy_shock")
  local z = lerp(1.2, 2.12, k); hang(2, CF(206.55, z, -21.2)); reach(b, "L", W(206.45, 22.75, z - 0.35))
  return lens(cams(18, { 204.0, 22.0, 3.05, 206.8, 22.15, 2.95, 44 }), 0.10, u, T, 0.35)
end)
shot(19, "s19 looked down", function(t, u, d, T)                                   -- CLOSE: his head goes slowly down
  hall(T, 1); local b = rig("BoyCoat", "Boy"); local k = key(t, { 0.05, 0, 0.45, 1 })
  put(b, 204.6, 20.4, 0, 4, { BF = 1 + 3 * k, HU = lerp(0, -36, k), HT = lerp(-16, 0, k), RL = 2, LL = -2 }); hang(2, HP[2][2] * CF(0, -900, 0)); face(b, t < 0.5 and "Boy_shock" or "Boy_afraid")
  return lens(cams(19, { 203.9, 24.6, 2.2, 204.6, 20.4, 2.95, 38 }), 0.12, u, T, 0.3)
end)
shot(20, "s20 red jumper", function(t, u, d, T)                                    -- INSERT: the zip goes down, the coat opens, red
  hall(T, 1); local b = rig("BoyCoat", "Boy"); local zip, op = ease((t + 0.05) / 0.25), out((t - 0.2) / 0.3); hang(2, HP[2][2] * CF(0, -900, 0))
  put(b, 204.6, 20.4, 0, 0, { BF = -2, HU = -18, RL = 2, LL = -2, RA = { 60, 0 }, LA = { 60, 0 } }); face(b, "Boy_shock"); local tc = b.r.Torso.CFrame
  local z = lerp(0.5, -0.55, zip); for sg, side in { [1] = "R", [-1] = "L" } do reach(b, side, (tc * CF(sg * lerp(0.1, 0.95, op), z, lerp(-0.62, -0.95, op))).Position) end
  b.post = function(q) for sg, n in { [1] = "CoatFrontR", [-1] = "CoatFrontL" } do local m = q.r[n]; local h = tc * CF(sg * 0.76, 0, -0.42) * CFrame.Angles(0, sg * rad(-72 * op), 0) * CF(-sg * 0.76, 0, 0.42) * tc:Inverse()
    for _, x in m:GetDescendants() do if x:IsA("BasePart") and not x.Name:find("[Ss]ide") and x.Name ~= "Shoulder" then x.CFrame = h * x.CFrame end end end
    for _, n in { "SnapsL", "SnapsR" } do for _, x in q.r[n]:GetChildren() do x.CFrame += V(0, op > 0.02 and -900 or 0, 0) end end end
  return lens(cams(20, { 204.6, 24.4, 2.5, 204.6, 20.4, 2.45, 50 }), 0.25, u, T, 0.3, -4 * (1 - u))
end)

---------------------------------------------------------------- the classroom again (s21-s33): from here he wears the red jumper and his coat hangs on the bare peg
local PEG = Instance.new("Folder"); PEG.Name = "NavyCoat"; PEG.Parent = P
for _, d in SET.DoorWall["Coat 1"]:GetDescendants() do if d:IsA("BasePart") then local c = d:Clone(); c.CFrame = base(d) + V(0, 0, -6); c:SetAttribute("Home", c.CFrame); c.Anchored = true; c.Color = d.Name == "Button" and C(236, 236, 240) or (d.Name == "coat" or d.Name == "Sleeve") and C(70, 84, 160) or C(40, 48, 100); c.Parent = PEG end end
local REG = SS.CP_Props.RegisterOpen:Clone(); REG.Parent = P; REG.Ribbon:Destroy(); for _, d in REG:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false; d.CanQuery = false end end
local PAGE = { "rbxassetid://94904910279191", "rbxassetid://116151979924046" }
local function late(T, two) class(T); JD.Drawing:FindFirstChildOfClass("Decal").Texture = PAGE[two and 2 or 1] end
local function near(T, o) local j = junie(T); local p = { RA = { 70, 0 }, LA = { 80 + 3 * math.sin(T * 9), -6 + 4 * math.sin(T * 9) }, HU = -8, HT = 6, BF = 8, BT = 0, RL = 0, LL = 0 }; for c, v in o or {} do p[c] = v end; put(j, o and o.x or -0.8, 0, SEAT, 0, p, true); return j end
local function hop(q, x0, y0, x1, y1, a, f0, f1, p) local k = q.k; p = table.clone(p); p.RL, p.LL = 90 * a, 90 * a; pose(q, CF(lerp(x0, x1, a), lerp(3.02 * k, SEAT + 0.02 + 1.42 * k, a) + 0.45 * math.sin(math.pi * a), -lerp(y0, y1, a)) * CFrame.Angles(0, -rad(lerp(f0, f1, a)), 0), p) end   -- up onto the chair (a 0 to 1), or down off it
local function noarm(q, n) q.post = function(r) r.r[n].CFrame += V(0, -900, 0) end end                                                                   -- two on one chair: the inner arm has no room (cast.md)
local function book(h, up, fwd, tilt) local cf = h.r.Torso.CFrame * CF(0, up, -fwd) * CFrame.Angles(rad(tilt), 0, 0); REG:PivotTo(cf); return cf end

shot(21, "s21 roll call", function(t, u, d, T)                                     -- WIDE: hands go up one after another; Miss Hale walks the front with the register; he steps into line by the door
  late(T); junie(T); local n = 0
  for r = 1, 4 do for c = 1, 5 do if not (r == 1 and c == 1) then n += 1; local k = ease((t + 0.16 - 0.07 * n) / 0.2); if n % 4 ~= 0 and k > 0 then local q = rig("K" .. n); put(q, COLS[c], ROWS[r], SEAT, 0, { LA = { lerp(70, 172, k), 2 }, RA = { 66, 0 }, HU = lerp(-14, 6, k), BF = 2 }, true) end end end end
  local h = rig("Hale"); face(h, "Hale_firm"); local x = 19.4 + 1.9 * t; put(h, x, 9.6, 0.12, 90, walk(h, x, 0.35, 1, { HU = -10, LA = { 62, -8 }, RA = { 62, -8 } })); book(h, -0.1, 1.9, 40)
  local b = rig("Boy", "BoyRed"); local w = clamp((t + 0.1) / 0.75); local bx = lerp(30.6, 29.6, w); put(b, bx, 12.6, 0, 262, walk(b, bx, 0.4, 1 - ease((t - 0.55) / 0.15), { HU = 5 * ease((t - 0.6) / 0.2) })); face(b, "Boy_worry")
  return lens(cams(21, { -3.0, -5.6, 8.8, 22.0, 3.6, 2.6, 74 }), 0.05, u, T, 0.3)
end)
shot(22, "s22 skipped", function(t, u, d, T)                                       -- INSERT: the pen jumps the one empty line and ticks JUNIE
  late(T); junie(T); local h = rig("Hale"); face(h, "Hale_firm"); put(h, 27.0, 9.6, 0.12, 90, { BF = 2, HU = -8, LA = { 74, -10 }, RA = { 74, 0 } })
  local cf = book(h, 0.15 + 0.02 * math.sin(T * 7), 2.25, 62); local function at(fx, fy, up) return (cf * CF((fx - 0.5) * 1.64, 0.1 + (up or 0), (fy - 0.5) * 1.17)).Position end
  local j = ease((t - 0.12) / 0.16); local k = ease((t - 0.3) / 0.1); local tip = at(lerp(0.905, 0.885, j) + 0.03 * k, lerp(0.42, 0.75, j) - 0.05 * k, 0.02 + 0.12 * math.sin(math.pi * j))
  local patch = box("TickPatch", V(0.15, 0.012, 0.15), C(248, 240, 218)); patch.CFrame = cf * CF(0.405 * 1.64, k > 0.5 and -0.4 or 0.108, 0.232 * 1.17)
  local grip = tip + cf.RightVector * 0.3 + cf.LookVector * -0.22 + cf.UpVector * 0.3; reach(h, "R", grip + cf.RightVector * 0.1); local hd = hand(h, "R"); local pen = box("Pen", V(0.024, 0.024, 0.5), C(40, 110, 78)); pen.Size = V(0.024, 0.024, (hd - tip).Magnitude + 0.1); pen.CFrame = CFrame.lookAt((hd + tip) / 2, tip)
  h.post = function(q) for _, d in q.r:GetDescendants() do if d:IsA("BasePart") and (d == q.r.Head or d.Parent:IsA("Accessory")) then d.CFrame += V(0, -900, 0) end end end   -- the lens stands where her head is
  local v = cams(22, { 0.42, 1.62, 0.12, 0.40, 0.12, 57 }); local eye, to = (cf * CF(v[1], v[2], v[3])).Position, (cf * CF(v[4], 0, v[5])).Position; local m = move(eye, to, 0.12, u, T, 0.3); return m, v[6]
end)
shot(23, "s23 my name", function(t, u, d, T)                                       -- WIDE: his hand goes up by the door, alone
  late(T); junie(T); local b = rig("Boy", "BoyRed"); local a = ease((t + 0.05) / 0.4); put(b, 29.6, 12.6, 0, 236, { RA = { 170 * a, 2 }, LA = { 0, 0 }, HU = 4 + 4 * a, RL = 2, LL = -2 }); face(b, t < 0.45 and "Boy_urgent_a" or "Boy_worry")
  return lens(cams(23, { 9.5, 4.6, 4.8, 29.0, 12.4, 3.6, 66 }), 0.12, u, T, 0.35)
end)
shot(24, "s24 always has", function(t, u, d, T)                                    -- CLOSE: she stops, turns back and looks straight at him; then her head goes down
  late(T); junie(T); local h = rig("Hale"); local k = ease((t + 0.3) / 0.5); local dn = ease((t - 0.95) / 0.35)
  put(h, 26.8, 9.6, 0.12, lerp(-20, 42, k), { HU = lerp(-12, 0, ease((t - 0.25) / 0.25)) - 16 * dn, HT = -6 * k, LA = { 62, -8 }, RA = { 62, -8 } }); face(h, t < 0.75 and "Hale_firm" or "Hale_sad"); book(h, -0.1 - 0.3 * dn, 1.9, 40)
  local b = rig("Boy", "BoyRed"); put(b, 30.1, 10.9, 0, 222, { RA = { 172, 2 }, HU = 8 }); face(b, "Boy_worry")
  return lens(cams(24, { 31.0, 13.8, 3.9, 26.8, 9.9, 4.2, 42 }), 0.12, u, T, 0.3)
end)
shot(25, "s25 sat down", function(t, u, d, T)                                      -- WIDE from outside, through the tall window: she hops up onto her half
  late(T); hale(T); for _, d in SET.Windows:GetDescendants() do if d.Name == "pane" then d.CFrame = base(d) + V(0, -900, 0) end end
  local j = rig("Junie"); face(j, "Junie_calm"); local a = ease((t - 0.16) / 0.32)
  hop(j, -2.45, 0.1, -0.8, 0, a, 40, 0, { BF = 6 * math.sin(math.pi * a), RA = { 20 * a, 0 }, LA = { 20 * a, 0 } }); if t > 0.48 then near(T, { RA = { 40, 0 }, LA = { 40, 0 }, HU = 0, BF = 2, HT = 44 * ease((t - 0.46) / 0.2) }) end
  return lens(cams(25, { -9.4, 0.9, 4.3, -0.9, 0.0, 4.0, 46 }), 0.14, u, T, 0.3)
end)
local function panes() for _, d in SET.Windows:GetDescendants() do if d.Name == "pane" then d.CFrame = base(d) end end end
shot(26, "s26 the window", function(t, u, d, T)                                    -- FULL: she looks round at the light; he walks in behind her chair
  panes(); late(T); hale(T); local k = key(t, { 0.05, 1, 0.6, 1, 0.95, 0 }); near(T, { BT = 8 * k, HT = lerp(4, 24, k), HU = lerp(-8, 6, k), BF = 4 }); face(RIG.Junie, "Junie_calm")
  local b = rig("Boy", "BoyRed"); local w = clamp((t + 0.1) / 0.95); local x = lerp(5.0, 2.5, w); put(b, x, -2.5, 0, 292, walk(b, -x, 0.42, 1 - ease((t - 0.75) / 0.15), { HU = -2 })); face(b, "Boy_sadsmile")
  return lens(cams(26, { 5.5, 16.5, 6.2, 0.9, -0.6, 3.1, 66 }), 0.12, u, T, 0.35)
end)
shot(27, "s27 half her chair", function(t, u, d, T)                                -- FULL, low from the aisle: she shuffles over; half the seat is empty, in the sun
  late(T); hale(T); local k = ease((t - 0.35) / 0.4); near(T, { x = lerp(-0.72, -0.98, k), BS = -5 * math.sin(math.pi * k), HU = -8 }); face(RIG.Junie, "Junie_calm")
  return lens(cams(27, { 6.0, -1.4, 2.8, 0.0, 0.15, 1.75, 58 }), 0.12, u, T, 0.35)
end)
local function pair(T, jo, bo) local j = near(T, jo); face(j, "Junie_calm"); noarm(j, "Right Arm"); local b = rig("Boy", "BoyRed"); local p = { RA = { 30, 0 }, HU = -2, BF = 2 }; for c, v in bo or {} do p[c] = v end; put(b, 0.78, 0, SEAT, 0, p, true); noarm(b, "Left Arm"); return j, b end
shot(28, "s28 like always", function(t, u, d, T)                                   -- WAIST: he hops up beside her and they fit
  late(T); hale(T); local a = ease((t + 0.24) / 0.42); local s = key(t, { 0.25, 0, 0.45, 1, 0.8, 0 })
  local j, b = pair(T, { BS = -5 * s, HU = -8 }, { HT = 26 * ease((t - 0.55) / 0.25) }); if a < 1 then hop(b, 2.7, 0, 0.78, 0, a, 330, 0, { RA = { 25 * a, 0 }, HU = -4 }); b.post = nil end; face(b, "Boy_sadsmile")
  return lens(cams(28, { 2.2, 7.8, 3.6, -0.1, 0.2, 2.55, 45 }), 0.12, u, T)
end)
shot(29, "s29 doesn't know", function(t, u, d, T)                                  -- WAIST past his shoulder: she glances straight through him, puzzled, and goes back to her paper
  late(T); hale(T); local k = key(t, { 0, 0.3, 0.22, 1, 0.55, 1, 0.82, 0 }); local j, b = pair(T, { BT = -12 * k, HT = lerp(4, -52, k), HU = lerp(-10, 0, k) }, { HT = 12, HU = -2 }); face(j, "Junie_frown"); face(b, "Boy_sadsmile")
  return lens(cams(29, { 2.0, 5.6, 3.6, -0.12, 0.0, 2.8, 37 }), 0.12, u, T, 0.35)
end)
shot(30, "s30 she does that", function(t, u, d, T)                                 -- INSERT: under the two of them she writes ME AND, and stops
  late(T, true); hale(T); local g = ease((t + 0.1) / 0.95); local bk = ease((t - 1.0) / 0.25); local bd = JD.Drawing; local function at(fx, fy) return (bd.CFrame * CF((0.5 - fx) * bd.Size.X, (0.5 - fy) * bd.Size.Y, -bd.Size.Z / 2 - 0.015)).Position end
  local fx = lerp(0.52, 0.82, g); local w = box("Unwritten", V(1, 0.14, 0.012), C(249, 244, 226)); local x1 = 0.86; w.Size = V(math.max(0.002, (x1 - fx) * bd.Size.X), 0.135 * bd.Size.Y, 0.012); w.Transparency = g > 0.98 and 1 or 0; w.CFrame = bd.CFrame * CF((0.5 - (fx + x1) / 2) * bd.Size.X, -0.43 * bd.Size.Y, -bd.Size.Z / 2 - 0.004)
  local j, b = pair(T, { x = -0.86, BF = 10 - 5 * bk, HU = -3, HT = 4 }, { HT = 28, HU = -8, BF = 6 }); face(j, bk > 0.5 and "Junie_frown" or "Junie_calm"); face(b, "Boy_sadsmile")
  local n = -bd.CFrame.LookVector; local tip = at(fx + 0.02, 0.93 + 0.03 * math.sin(t * 26) * (1 - bk)) + bd.CFrame.LookVector * (0.02 + 0.12 * bk); tip += V(-0.12 * bk, 0, 0); local grip = tip + V(-0.24, 0.04, -0.16); local pen = box("BluePencil", V(0.045, 0.045, 0.42), C(38, 70, 160)); pen.CFrame = CFrame.lookAt((tip + grip) / 2, tip) + V(0, bk > 0.6 and -900 or 0, 0)
  local ax = V(-0.95, -0.3, 0.0).Unit; local arm = j.r["Left Arm"]; arm.CFrame = CFrame.fromMatrix(grip + ax * (arm.Size.Y / 2 - 0.1) + V(0, 0, -0.2), ax:Cross(V(0, 0, 1)).Unit, ax)   -- her sleeve comes in from the window side; its shoulder end is out of the picture
  return lens(cams(30, { -1.35, 6.6, 3.1, -1.35, 2.9, 2.72, 36 }), 0.12, u, T, 0.3)
end)
shot(31, "s31 tomorrow", function(t, u, d, T)                                      -- CLOSE: he turns to her and smiles
  late(T, true); hale(T); local k = ease((t - 0.1) / 0.4); local j, b = pair(T, { x = -0.9, HU = -14, BF = 10 }, { BT = 5 * k, HT = lerp(6, 34, k), HU = lerp(-14, 2, k), BF = lerp(7, 1, k) }); face(b, "Boy_sadsmile")
  return lens(cams(31, { 0.0, 4.9, 3.2, 0.62, 0.1, 2.95, 30 }), 0.12, u, T, 0.3)
end)
shot(32, "s32 she gets", function(t, u, d, T)                                      -- FULL past her shoulder: he slides off the chair and steps back, the open door bright behind him
  late(T, true); hale(T); near(T, { HU = -12 }); face(RIG.Junie, "Junie_calm"); local b = rig("Boy", "BoyRed"); face(b, "Boy_sadsmile"); local a = 1 - ease((t + 0.12) / 0.34)
  if a > 0 then hop(b, 2.7, 0, 0.78, 0, a, 300, 360, { HT = 20 }) else local w = clamp((t - 0.22) / 0.44); local x = 2.7 + 0.9 * w; put(b, x, 0, 0, 290, walk(b, -x, 0.35, 1, { HT = 14, HU = 10 })) end
  return lens(cams(32, { -1.9, -6.5, 4.6, 1.6, 0.2, 2.6, 60 }), 0.10, u, T, 0.35)
end)
shot(33, "s33 whole chair", function(t, u, d, T)                                   -- WIDE, the last shot: alone, she turns to the empty half, and stays on her own
  late(T, true); hale(T); local k = key(t, { 0.45, 0, 0.85, 1, 1.3, 1, 1.6, 0 }); near(T, { BT = -14 * k, HT = lerp(4, -46, k), HU = lerp(-4, 2, k), BF = 3, BS = 5 * k }); face(RIG.Junie, "Junie_calm")
  return lens(cams(33, { 14.2, -6.2, 5.2, -0.4, 0.2, 2.9, 66 }), 0.25, u, T, 0.3)
end)

---------------------------------------------------------------- driver (recorder: count / frame / tile / finish; overlap_check: ACTORS / PROPS)
local M = {}
function M.count() return math.floor(CUTS[#S + 1] * FPS + 0.5) end
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4) + 0) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS = M.count(), A, P
local loaded, hold, mooded = false, nil, nil
local function preload()
  local list = {}; local q = Instance.new("Part"); q.Name = "FacePre"; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.Size = Vector3.one; q.Transparency = 1; q.CFrame = CF(0, -950, 0); q.Parent = P
  for _, id in PAGE do FACES[id] = id end; for _, id in FACES do local d = Instance.new("Decal"); d.Texture = id; d.Parent = q; list[#list + 1] = d end
  local bad = 0; game:GetService("ContentProvider"):PreloadAsync(list, function(_, st) if st ~= Enum.AssetFetchStatus.Success then bad += 1 end end)
  if bad > 0 then warn("Class Photo: " .. bad .. " faces not loaded") end; task.wait(0.5)
end
-- Studio stands the camera upright again when a call ends: the sideways view is held on every rendered frame until finish()
local function look(cf, fov) M.held = { cf, fov }; cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov
  if not hold then if _G.CPHold then _G.CPHold:Disconnect() end; hold = game:GetService("RunService").RenderStepped:Connect(function() cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = M.held[1]; cam.FieldOfView = M.held[2] end); _G.CPHold = hold end end
function M.frame(i)
  if not loaded then for _, g in SET:GetDescendants() do if g.Name == "Glare" and g:IsA("SurfaceGui") then g.Enabled = true end end; preload(); loaded = true end
  local T = i / FPS; local s = S[1]; for _, q in S do if math.ceil(q.t0 * FPS - 1e-4) <= i then s = q end end
  local t = math.max(0, T - s.t0); table.clear(used); local no = tonumber(s.name:match("%d+")); local mood = (no < 9 or no > 20) and "class" or no < 15 and "hall" or "halldim"
  if mood ~= mooded then Moods.apply(mood); mooded = mood end
  local pc = SET.Desks.r3c3.Pencil; pc.CFrame = base(pc)
  for _, d in SET.Desks.r1c1.Bag:GetDescendants() do if d:IsA("BasePart") then d.CFrame = base(d) + V(0, (no == 6 or no > 24) and -900 or 0, 0) end end   -- her bag stands where he does in s6: gone for that shot
  for _, n in { "HeldBoard", "HeldSheet", "HeldCrayon", "RedCrayon", "RollCrayon", "Sheet", "YellowCrayon", "Uncoloured", "CrayonWrap", "CrayonTip1", "CrayonTip2", "CrayonTip3", "Un1", "Un2", "Un3", "Un4", "Un5", "Un6", "Un7", "TickPatch", "Pen", "Unwritten", "BluePencil" } do local q = P:FindFirstChild(n); if q then q.Position = V(0, -900, 0) end end
  if SHOT ~= s or M.last ~= i - 1 then SHOT = s; table.clear(SEEN) end; M.last = i; NEWFACE = false; if mood == "class" then room(T) end; REG:PivotTo(CF(0, -900, 0)); for _, c in PEG:GetChildren() do c.CFrame = c:GetAttribute("Home") + V(0, no > 20 and 0 or -900, 0) end; local cf, vf = s.fn(t, t / s.d, s.d, T)
  for n, q in RIG do if used[n] then settle(q); if q.post then q.post(q); q.post = nil end; if q.away then q.away = nil; q.r.Parent = A end elseif not q.away then q.away = true; q.r.Parent = nil end end
  local who = no > 20 and RIG.BoyRed or RIG.Boy; if s.name:find("^s4") then who = RIG.Hale elseif no == 8 or no == 25 or no == 26 or no == 27 or no == 29 or no == 30 or no == 33 then who = RIG.Junie elseif no == 22 or no == 24 then who = RIG.Hale end   -- the strong fill on the character (stage 3), as in the approved stills
  local f = box("Fill", Vector3.one * 0.2, C(255, 255, 255)); f.Transparency = 1; local l = f:FindFirstChildOfClass("PointLight"); if not l or l.Brightness ~= 0.75 then if l then l:Destroy() end; l = Instance.new("PointLight"); l.Color = C(255, 246, 236); l.Range = 13; l.Brightness = 0.75; l.Shadows = false; l.Parent = f end
  local h = who and who.r.Head.Position or cf.Position; if s.name:find("^s5") then h = W(30, 16.2, 4.2) end; f.Position = h + (cf.Position - h).Unit * math.min(4, (cf.Position - h).Magnitude * 0.7) + V(0, 1.2, 0)
  look(cf * CFrame.Angles(0, 0, rad(90)), math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))); M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), mood) .. (NEWFACE and " newface" or "")
end
function M.tile(p, fov) look(M.view.cf * CFrame.Angles(rad(p), 0, 0), fov); return string.format("%.4f", M.view.vfov) end
function M.finish()
  if hold then hold:Disconnect(); hold = nil end; cam.CameraType = Enum.CameraType.Fixed
  for d, h in home do d.CFrame = h end; JD.Drawing:FindFirstChildOfClass("Decal").Texture = PAGE[1]; P:ClearAllChildren(); for _, q in RIG do q.r:Destroy() end; table.clear(RIG); LEAF = {}; for _, g in HG do g[1].Position = UDim2.new(g[2], 0, g[1].Position.Y.Scale, 0) end
end
return M
