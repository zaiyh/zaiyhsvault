-- Class Photo V1: shots s1-s8 (shots.md), 30 fps, all in the classroom. Layout axes: x east, y north, z up (world = x, z, -y).
-- Every pose is a pure function of time, so any frame renders alone. Same pose channels as poser.luau; the set's moving pieces go back home in finish().
assert(workspace:GetAttribute("ClassPhoto"), "not Class Photo's own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CP_Cast; local Moods = require(SS.CPMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local SET = workspace.SET_CLASSROOM
local FACES = { Boy_puzzled = "rbxassetid://120585793843255", Boy_count_a = "rbxassetid://136941298629372", Boy_count_b = "rbxassetid://73558049899273", Boy_worry = "rbxassetid://110588030755917", Boy_afraid = "rbxassetid://138392557986877", Boy_shock = "rbxassetid://136320526087136", Boy_urgent_a = "rbxassetid://128238143409940", Boy_urgent_b = "rbxassetid://94252260432572", Boy_sadsmile = "rbxassetid://112967450767896", Junie_calm = "rbxassetid://87657553279514", Junie_frown = "rbxassetid://128743000942733", Hale_firm = "rbxassetid://111222665478193", Hale_firm_a = "rbxassetid://117345559975751", Hale_firm_b = "rbxassetid://119462886757597", Hale_sad = "rbxassetid://140496068684902" }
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
    if T >= CUTS[3] and T < CUTS[4] and (n == 18 or n == 13 or n == 7) then       -- s3: three of them stretch, one after the other
      local b = key(T - CUTS[3], { 0.05 + (18 - n) * 0.05, 0, 0.45 + (18 - n) * 0.05, 1, 0.85 + (18 - n) * 0.05, 1, 1.3 + (18 - n) * 0.05, 0 }); p.RA = { lerp(p.RA[1], 172, b), lerp(p.RA[2], 14, b) }; p.LA = { lerp(p.LA[1], 168, b), lerp(p.LA[2], 16, b) }; p.HU = lerp(p.HU, 14, b); p.BF = lerp(p.BF, -6, b); p.BS = 8 * b * math.sin(T * 5)
    end
    if T >= CUTS[6] and T < CUTS[7] and n == 6 then p.HT, p.HU, p.BT = key(T - CUTS[6], { 0.1, 0, 0.4, -46, 0.95, -46, 1.25, 0 }), key(T - CUTS[6], { 0.1, a.HU, 0.4, 6, 0.95, 6, 1.25, a.HU }), key(T - CUTS[6], { 0.1, 0, 0.4, -16, 0.95, -16, 1.25, 0 }) end   -- s6: the nearest one looks up as he passes
    put(q, x + (n == 3 and T < CUTS[2] and 0.95 or 0), y, SEAT, 0, p, true)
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
  { "floor", 17, -16, 10 }, { "floor", 24, -9, 9 }, { "floor", 10, -2.4, 9 }, { "floor", 4.6, 7.6, 9 }, { "floor", 17, 5, 10 }, { "floor", 28.6, 9, 9 }, { "floor", 29, 0, 9 }, { "floor", -.4, 10.6, 9 } } do
  local p = Instance.new("Part"); p.Name = "LeafShade"; p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.CanTouch = false; p.CastShadow = false; p.Transparency = 1; p.Size = V(q[4], q[4], 0.01)
  local d = Instance.new("Decal"); d.Texture = LEAFSHADE[i % 3 + 1]; d.Face = Enum.NormalId.Front; d.ZIndex = 2; d.Parent = p; p.Parent = P; SHADE[i] = { p, q[1], q[2], q[3], q[4], i * 1.9 }
end
local function shade(T)
  local gust = 0.7 + 0.3 * math.sin(T * 1.1)
  for _, q in SHADE do
    local a = 0.17 * gust * math.sin(T * 3.3 + q[6]) + 0.05 * math.sin(T * 7.1 + q[6] * 2); local hang = CFrame.Angles(0, 0, a) * CF(0.12 * math.sin(T * 2.2 + q[6]), -q[5] / 2, 0)
    if q[2] == "wall" then q[1].CFrame = CF(W(31.955, q[3], q[4])) * CFrame.Angles(0, rad(90), 0) * hang else q[1].CFrame = CF(W(q[3], q[4], 0.035)) * CFrame.Angles(rad(90), 0, 0) * CFrame.Angles(0, 0, q[6]) * hang end
  end
end
local function parts(m) local o = {}; for _, d in m:GetDescendants() do if d:IsA("BasePart") then o[#o + 1] = d end end; return o end
local COATS, CURT = {}, {}
for i = 1, 20 do COATS[i] = { parts(SET.DoorWall["Coat " .. i]), CF(W(31.7, 7.2 - 1.6 * (i - 1), 4.3)) } end
local DOOR = parts(SET.DoorWall.Door)
for _, m in SET.Windows:GetChildren() do if m.Name:find("Curtain[NS]?$") then for _, d in m:GetDescendants() do if d:IsA("BasePart") then CURT[#CURT + 1] = { d, m.Name:find("Junie") and 1 or 0.45 } end end end end
local JD, DROP = SET.JunieDesk, V(0, 0, 0.62)                                      -- the drawing board stands within her arm's reach
local function room(T)
  local gust = 0.6 + 0.4 * math.sin(T * 0.9); shade(T)
  for _, q in LEAF do local low = clamp((12.8 - q[2].Y) / 4.8); q[1].CFrame = CF(q[2] + V(0.2 * low * math.sin(T * 3.1 + q[4]), 0.1 * low * math.sin(T * 2.3 + q[4]), 0.95 * low * gust * math.sin(T * 1.9 + q[4] * 1.3))) * (q[5] or CFrame.Angles(0.5 + q[3] + 0.35 * math.sin(T * 4 + q[3] * 9), q[3], 0.9 + 0.3 * math.sin(T * 3.4 + q[3] * 9))) end
  for _, q in CURT do local b = base(q[1]); local hinge = V(b.Position.X, 11.5, b.Position.Z); local a = q[2] * (0.055 + 0.06 * math.sin(T * 2.6 + b.Position.Z * 0.8)); q[1].CFrame = CF(hinge) * CFrame.Angles(0, 0, a) * CF(-hinge) * b end
  for i, q in COATS do local s = CFrame.Angles(rad(6 * gust * math.sin(T * 4.2 - i * 0.7)), 0, -rad(2.2 + 2.2 * math.sin(T * 3.4 - i * 0.6))); for _, d in q[1] do d.CFrame = q[2] * s * q[2]:Inverse() * base(d) end end
  local h = CF(W(32, 18.75, 0)); local a = rad(5.5 + 5.5 * math.sin(T * 2.6 + 0.6)); for _, d in DOOR do d.CFrame = h * CFrame.Angles(0, a, 0) * h:Inverse() * base(d) end
  for _, d in JD:GetChildren() do if d:IsA("BasePart") and not d.Name:find("^Name card") then d.CFrame = base(d) + DROP end end
  local pl, pr = box("PlaneL", V(0.34, 0.03, 1), C(250, 246, 232)), box("PlaneR", V(0.34, 0.03, 1), C(236, 232, 220))   -- s1: a paper plane crosses the room
  if T < CUTS[2] then local u = clamp((T - 0.1) / 1.45); local c = CFrame.lookAt(W(18.6 + 11.5 * u, -0.6 + 5.4 * u, 4.3 + 1.0 * math.sin(u * 2.6)), W(18.6 + 11.5 * u + 2, -0.6 + 5.4 * u + 0.94, 4.3 + 1.1 * math.sin(u * 2.6) + 0.35 * math.cos(u * 2.6))) * CFrame.Angles(0, 0, 0.35 * math.sin(T * 5)); pl.CFrame = c * CFrame.Angles(0, 0.13, 0.3) * CF(-0.17, 0, 0); pr.CFrame = c * CFrame.Angles(0, -0.13, -0.3) * CF(0.17, 0, 0)
  else pl.Position = V(0, -900, 0); pr.Position = V(0, -900, 0) end
end
-- a grown-up's straight legs do not fit between her chair and her desk top: behind the solid front her legs go down and the chair stands a stud back
local HCH = {}; for _, d in SET:GetDescendants() do if d:IsA("BasePart") and d.Name:find("^Chair") and (d.Position - V(23, 2, -16)).Magnitude < 3 then HCH[#HCH + 1] = d end end
local function hale(T)                                                             -- marking at her desk
  for _, d in HCH do d.CFrame = base(d) - V(0, 0, 1.15) end
  local h = rig("Hale"); face(h, "Hale_firm"); local w = math.sin(T * 8)
  return put(h, 23, 15.7, 0.12, 180, { RA = { 62 + 3 * w, -10 + 5 * w }, LA = { 56, -6 }, HU = -14 + 6 * math.sin(T * 1.4), HT = 8 * math.sin(T * 1.1 + 1), BF = 6 + 3 * math.sin(T * 1.4), BT = 3 * math.sin(T * 1.9) })
end
local function junie(T, p, x, y, f, z, stand) local j = rig("Junie"); face(j, "Junie_calm"); return put(j, x or -0.8, y or 0, z or SEAT, f or 0, p or { RA = { 70, 0 }, LA = { 84 + 4 * math.sin(T * 10), -8 + 7 * math.sin(T * 10) }, HU = -20 + 3 * math.sin(T * 3), HT = 10, BF = 12 + 3 * math.sin(T * 2.2), BT = 5 * math.sin(T * 1.7), RL = 15 + 12 * math.sin(T * 7), LL = 15 - 12 * math.sin(T * 7) }, not stand) end
local GX = 31.72                                                                   -- the glass of the class photo (x), its centre at y 11, z 3.15

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function move(p0, l0, zoom, u, T, amp, l1, roll)                             -- a push (zoom > 0) or a pull (zoom < 0) along the lens line, plus his small handheld drift
  local k = 0.6 * (1 - (1 - u) ^ 2) + 0.4 * u; local a, b = zoom > 0 and 0 or -zoom, zoom > 0 and zoom or 0
  local l = l1 and l0:Lerp(l1, k) or l0; local p = p0 + (l0 - p0) * lerp(a, b, k); amp = amp or 0.4
  return CFrame.lookAt(p, l) * CFrame.Angles(rad(math.noise(T * 0.9, 11) * amp), rad(math.noise(T * 0.9, 23) * amp), rad(math.noise(T * 0.6, 37) * amp * 0.6 + (roll or 0)))
end
-- the counting hand: taps from child to child along the glass
local function tap(T, t0, t1, n, y0, y1, z0) local u = clamp((T - t0) / (t1 - t0)) * n; local i = math.floor(u); local f = u - i; local y = lerp(y0, y1, math.min(n, i + ease(f * 1.6)) / n); return W(GX - 0.34 * math.sin(math.pi * clamp(f * 1.6)), y, z0 + 0.12 * math.sin(math.pi * clamp(f * 1.6))) end
local function counting(T) return ({ "Boy_count_a", "Boy_count_b", "Boy_puzzled" })[math.floor(T * 7.5) % 3 + 1] end

shot(1, "s1 counted", function(t, u, d, T)                                         -- WIDE, PULL: the only one on his feet
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  local g = clamp(t / 1.0); local st = math.sin(g * math.pi * 3) * (1 - ease((t - 0.9) / 0.15)); local rock = key(t, { 1.05, 0, 1.4, 1 })
  local y = lerp(11.1, 9.75, g)
  put(b, 29.95 - 0.12 * rock, y, 0, 104, { RO = 16 * math.abs(st) , LO = 16 * math.abs(math.cos(g * math.pi * 3)) * (1 - ease((t - 0.9) / 0.15)), BF = 13 - 17 * rock, BS = 5 * st, HU = 4 - 6 * rock, HT = 12 - 20 * rock, RA = { 10 + 14 * rock, 9 }, LA = { 8, 9 }, RL = 6, LL = -4 })
  reach(b, "R", tap(t, -0.1, 0.98, 5, 12.0, 10.6, 3.3), 1 - 0.85 * rock); face(b, t < 1.05 and counting(T) or "Boy_puzzled")
  return move(W(21.1, -4.4, 2.6), W(27.0, 11, 2.9), -0.12, u, T, 0.45, nil, -1.4 * (1 - out(t / 0.8))), 62
end)
shot(2, "s2 class photo", function(t, u, d, T)                                     -- WAIST: him in profile right, the photo left
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  local s = ease(t / 0.35); local lean = key(t, { 0, 0.5, 0.4, 1, 0.75, 1, 1.05, -0.1 })
  put(b, 29.95, lerp(9.9, 9.5, s), 0, 6, { RO = 14 * (1 - s), LO = 4 + 10 * math.sin(s * math.pi), BF = 8 * lean, BS = -3 * (1 - s), HT = -10 - 4 * lean, HU = 11 - 3 * lean, LA = { 6, 6 }, RA = { 90, 0 } })
  reach(b, "R", tap(t, -0.25, 0.5, 3, 11.0, 10.2, 2.72)); face(b, t < 0.72 and counting(T) or "Boy_puzzled")
  return move(W(26.4, 13.7, 3.85), W(30.85, 10.2, 3.2), 0.12, u, T, 0.4), 50
end)
shot(3, "s3 twenty desks", function(t, u, d, T)                                    -- WIDE, PUSH: he turns, and the room is all there
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  local turn = ease((t - 0.55) / 0.4); local dist = 3.3 * clamp((t + 0.1) / 1.05); local mv = 1 - ease((t - 0.82) / 0.15); local fc = lerp(268, 182, turn)
  local sweep = key(t, { 0.3, 40, 0.65, 10, 0.95, 10, 1.2, -26 }); local up = ease((t - 0.12) / 0.25) * (1 - ease((t - 1.32) / 0.25))
  put(b, 20.5 - dist, 7.6 - dist * 0.1, 0, fc, gait(b, "walk", dist, mv, { BT = sweep * 0.45, HT = sweep * 0.3, RA = { 84 * up, 4 - sweep * 0.3 * up } })); face(b, "Boy_puzzled")
  local pc = SET.Desks.r3c3.Pencil; local h = base(pc); local ru = clamp((t - 0.05) / 0.75); local f = math.max(0, t - 0.8)       -- the pencil on the nearest desk rolls off into the aisle
  pc.CFrame = CF(h.Position + V(0.85 * ru * ru + 0.9 * math.min(f, 0.4), -math.min(1.88, 14 * f * f), 0)) * CFrame.Angles(0, rad(86), 0) * CFrame.Angles(-ru * ru * 18 - f * 6, 0, 0)
  return move(W(17, -26.6, 4.7), W(18.1, -7.6, 3.95), 0.14, u, T, 0.4), 82
end)
shot(4, "s4 never count", function(t, u, d, T)                                     -- WAIST: Miss Hale and her card
  class(T); junie(T); local h = rig("Hale")
  local w = clamp(t / 0.66); local dist = 2.7 * w; local mv = 1 - ease((t - 0.52) / 0.16); local turn = ease((t - 0.45) / 0.35)
  local arm = ease((t - 0.72) / 0.28); local kn = 0; for _, q in { 1.1, 1.38 } do kn = math.max(kn, math.sin(math.pi * clamp((t - q + 0.12) / 0.24))) end
  local lift = 1 - ease((t - 0.6) / 0.3); local look = key(t, { 1.5, 0, 1.95, 1 })
  put(h, lerp(27.7, 30.5, out(w)), lerp(5.0, 6.35, out(w)), 0, lerp(64, 318, turn) - (turn < 1 and 0 or 0), gait(h, "walk", dist, mv, { LA = { 34 + 58 * lift + 16 * math.sin(T * 6) * (1 - lift), 12 + 8 * math.sin(T * 6 + 1) * (1 - lift) }, BF = 3 * arm, BT = -6 * arm + 5 * look, HT = -6 * turn + 15 * look, HU = 2 })); 
  reach(h, "R", W(31.8 - 0.35 * kn, 8.3, 3.75), arm); face(h, ({ "Hale_firm_a", "Hale_firm_b", "Hale_firm" })[t < 1.75 and math.floor(T * 7) % 3 + 1 or 3])
  local b = rig("BoyCoat", "Boy"); local s = clamp((t + 0.1) / 0.8); put(b, 29.95 - 0.2 * ease(s), 12.7 + 0.6 * ease(s), 0, 165, gait(b, "walk", -1.3 * s, 1 - ease((t - 0.55) / 0.2), { HT = 0, HU = 10, BF = -3 })); face(b, "Boy_worry")
  return move(W(27.2, 14.6, 3.8), W(31.05, 7.55, 4.2), 0.18, u, T, 0.4), 49
end)
shot(5, "s5 has to go", function(t, u, d, T)                                       -- FULL: his hand, then the open door
  class(T); junie(T); local b = rig("BoyCoat", "Boy")
  local dn = key(t, { 0.3, 0, 0.8, 1 }); local turn = key(t, { 0.55, 0, 1.05, 1 }); local door = key(t, { 0.95, 0, 1.25, 1 }); local sd = ease((t - 1.45) / 0.4)
  local step = math.sin(sd * math.pi)
  put(b, 30.05 - 0.5 * turn, 10.6 - 0.95 * sd, 0, lerp(142, 208, turn), { HT = lerp(lerp(34, 20, ease(t / 0.35)), -58, door) , HU = lerp(4, 0, turn), BF = lerp(5, -4, turn) - 5 * sd, BT = -10 * door, BS = -4 * step, LA = { 88 * (1 - dn) + 8, 8 }, RA = { 10 + 26 * door, 10 + 6 * door }, RO = 4 + 10 * step, LO = 5 + 14 * step, RL = 5 * turn, LL = -5 * turn })
  reach(b, "L", W(GX, 10.9 - 0.2 * dn, 3.25 - 0.9 * dn), 1 - ease(dn * 1.3)); face(b, t < 1.0 and "Boy_worry" or "Boy_afraid")
  local h = rig("Hale"); face(h, "Hale_firm"); local dist = 3.4 * t; put(h, 27.5 - 0.5 * dist, 6.2 + dist * 0.8, 0, 328, gait(h, "walk", dist, 1))
  return move(W(28.3, 2.9, 3.0), W(30.3, 11.6, 2.9), 0.12, u, T, 0.4), 52
end)
shot(6, "s6 told Junie", function(t, u, d, T)                                      -- WIDE: he goes straight to her
  class(T); hale(T); junie(T); local b = rig("BoyCoat", "Boy")
  local w = clamp((t + 0.12) / 0.68); local k = 0.85 * w + 0.15 * out(w); local mv = 1 - ease((t - 0.42) / 0.16); local pt = ease((t - 0.72) / 0.2); local lean = ease((t - 0.5) / 0.25)
  local x, y = lerp(4.5, 3.0, k), lerp(4.0, 0.5, k); local dist = 3.8 * k
  put(b, x, y, 0, lerp(204, 240, ease((t - 0.3) / 0.25)), gait(b, "jog", dist, mv, { BF = 9 * lean, HU = 4, HT = -6 * pt, LA = pt > 0 and { lerp(20, 96, pt), 46 * pt } or nil, BT = 10 * pt })); face(b, "Boy_" .. (t < 0.5 and "worry" or math.floor(T * 7) % 2 == 0 and "urgent_a" or "urgent_b"))
  if pt > 0 then reach(b, "L", W(14, 6.5, 3.4), pt) end
  return move(W(15.4, -3.9, 2.7), W(1.6, -2.3, 3.2), 0.12, u, T, 0.45), 77
end)
shot(7, "s7 my class", function(t, u, d, T)                                        -- FULL: the same height now
  class(T); hale(T)
  local dn, up = ease((t + 0.12) / 0.34), ease((t - 1.02) / 0.26); local k = dn * (1 - up); local gr = key(t, { 0.4, 0, 0.7, 1, 1.3, 1 })
  local hop = math.sin(math.pi * dn) * 0.35 + math.sin(math.pi * up) * 0.35
  local j = rig("Junie"); face(j, "Junie_calm")                                    -- her seat pose and her standing pose are the same body: hips 90 to 0
  local sitz = SEAT + 1.42 * j.k; local stz = 3.02 * j.k
  pose(j, CF(W(lerp(-0.8, -2.42, k), lerp(0, 0.35, k), lerp(sitz, stz, k) + hop)) * CFrame.Angles(0, -rad(lerp(0, 16, k)), 0), { RL = 90 * (1 - k), LL = 90 * (1 - k), BF = 6 + 5 * k * gr, HU = -5 - 4 * gr, HT = -8 * k, RA = { 60 + 20 * gr, -6 }, LA = { 30 + 40 * (1 - k), 2 }, BT = 4 })
  local cr = box("RedCrayon", V(0.36, 0.07, 0.07), C(206, 34, 30)); local tin = W(-1.45, 2.2, 2.62)
  if gr > 0.05 and t < 1.35 then reach(j, "R", tin + V(0, 0.55 * ease((t - 0.72) / 0.25), 0.3 * ease((t - 0.72) / 0.25)), gr * (1 - 0.5 * up)) end
  cr.CFrame = t < 0.72 and CF(tin) * CFrame.Angles(0, 0, rad(80)) or CF(hand(j, "R") + V(0, 0.06, 0)) * CFrame.Angles(0.4, 0.6, rad(70))
  local b = rig("BoyCoat", "Boy"); local l = key(t, { 0, 1, 0.4, 0, 0.95, 0, 1.25, 0.5 }); local bob = math.sin(T * 8)
  put(b, 2.4, 0.35, 0, lerp(338, 350, 1 - l), { BF = 24 * l + 3, BS = -10 * l, HU = 6 * l, HT = 16 + 8 * l, LA = { 50 * l + 10 + 6 * bob * (1 - l), -6 }, RA = { 20 + 46 * (1 - l) + 14 * bob * (1 - l), 10 + 14 * bob * (1 - l) }, RL = -4, LL = 6 * l }); face(b, "Boy_" .. (t < 0.95 and (math.floor(T * 7) % 2 == 0 and "urgent_a" or "urgent_b") or "worry"))
  local ro = box("RollCrayon", V(0.46, 0.1, 0.1), C(60, 130, 200)); ro.CFrame = CF(W(0.2 + 1.3 * out(t / 1.1), 2.95, 1.96)) * CFrame.Angles(0, 1.45, 0) * CFrame.Angles(out(t / 1.1) * 20, 0, 0)
  return move(W(1.75, 11.2, 4.0), W(0.2, 0.6, 2.95), 0.12, u, T, 0.4), 58
end)
shot(8, "s8 kept drawing", function(t, u, d, T)                                    -- INSERT: what she draws
  class(T); hale(T)
  local st = math.sin(t * 17); local press = ease((t - 0.8) / 0.2); local bd = JD.Drawing
  if press > 0 then local h = CF(W(-1.35, 2.6, 1.9)); local a = CFrame.Angles(rad(1.6) * press * math.sin(t * 30), 0, rad(1.2) * press * math.sin(t * 24)); for _, n in { "Drawing", "Drawing board" } do local q = JD[n]; q.CFrame = h * a * h:Inverse() * q.CFrame end end
  local fill = clamp(t / 0.85); local w = box("Uncoloured", V(0.17, 1, 0.012), C(249, 244, 226)); local hgt = 0.215 * (1 - fill)   -- the jumper still white, filled from the top down
  w.Size = V(0.2, math.max(hgt, 0.002), 0.012); w.Transparency = fill >= 1 and 1 or 0; w.CFrame = bd.CFrame * CF(0, 0, 0)
  local jx = (0.5 - 0.36) * bd.Size.X; local top, bot = (0.5 - 0.44) * bd.Size.Y, (0.5 - 0.665) * bd.Size.Y; local edge = lerp(top, bot, fill)
  w.Size = V(0.2, math.max(edge - bot, 0.002), 0.012); w.CFrame = bd.CFrame * CF(jx, (edge + bot) / 2, -bd.Size.Z / 2 - 0.004)
  local tip = (bd.CFrame * CF(jx + 0.075 * st, edge, -bd.Size.Z / 2 - 0.05)).Position
  local j = rig("Junie"); face(j, "Junie_calm"); put(j, -1.0, 1.8, SEAT + 1.1, 352, { BF = 18 + 3 * press + 1.5 * st, BT = 3 * st, HU = -4, HT = 6 + 3 * st, RA = { 70, 0 }, LA = { 60, 0 }, RL = -172, LL = -172 }, true)
  local cr = box("RedCrayon", V(0.36, 0.07, 0.07), C(206, 34, 30)); reach(j, "R", tip + V(0.42, 0.12, -0.1)); local grip = hand(j, "R"); cr.Size = V(0.62, 0.075, 0.075); cr.CFrame = CFrame.lookAt(tip:Lerp(grip, 0.31 / math.max(0.31, (grip - tip).Magnitude)), grip) * CFrame.Angles(0, rad(90), 0)
  local b = rig("BoyCoat", "Boy"); local f = math.sin(t * 5.5); put(b, 0.75 + 0.12 * f, 0.5, 0, 338, { BF = 20 + 5 * ease(t / 0.6), BS = -4 * f, HT = 14, HU = -4, RA = { 12, 8 }, LA = { 30, -8 }, RL = 5 * f, LL = -5 * f }); face(b, "Boy_worry")
  return move(W(-1.75, 6.4, 2.95), W(-1.15, 2.4, 2.9), 0.12, u, T, 0.35), 45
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
  for _, n in { "RedCrayon", "RollCrayon", "Uncoloured" } do local q = P:FindFirstChild(n); if q then q.Position = V(0, -900, 0) end end
  if SHOT ~= s or M.last ~= i - 1 then SHOT = s; table.clear(SEEN) end; M.last = i; NEWFACE = false; room(T); local cf, vf = s.fn(t, t / s.d, s.d, T)
  for n, q in RIG do if used[n] then settle(q); if q.away then q.away = nil; q.r.Parent = A end elseif not q.away then q.away = true; q.r.Parent = nil end end
  local who = RIG.Boy; if s.name:find("^s4") then who = RIG.Hale elseif s.name:find("^s8") then who = RIG.Junie end   -- the strong fill on the character (stage 3), as in the approved stills
  local f = box("Fill", Vector3.one * 0.2, C(255, 255, 255)); f.Transparency = 1; local l = f:FindFirstChildOfClass("PointLight"); if not l then l = Instance.new("PointLight"); l.Color = C(255, 232, 206); l.Range = 9; l.Brightness = 0.6; l.Shadows = false; l.Parent = f end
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
