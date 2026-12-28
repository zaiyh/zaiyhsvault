-- Candles shots s1-s36 (shots.md), 30 fps. Built by studio/mkshots.py from shots_body.lua: change that, never this file.
-- Layout axes: x east, y north, z up; OX = the set's own origin (dining 100, street 300).
assert(workspace:GetAttribute("Candles"), "not Candles' own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CA_Cast; local PROPS = SS.CA_Props; local Moods = require(SS.CAMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local DIN, STR, KIT = workspace.SET_DINING, workspace.SET_STREET, workspace.SET_KITCHEN; local OX = 100
local FACES = { Baby_laugh = "rbxassetid://100261473313065", Baby_new = "rbxassetid://129440684682180", Baker_no = "rbxassetid://91583851370932", Baker_sing = "rbxassetid://89145431634789", Boy_afraid = "rbxassetid://138392557986877", Boy_blow = "rbxassetid://100317236451132", Boy_count_a = "rbxassetid://93512627642172", Boy_count_b = "rbxassetid://117500928542416", Boy_grin = "rbxassetid://107284848761649", Boy_lost = "rbxassetid://78823478071433", Boy_puffed = "rbxassetid://125080138457955", Boy_puzzled = "rbxassetid://133142064926653", Boy_sadsmile = "rbxassetid://112967450767896", Boy_shock = "rbxassetid://128130880398597", Boy_sneak = "rbxassetid://111910228198374", Boy_still = "rbxassetid://104934707536667", Boy_try = "rbxassetid://77184722054427", Boy_unsure = "rbxassetid://85542519072887", Boy_urgent_a = "rbxassetid://128238143409940", Boy_urgent_b = "rbxassetid://94252260432572", Boy_worry = "rbxassetid://108832584531990", F1_down = "rbxassetid://97135570888895", F1_pity = "rbxassetid://103199512978475", F2_down = "rbxassetid://134469563881828", F2_pity = "rbxassetid://73457015870162", F3_down = "rbxassetid://119808248498772", F3_pity = "rbxassetid://113097034130175", Husband_glad = "rbxassetid://124618671554233", Husband_lost = "rbxassetid://76633741856431", Husband_sad = "rbxassetid://84592565137344", Husband_sing = "rbxassetid://104592203330924", Icing_smear = "rbxassetid://113716138414958", Kemp = "rbxassetid://122047294361928", Kemp_happy = "rbxassetid://127137981711916", Kemp_happy_talk_0 = "rbxassetid://98047324560016", Kemp_happy_talk_1 = "rbxassetid://129006786953125", Kemp_happy_talk_2 = "rbxassetid://86422805262668", Kemp_sad = "rbxassetid://95238409607753", Kemp_shocked = "rbxassetid://96664699368239", Kemp_sing = "rbxassetid://101447653260454", Kemp_talk_0 = "rbxassetid://74284883193285", Kemp_talk_1 = "rbxassetid://136446080069277", Kemp_talk_2 = "rbxassetid://81844068443338", Kit_grin = "rbxassetid://76946805720591", Kit_puzzled = "rbxassetid://94982843303335", Kit_shock = "rbxassetid://102831438934746", Kit_sing = "rbxassetid://90931893417758", Kit_unsure = "rbxassetid://82113861826916", Kit_worry = "rbxassetid://112935372844482", Mom_happy = "rbxassetid://103974410213703", Mom_happy_talk_0 = "rbxassetid://136200362181398", Mom_happy_talk_1 = "rbxassetid://89161255831067", Mom_happy_talk_2 = "rbxassetid://112645232475075", Mom_low = "rbxassetid://128772992278826", Mom_low_talk = "rbxassetid://73814149834696", Mom_sad2 = "rbxassetid://129885206147137", Mom_sad_talk_0 = "rbxassetid://95441128968694", Mom_sad_talk_1 = "rbxassetid://118283524022852", Mom_sad_talk_2 = "rbxassetid://130182990852092", Mom_soft = "rbxassetid://128333129791977", Mom_uneasy = "rbxassetid://109270288625642", Mom_weep = "rbxassetid://125056189652261", Mom_weep_shut = "rbxassetid://127079856649344", Mom_weep_shut_talk_0 = "rbxassetid://115132215923105", Mom_weep_talk_0 = "rbxassetid://107613085623915", Mom_weep_talk_1 = "rbxassetid://85197388075783", Mom_wish = "rbxassetid://84601025297682", Mom_worried2 = "rbxassetid://105935489225914", Old_laugh = "rbxassetid://116352036206382", Pal_grin = "rbxassetid://94307263745304", Pal_puzzled = "rbxassetid://112418131830581", Pal_shock = "rbxassetid://83491934896949", Pal_sing = "rbxassetid://135298337216489", Pal_unsure = "rbxassetid://88221689864382", Pal_worry = "rbxassetid://78156158844384", QMan_calm = "rbxassetid://77841009223840", QOldMan_calm = "rbxassetid://100204002534459" }
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function out(x) x = clamp(x); return 1 - (1 - x) ^ 3 end                    -- fast start, soft stop
local function lerp(a, b, k) return a + (b - a) * k end
local function W(x, y, z) return V(OX + x, z, -y) end
local function key(t, k)                                                          -- { t, v, t, v, ... } eased between the keys
  if t <= k[1] then return k[2] end
  for i = 3, #k, 2 do if t <= k[i] then return lerp(k[i - 1], k[i + 1], ease((t - k[i - 2]) / (k[i] - k[i - 2]))) end end
  return k[#k]
end

local A = workspace:FindFirstChild("Actors"); if A then A:Destroy() end
A = Instance.new("Model"); A.Name = "Actors"; A.Parent = workspace
local P = workspace:FindFirstChild("ShotProps"); if P then P:Destroy() end
P = Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local RIG, used = {}, {}
local function rig(who, name)
  name = name or who; local q = RIG[name]
  if not q then
    local r = CAST[who]:Clone(); r.Name = name; if name == "Baby" then r:ScaleTo(0.5); for _, n in { "Wear ca_party", "Hair" } do local h = r:FindFirstChild(n); if h then h:Destroy() end end end; for _, d in r:GetDescendants() do if d:IsA("BasePart") then d.Locked = true end end; local ride = {}
    for _, d in r:GetDescendants() do if d:IsA("BasePart") and d.Parent ~= r then                 -- hair, face, shoes and coat ride a body part
      local a = d; while a.Parent ~= r do a = a.Parent end
      local c = r[a:GetAttribute("Leg") or a:GetAttribute("On") or "Head"]; ride[#ride + 1] = { d, c, c.CFrame:ToObjectSpace(d.CFrame) } end end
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
  pose(q, CF(OX + x, z + ((sit and 1.42 or 3.02) - dn + (p.HOP or 0)) * k, -y) * CFrame.Angles(0, -rad(face), 0), p); return q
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
local function stride(q, dist, w, k, o)
  local u = (dist / (8 * q.k * math.sin(rad(60 * w)))) % 1 * 11; local i = math.floor(u); local p = {}
  for c, l in WALK do p[c] = lerp(l[i % 11 + 1], l[(i + 1) % 11 + 1], u - i) * w * k end
  p.RA, p.LA = { p.RA * 0.8, 0 }, { p.LA * 0.8, 0 }; for c, v in o or {} do p[c] = v end
  return p
end

---------------------------------------------------------------- cakes, props
local SPOTS = {}; for k, q in { { 20, 0.93 }, { 14, 0.66 }, { 7, 0.36 } } do for i = 0, q[1] - 1 do local a = 2 * math.pi * (i + 0.5 * ((k - 1) % 2)) / q[1] - math.pi / 2; SPOTS[#SPOTS + 1] = { q[2] * math.cos(a), q[2] * math.sin(a), 1.18 - 0.42 * q[2] ^ 2.2 } end end   -- as candles_kit.spots()
local HOME, CAKE = {}, {}
local function clone(name, parent, k) local m = PROPS[name]:Clone(); m.Parent = parent; if k ~= 1 then m:ScaleTo(k) end; for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false; d.CanQuery = false; d.Locked = true end end; return m end
local function flame(m) for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Color = d.Name:find("core") and C(255, 246, 214) or C(255, 112, 22); d.Material = Enum.Material.Neon; if d.Name:find("core") then d.Size = d.Size * 1.45 else d.Transparency = 0.38 end end end; return m end
local function noise(T, i, hz) return math.noise(T * (hz or 2.2), i * 7.31, 3.7) end
-- kind: "one" (blue), "forty" (yellow), or a number of white candles; the cake is made once and moved. lit = share still burning
local function cake(id, kind, x, y, z, T, o)
  o = o or {}; local k = o.k or 1; local c = CAKE[id]
  if not c then
    c = { root = Instance.new("Model"), sticks = {} }; c.root.Name = "Cake_" .. id; c.root.Parent = P; c.cake = clone(o.base or "ca_cake", c.root, k)
    local pts = {}; if kind == "one" then pts = { { 0, 0, 1.18 } } elseif kind == "forty" then pts = SPOTS elseif kind == "stubs" then for _, p in SPOTS do if p[2] > 0 or math.abs(p[1]) * 0.927 + p[2] * 0.375 > 0.09 then pts[#pts + 1] = p end end elseif kind == 2 then pts = { { -0.5, 0, 1.07 }, { -0.06, 0, 1.18 } }
    else for i = 0, kind - 1 do local r = 1.0 * math.sqrt((i + 0.5) / kind); local a = i * 2.39996; pts[#pts + 1] = { r * math.cos(a), r * math.sin(a), 1.18 - 0.42 * r ^ 2.2 } end end
    local w = kind == "stubs" and "ca_stub" or kind == "one" and "ca_candle_blue" or kind == "forty" and "ca_candle_yellow" or "ca_candle_white"; for i, p in pts do c.sticks[i] = { p, clone(w, c.root, k * (o.ck or 1)), kind ~= "stubs" and flame(clone("ca_flame", c.root, k * (o.ck or 1))) or nil } end
    local g = Instance.new("Part"); g.Name = "Glow"; g.Anchored = true; g.CanCollide = false; g.CanQuery = false; g.Transparency = 1; g.Size = Vector3.one * 0.2; g.Parent = c.root; c.glow = g; local l = Instance.new("PointLight"); l.Color = C(255, 176, 92); l.Shadows = false; l.Parent = g; c.light = l; CAKE[id] = c
  end
  c.used = true; local M = CF(W(x, y, z)) * CFrame.Angles(rad(o.tip or 0), 0, 0); c.cake:PivotTo(M); local up = (kind == "one" and 0.56 or 0.46) * (o.ck or 1)
  for i, s in c.sticks do local p = s[1]; s[2]:PivotTo(o.sink and CF(0, -300, 0) or M * CF(p[1] * k, (p[3] - 0.04) * k, -p[2] * k)); if s[3] then s[3]:PivotTo((o.out or (o.lit and not o.lit(i, p))) and CF(0, -300, 0) or M * CF(p[1] * k, (p[3] + up) * k, -p[2] * k) * CFrame.Angles(rad((o.wind or 0) + 14 * noise(T, i)), 0, rad((o.side or 0) + 14 * noise(T, i + 50)))) end end
  c.glow.CFrame = M * CF(0, 1.95 * k, 0.35); c.light.Brightness = (o.glow or 0.6) * (1 + 0.22 * noise(T, 9, 4)); c.light.Range = o.range or 7; c.light.Color = o.col or C(255, 176, 92); return c
end
local function box(name, size, col, mat, shape) local p = P:FindFirstChild(name); if not p then p = Instance.new("Part"); p.Name = name; p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.Locked = true; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth; if shape then p.Shape = shape end; p.Size = size; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic; p.Parent = P end; return p end
local function home(m) if not HOME[m] then HOME[m] = m:GetAttribute("Home") or m:GetPivot(); m:SetAttribute("Home", HOME[m]) end; return HOME[m] end
local function doors(a) for q, n in { [-1] = "DoorL", [1] = "DoorR" } do local m = DIN[n]; m:PivotTo(home(m) * CFrame.Angles(0, rad(q * a), 0)) end end   -- they swing out into the dining room, clear of whoever carries a cake through
local function away(m, gone, south) m:PivotTo(home(m) + V(0, gone and -200 or 0, south or 0)) end
local function chairs(gone) for _, c in DIN:GetChildren() do if c.Name == "Chair" then away(c, gone) end end end   -- there are two
local function bow(on) for _, d in DIN.Kitchen.ca_box:GetDescendants() do if d:IsA("BasePart") and (d.Name:find("^bow__") or d.Name:find("^lid__")) then d.Transparency = on and 0 or 1 end end end
local function S_(t, hz, ph) return math.sin(2 * math.pi * (hz * t + (ph or 0))) end
do local base = stride; stride = function(q, ...) local p = base(q, ...); local w = q.r:FindFirstChild("Wear Torso"); if w and w:FindFirstChild("Skirt") then p.RL = (p.RL or 0) * 0.18; p.LL = (p.LL or 0) * 0.18 end; return p end end   -- short steps in a skirt: the knee stays inside it
local function near(a) return { RA = { a, -4 }, LA = { a, -4 } } end
local function with(p, o) for k, v in o do p[k] = v end; return p end
-- someone walking south or north by 'dist'; arms from o
local function step(q, x, y, dist, face_, w, o) return put(q, x, y, 0, face_, stride(q, dist, w or 0.55, 1, o)) end
-- lens: from p looking at l, vertical fov; push = share of the way in by the end; roll in degrees
local function lens(p, l, fov, push, u, T, roll)
  local a, b = W(p[1], p[2], p[3]), W(l[1], l[2], l[3]); local e = 0.6 * (1 - (1 - u) ^ 2) + 0.4 * u; a = a + (b - a) * push * e
  return CFrame.lookAt(a, b) * CFrame.Angles(rad(0.28 * noise(T, 21, 0.7)), rad(0.28 * noise(T, 33, 0.7)), rad(roll or 0)), fov
end
local FPS = 30
-- the tea room's own light for this frame: k = share of its lamps left on, amb = the shade colour. Reset every frame; what a shot does not set stays as built
local DIM, AMB = 1, nil
local function room(k, amb) DIM, AMB = k, amb end
local AIR = { tea = C(92, 80, 74), night = C(56, 64, 58), morning = C(150, 140, 122) }
local function roomlight(set) game:GetService("Lighting").Ambient = AMB or AIR[set]; for _, l in DIN:GetDescendants() do if l:IsA("Light") then local b = l:GetAttribute("Full") or l.Brightness; l:SetAttribute("Full", b); l.Brightness = b * DIM end end end
local CUTS, S = { 0, 1.1, 2.516, 3.532, 4.828, 5.86, 7.196, 8.084, 9.244, 9.884, 10.62, 11.316, 12.116, 13.288, 14.312, 15.288, 16.144, 17.12, 18.296, 19.096, 20.654, 22.443, 23.605, 25.072, 26.538, 27.738, 28.9, 31.491, 32.577, 34.138, 34.938, 36.081, 37.11, 37.91, 38.843, 42.3 }, {}
local function shot(name, set, who, fn) local i = #S + 1; S[i] = { name = name, set = set, who = who, fn = fn, t0 = CUTS[i], d = CUTS[i + 1] - CUTS[i] } end

---------------------------------------------------------------- the shots
-- a cake is always carried on a wooden tray that runs through both hands (arms at 45: hands at 2.4); w = tray width
local GRIP = 45
local function tray(id, kind, x, y, z, T, o) o = o or {}; return cake(id, kind, x, y + 0.2, z + 0.3, T, o) end   -- both hands under the plate
local function lamp(x, y, z, b, range, col, name) local q = box(name or "Room lamp", Vector3.one * 0.2, C(255, 255, 255)); q.Transparency = 1; q.CFrame = CF(W(x, y, z)); local l = q:FindFirstChildOfClass("PointLight") or Instance.new("PointLight"); l.Shadows = false; l.Brightness = b; l.Range = range; l.Color = col or C(255, 200, 110); l.Parent = q end
local function gift(dx, dy, open) local m = DIN.Kitchen.ca_box; m:PivotTo(home(m) + V(dx, 0.6, -dy)); local c = m:GetPivot().Position; box("Tray stand", V(2.3, 2.54, 1.7), C(96, 74, 58), Enum.Material.Wood).CFrame = CF(c.X, 1.3, c.Z)
  if open then for q = -1, 1, 2 do local at0 = V(c.X + q * 0.3, c.Y + 0.98, c.Z + 0.55); for i = 1, 9 do local u = i / 9; local nx = V(c.X + q * (0.3 + 0.42 * u) + 0.1 * math.sin(u * 9 + q), c.Y + 0.98 + (i < 4 and 0.1 * math.sin(u * 9) or -1.9 * (u - 0.33)), c.Z + 0.55 + math.min(u * 3.2, 0.82)); box("Tray ribbon" .. q .. i, V(0.2, 0.04, (nx - at0).Magnitude + 0.05), C(250, 200, 50), Enum.Material.Fabric).CFrame = CFrame.lookAt((at0 + nx) / 2, nx); at0 = nx end end
    box("Tray lid", V(1.9, 0.16, 1.5), C(250, 246, 236)).CFrame = CF(c.X + 1.15, c.Y + 0.62, c.Z + 0.5) * CFrame.Angles(0, 0, rad(-64)) end end   -- the box undone: ribbon hanging over the edge, lid leaning on its side
local SMEAR = { { "Right Arm", "Front", 0.62, 0.5, 0.42 }, { "Left Arm", "Front", 0.36, 0.3, 0.6 } }   -- arm, side, size, height up from the hand: one big wipe, one dab
local function icing(q) settle(q); for i, m in SMEAR do local arm = q.r[m[1]]; local c = box("Icing" .. i, V(m[3], m[4], 0.02), C(255, 255, 255)); c.Transparency = 1; if not c:FindFirstChild("D") then local e = Instance.new("Decal"); e.Name = "D"; e.Face = Enum.NormalId.Front; e.Texture = FACES.Icing_smear; e.Color3 = C(232, 206, 170); e.Parent = c end
  c.CFrame = arm.CFrame * CF(i == 2 and 0.2 or 0, -arm.Size.Y / 2 + m[5], -(arm.Size.Z / 2 + 0.09)) end end   -- painted flat on her white cuffs
local function hold(o) return with({ RA = { GRIP, -15 }, LA = { GRIP, -15 } }, o or {}) end
shot("s1 cake lands", "tea", "Boy", function(t, u, d, T)                              -- WIDE: the Baker swings the cake in from the left and lands it at the lens; the boy hops; the grins drop
  local l = clamp(0.35 + t / 0.42); l = clamp(l * l * (2 - l)); away(DIN.Table, false, 2.5); lamp(0.6, -0.4, 6.0, 0.7, 11, C(255, 176, 118)); local z, x = 0.95 * (1 - l), -0.75 * (1 - l); local land = t > 0.4 and math.exp(-(t - 0.4) * 9) * math.cos((t - 0.4) * 34) or 0
  cake("his", "one", x, -2.7, 2.02 + z, T, { wind = 26 * (1 - l) + 34 * land, side = -22 * (1 - l), glow = 0.8, tip = 3 * land }); local g = ease((t - 0.6) / 0.28)
  local b = put(rig("Boy"), 0, 3.3, 1.2 + 1.0 * math.max(0, math.sin(math.pi * clamp((t - 0.08) / 0.42))), 180, { RA = { lerp(172, 12, g), 6 }, LA = { lerp(172, 12, g), 6 }, BF = -4 * (1 - g), HU = 14 - 14 * g }); face(b, g < 0.5 and "Boy_grin" or "Boy_puzzled")
  face(put(rig("F1"), -2.35 - 0.3 * g, 4.4 + 0.6 * g, 0.5, 158, { RA = { lerp(120, 10, g), 10 }, LA = { lerp(80, 6, g), 14 }, BF = lerp(0, -10, g), HU = lerp(14, 0, g) }), g < 0.4 and "Pal_grin" or "Pal_worry"); face(put(rig("F2"), 2.35 + 0.3 * g, 4.6 + 0.6 * g, 0.5, 202, { RA = { lerp(80, 6, g), 14 }, LA = { lerp(130, 10, g), 10 }, BF = lerp(0, -10, g), HU = lerp(14, 0, g) }), g < 0.5 and "Kit_grin" or "Kit_shock")
  face(put(rig("Mum"), 3.5, 7.9, 1.0, 194, { RA = { 60 + 20 * S_(t, 3) * (1 - g), -20 }, LA = { 60 - 20 * S_(t, 3) * (1 - g), -20 }, HU = -4 }), g < 0.6 and "Mom_happy" or "Mom_uneasy"); face(put(rig("Gran"), -3.5, 7.7, 1.0, 166, { RA = { lerp(70, 40, g), -24 }, LA = { lerp(70, 40, g), -24 }, BF = -6 * g }), g < 0.5 and "Kemp_happy" or "Kemp_shocked")
  face(put(rig("N2"), -1.55, 9.0, 0.6, 176, { RA = { 40 - 20 * g, -10 }, LA = { 40 - 20 * g, -10 } }), g < 0.6 and "Husband_glad" or "Husband_lost")
  local k = ease((t - 0.5) / 0.45); local bx = -3.75 + 0.3 * l - 2.2 * k; face(put(rig("Baker"), bx, -2.7, 0, 90 + 8 * k, { RA = { lerp(lerp(78, 44, l), 20, k), -20 * (1 - k) }, LA = { lerp(lerp(78, 44, l), 20, k), -20 * (1 - k) }, BF = 10 * l * (1 - k), RL = 22 * (1 - l) + 20 * k, LL = -22 * (1 - l) - 20 * k }), "F3_pity")
  return lens({ 0.15, -8.4, 4.9 }, { 0.05, 1.6, 4.1 }, 62, -0.3, u, T, 3 * (1 - out(t / 0.3)))
end)
shot("s2 one candle", "tea", "Boy", function(t, u, d, T)                              -- INSERT: the one blue candle up the middle; he looks round it, left, then right, for the rest
  away(DIN.Step, true); lamp(0, -1.6, 5.4, 0.5, 8); cake("his", "one", 0, -0.2, 2.02, T, { glow = 2.4, range = 7, wind = -8 * ease(t / 0.3) }); local x = key(t, { 0, 0, 0.15, 0, 0.42, -0.8, 0.72, -0.8, 1.0, 0.8, 1.42, 0.8 })
  local b = put(rig("Boy"), 0.3 * x, 3.1, 0.75, 180, { BF = 5 + 4 * ease(t / 0.3), HU = 12, HT = -34 * x, BS = 8 * x, RA = { 24, 8 }, LA = { 24, 8 } }); face(b, "Boy_puzzled")
  face(put(rig("Gran"), -2.9, 7.7, 0, 162, { RA = { 40, -24 }, LA = { 40, -24 } }), "Kemp_shocked"); face(put(rig("Mum"), 2.9, 7.9, 0, 198, { RA = { 40, -20 }, LA = { 40, -20 }, HT = 8 * S_(t, 0.7) }), "Mom_uneasy")
  return lens({ 0, -5.4, 5.35 }, { 0, 1.6, 4.55 }, 40, 0.2, u, T)
end)
shot("s3 turning ten", "tea", "Boy", function(t, u, d, T)                             -- FULL: TEN TODAY over him; he turns to a friend, both step back from him
  lamp(-0.4, -1.6, 6.4, 0.8, 10, C(255, 226, 190), "Boy lamp");  away(DIN.Table, true); away(DIN.Step, true); local k = ease(t / 0.3); local k2 = ease((t - 0.52) / 0.26)
  local b = put(rig("Boy"), 0, 4.6, 0, 180 + 38 * k - 66 * k2, { RA = { 10 + 26 * k * (1 - k2), 4 }, LA = { 10 + 26 * k2, 4 }, HT = -16 * k + 30 * k2, BF = 6 * k, HU = 2 }); face(b, t < 0.5 and "Boy_puzzled" or "Boy_worry")
  local a, c = clamp((t - 0.14) / 0.4), clamp((t - 0.5) / 0.4); local f1, f2 = rig("F1"), rig("F2")
  face(put(f1, -1.75 - 0.35 * a, 4.9 + 2.3 * a, 0, 125, stride(f1, -2.1 * a, 0.6, a > 0 and a < 1 and 1 or 0, { RA = { 40 * a, 0 }, LA = { 40 * a, 0 }, BF = -8 * a })), "Pal_worry"); face(put(f2, 1.75 + 0.35 * c, 5.1 + 2.3 * c, 0, 235, stride(f2, -2.1 * c, 0.6, c > 0 and c < 1 and 1 or 0, { RA = { 40 * c, 0 }, LA = { 40 * c, 0 }, BF = -8 * c })), c < 0.4 and "Kit_worry" or "Kit_shock")
  face(put(rig("Gran"), -3.4, 9.3, 0, 166, { RA = { 40, -24 }, LA = { 40, -24 } }), "Kemp_shocked"); face(put(rig("Mum"), 3.4, 9.5, 0, 196, { RA = { 30, -20 }, LA = { 30, -20 } }), "Mom_uneasy")
  return lens({ 1.0, -4.9, 3.6 }, { 0, 5, 4.25 }, 50, 0.1, u, T)
end)
shot("s4 our town", "street", "Woman", function(t, u, d, T)                           -- WIDE: people come out of the baker's with their cakes, the Baker waves them off, a kid runs up to count
  local a, c = 3.4 * t, 4.4 * t; local w, o, bk, k = rig("Woman"), rig("Old"), rig("Baker"), rig("F2", "Kid"); for _, q in k.ride do if q[1]:IsA("BasePart") and q[1]:FindFirstAncestor("Wear ca_party") then q[1].Transparency = 1 end end
  step(w, -2.0 - 0.3 * t, 3.6 - a, a + 1, 183, 0.62, hold({ HT = 10 * S_(t, 0.6) })); face(w, "Pal_grin"); tray("w31", 60, -2.0 - 0.3 * t, 1.85 - a, 2.0, T, { k = 0.8, glow = 0.8, wind = 24 })
  step(o, -0.9 + 1.0 * t, 8.6 - c, c, 163, 0.6, hold({ HT = -8 })); face(o, "QOldMan_calm"); tray("w7", 2, -0.9 + 1.0 * t + 0.3, 6.85 - c, 2.1, T, { k = 0.86, glow = 0.5, wind = 20 })
  put(bk, 4.0, 8.0, 0, 200, { LA = { 16, 4 }, RA = { 120 + 20 * S_(t, 2.0), 8 }, HT = 10 }); face(bk, "Husband_glad"); local g = clamp(t / 0.9); put(k, 5.7 - 0.9 * g, 2.0, 0, 292, stride(k, 0.9 * g, 0.6, g < 1 and 1 or 0, { BF = 8, HT = 10, LA = { 50 * g, 0 } })); face(k, "Kit_grin")
  return lens({ 0.3, -14.6, 3.3 }, { 0.1, 5, 6.0 }, 66, 0.08, u, T)
end)
shot("s5 four days old", "street", "Mother", function(t, u, d, T)                     -- FULL: a new baby in a sling, about ninety candles
  local a = 3.4 * t; local dad, m, by = rig("Dad"), rig("Mother"), rig("F2", "Baby"); local h = ease((t - 0.45) / 0.2)
  step(dad, -1.35, 2.7 - a, a, 180, 0.5, hold({ HT = 26 * h, BS = -3 * h, BF = -5 * h })); face(dad, "Husband_glad"); step(m, 1.6, 2.9 - a, a + 1.8, 182, 0.36, { RA = { 50, -20 }, LA = { 50, -20 }, HT = 12 * S_(t, 0.9), HU = -4 }); face(m, t < 0.5 and "Mom_happy_talk_2" or "Mom_happy_talk_1")
  put(by, 1.72, 1.4 - a, 1.02 + 0.06 * S_(t, 3), 196, { HU = 4 * S_(t, 3), HT = 16, RA = { 128 + 16 * S_(t, 2.6), 14 } }); face(by, "Baby_new"); for _, n in { "Torso", "Left Arm", "Right Arm", "Left Leg", "Right Leg" } do by.r[n].Transparency = 1 end; for _, q in by.ride do if q[2] ~= by.r.Head and q[1]:IsA("BasePart") then q[1].Transparency = 1 end end
  local hd = by.r.Head.CFrame; local BL, BD = C(240, 158, 138), C(214, 122, 106)
  local function egg(n, size, col, cf) local e = box("Sling" .. n, size, col, (n == " arm" or n == " fist") and Enum.Material.SmoothPlastic or Enum.Material.Fabric); if not e:FindFirstChildOfClass("SpecialMesh") then local q = Instance.new("SpecialMesh"); q.MeshType = Enum.MeshType.Sphere; q.Parent = e end; e.CFrame = cf end
  local B0 = CF(W(1.72, 1.5 - a, 2.38)) * CFrame.Angles(0, 0, rad(22)); egg("", V(1.3, 1.75, 1.1), BL, B0); egg(" hood", V(1.2, 1.16, 0.84), BL, hd * CF(0, 0.05, 0.3)); egg(" tuft", V(0.16, 0.26, 0.14), C(112, 70, 44), hd * CF(0.02, 0.4, -0.22) * CFrame.Angles(0, 0, rad(20)))
  for i = 0, 2 do egg(" fold" .. i, V(1.24 - 0.14 * i, 0.16, 1.14 - 0.1 * i), BD, B0 * CF(0, 0.12 - 0.3 * i, 0) * CFrame.Angles(0, 0, rad(i % 2 == 0 and 24 or -20))) end   -- the wrap's crossed edges
  local w2 = 0.05 * S_(t, 2.6); egg(" arm", V(0.24, 0.5, 0.24), C(231, 180, 144), CF(W(1.28, 0.98 - a, 2.94 + w2)) * CFrame.Angles(0, 0, rad(40))); egg(" fist", V(0.28, 0.28, 0.28), C(231, 180, 144), CF(W(1.1, 0.94 - a, 3.14 + 1.6 * w2)))   -- reaches for the cake
  tray("w90", 90, -1.35, 0.95 - a, 2.05, T, { k = 0.86, glow = 0.7, wind = 20 }); local cd = box("Card", V(1.9, 0.52, 0.08), C(252, 246, 230)); cd.CFrame = CF(W(-1.35, -0.12 - a, 2.42)) * CFrame.Angles(rad(-8), 0, 0)
  if not cd:FindFirstChild("G") then local g = Instance.new("SurfaceGui"); g.Name = "G"; g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 90; g.LightInfluence = 1; g.Parent = cd; local l = Instance.new("TextLabel"); l.Size = UDim2.fromScale(0.94, 0.86); l.Position = UDim2.fromScale(0.03, 0.07); l.BackgroundTransparency = 1; l.Text = "4 DAYS OLD"; l.TextScaled = true; l.Font = Enum.Font.LuckiestGuy; l.TextColor3 = C(120, 44, 42); l.Parent = g end
  return lens({ -0.1, -9.0 - 0.75 * a, 4.6 }, { -0.12, 1.5 - a, 3.9 }, 59, 0.05, u, T)
end)
shot("s6 ninety-three", "street", "Old", function(t, u, d, T)                         -- MEDIUM: two candles, two nods, then he laughs and lifts it
  local n = (t > 0.22 and t < 0.86) and 24 * math.max(0, S_(t - 0.22, 1 / 0.32)) or 0; local up = ease((t - 0.86) / 0.2); local g = ease(t / 0.4); local o, b = rig("Old"), rig("Baker"); local j = up * 0.05 * S_(t, 7)
  put(o, 0.1, 2.4, 0, 180, { RA = { GRIP - 4 + 10 * up, -14 }, LA = { GRIP - 4 + 10 * up, -14 }, HU = -4 * (1 - up) - n + 14 * up, BF = 3 - 13 * up, BS = 6 * up * S_(t, 3) }); face(o, up > 0.3 and "Old_laugh" or "QOldMan_calm"); tray("w2", 2, 0.1, 0.62 + 0.08 * up, 2.3 + 0.3 * up + j, T, { k = 0.66, glow = 0.4, wind = -6 + 20 * up })
  put(b, -3.4 - 1.6 * g, 3.6 + 1.2 * g, 0, 110 + 40 * g, stride(b, -2.0 * g, 0.45, g < 1 and 1 or 0, { RA = { 62 - 46 * g, 0 }, LA = { 62 - 46 * g, 0 }, BF = 8 * (1 - g) })); face(b, "F3_pity")
  return lens({ 0.9, -5.6, 5.1 }, { 0.05, 1.8, 3.75 }, 45, 0.2, u, T)
end)
shot("s8 nobody sang", "tea", "Boy", function(t, u, d, T)                             -- WIDE, pulling back: everyone backs off, Gran drops into a chair, a ring of space round one boy
  lamp(-0.6, 0.6, 6.2, 0.5, 11); lamp(0.2, 1.2, 5.6, 1.5, 5.5, C(255, 226, 190), "Boy lamp"); cake("his", "one", 0, -0.2, 2.02, T, { glow = 0.9 }); local a = ease(t / 0.62); face(put(rig("Boy"), 0, 3.3, 1.2, 180, { RA = { 6, 6 }, LA = { 6, 6 }, HU = -8, HT = 34 * key(t, { 0, 0, 0.3, 1, 0.75, -1 }) }), "Boy_worry")
  local f1, f2, n1, n2, g = rig("F1"), rig("F2"), rig("Mum"), rig("N2"), rig("Gran"); local w = a < 1 and 1 or 0; local dn = 1 - ease((t - 0.42) / 0.25); local up = { RA = { 62 * a * dn, -6 }, LA = { 62 * a * dn, -6 }, BF = -4 * a }
  face(put(f1, -2.6 - 2.6 * a, 4.6 + 1.6 * a, 0, 130, stride(f1, -3.2 * a, 0.6, w, up)), "Pal_worry"); face(put(f2, 2.6 + 1.7 * a, 4.6 + 1.2 * a, 0, 230, stride(f2, -3.1 * a, 0.6, w, up)), "Kit_worry")
  face(put(n1, 3.3 + 0.6 * a, 7.9 + 1.7 * a, 0, 196, stride(n1, -2.0 * a, 0.5, w, up)), "Mom_low"); face(put(n2, -2.6 - 0.7 * a, 8.0 + 1.6 * a, 0, 170, stride(n2, -1.8 * a, 0.5, w, up)), "Husband_sad")
  local s = ease((t - 0.2) / 0.22); DIN.Chair:PivotTo(home(DIN.Chair) + V(-3.8, 0, -8.8)); face(put(g, -6.7, 8.5 + 0.2 * s, lerp(0, 1.53, s), 150, { RA = { 70 * s, -10 }, LA = { 70 * s, -10 }, BF = 10 * (1 - s) - 6 * s }, s > 0.55), "Kemp_sad")
  return lens({ 1.4, -10.2, 6.5 }, { -0.3, 4.4, 3.6 }, 62, -0.12, u, T)
end)
shot("s9 got it wrong", "tea", "Mum", function(t, u, d, T)                            -- MEDIUM, across the table: she pushes in, sweeps an arm at the cake, then reaches for it; a smile much too bright
  local w = ease((t + 0.1) / 0.5); local m = rig("Mum"); local a = key(t, { 0, 0, 0.3, 0, 0.5, 1, 0.9, 1 }); local r = ease((t - 0.9) / 0.2); local sw = ease((t - 0.52) / 0.34); lamp(-8.6, 6.6, 6.4, 0.6, 13); cake("his", "one", 0, -0.2, 2.02, T, { glow = 0.8 })
  put(m, lerp(-4.6, -2.0, w), lerp(4.6, 2.85, w), 0, lerp(120, 156, w) - 14 * r, stride(m, 3.4 * w, 0.5, 1 - w, { RA = { lerp(16 + 34 * a, 60, r), 8 * a * (1 - sw) - 14 * math.max(r, sw) }, LA = { lerp(12, 56, r), 6 - 14 * r }, HT = 16 * S_(t, 0.9), HU = 2, BF = 14 * r, BS = 6 * a })); face(m, ({ "Mom_happy_talk_1", "Mom_happy_talk_2", "Mom_happy_talk_1", "Mom_happy" })[math.floor(t * 7) % 4 + 1])
  face(put(rig("Boy"), 0.3, 3.4, 1.2, 214, { HT = -20, HU = 4, RA = { 10, 4 }, LA = { 10, 4 } }), "Boy_worry"); face(put(rig("N2"), -2.9, 7.4, 0, 172, { HT = -16 * w }), "Husband_lost")
  return lens({ 3.4, -5.6, 5.0 }, { -1.3, 2.4, 3.6 }, 48, 0.16, u, T)
end)
shot("s10 he shakes his head", "tea", "Baker", function(t, u, d, T)                   -- FULL past Mum: the Baker, cap in both hands, shakes his head: he was not wrong
  away(DIN.Table, true); away(DIN.Step, true); local b = rig("Baker"); put(b, -8.8, -1.5, 0, 92, { RA = { 26, -14 }, LA = { 26, -14 }, HT = key(t, { 0, 30, 0.2, -34, 0.4, 34, 0.56, -20, 0.64, -20 }), HU = 3, BF = 2 }); face(b, "Baker_no")
  local cp = CAKE.cap; if not cp then cp = clone("ca_cap", P, 0.95); for _, q in cp:GetDescendants() do if q:IsA("BasePart") then q.Color = q.Color:Lerp(C(92, 98, 94), 0.85) end end; CAKE.cap = cp end; settle(b); local mid = (hand(b, "R") + hand(b, "L")) / 2; cp:PivotTo(CF(mid + V(0.35, -0.1, 0)) * CFrame.Angles(0, rad(90), 0) * CFrame.Angles(rad(-20), 0, 0))
  lamp(-6.2, -4.6, 5.6, 0.9, 11, C(255, 196, 140));
  return lens({ -1.6, -2.5, 5.0 }, { -8.7, -1.6, 4.0 }, 41, 0.1, u, T)
end)
shot("s11 carries it back", "tea", "Mum", function(t, u, d, T)                        -- FULL, from the wall beside the kitchen door: she carries it off the table towards the door, her smile gone, the boy after her
  away(DIN.Step, true); chairs(true); local a = 5.6 * t; local m, b = rig("Mum"), rig("Boy"); local dx, dy = 0.71, 0.704; local X, Y = -2.6 + dx * a, 3.5 + dy * a; lamp(-10.2, 3.4, 7.0, 1.1, 10, C(255, 200, 150)); lamp(-9.6, -5.6, 7.4, 1.3, 12, C(255, 200, 150), "Gold lamp"); lamp(-6.5, 1.0, 9.0, 0.6, 12, C(255, 200, 150), "Door lamp")
  step(m, X, Y, a, 45, 0.72, hold({ HU = -2, BF = 6, HT = -26 * ease((t - 0.02) / 0.2) })); face(m, t < 0.22 and "Mom_happy" or "Mom_low"); tray("hisc", "one", X + 1.75 * dx, Y + 1.75 * dy, 2.14, T, { glow = 0.9, wind = -30, k = 0.72, ck = 1.35 })
  local h = clamp((t - 0.06) / 0.6); step(b, -1.0 + 2.2 * h, 2.3 + 1.3 * h, 2.5 * h, 45, 0.6, { LA = { 66 * h, -8 }, BF = 10 * h, HT = 4 }); face(b, "Boy_worry"); face(put(rig("Gran"), -6.6, 6.6, 0, 100, { HT = 10 * h, RA = { 40, -24 }, LA = { 40, -24 } }), "Kemp_shocked");
  face(put(rig("Baker"), -8.8, -1.5, 0, 60, { RA = { 26, -14 }, LA = { 26, -14 }, HT = -10 * h, HU = 3 }), "Baker_no")
  return lens({ 8.8 + 0.5 * a, 9.2 + 0.1 * a, 4.5 }, { -2.0 + dx * a, 3.7 + dy * a, 3.2 }, 48, 0.04, u, T)
end)
shot("s12 to the kitchen", "tea", "Mum", function(t, u, d, T)                         -- WIDE: she backs through the doors past the white box; they swing shut on him
  bow(true); gift(-0.35, -2.3); lamp(1.4, 6.4, 8.2, 0.7, 11, C(255, 176, 118)); doors(96 * (1 - ease((t - 0.2) / 0.3))); local a = ease((t + 0.03) / 0.5); local m, b = rig("Mum"), rig("Boy"); local y = 9.8 + 4.8 * a
  put(m, 4.75, y, 0, 180, stride(m, -4.8 * a, 0.62, a < 1 and 1 or 0, hold({ HU = -6 }))); face(m, "Mom_low"); tray("hisc", "one", 4.75, y - 1.75, 2.14, T, { glow = 0.6, k = 0.72, ck = 1.35, wind = -20 })
  local h = clamp(t / 0.62); step(b, 1.0 + 1.6 * h, 3.0 + 5.4 * h, 6.0 * h, 16, 0.8, { BF = 10, RA = { 70 * ease((h - 0.6) / 0.3), 0 }, LA = { 70 * ease((h - 0.6) / 0.3), 0 } }); face(b, "Boy_worry"); face(put(rig("Gran"), 0.2, 9.0, 0, 110, { HT = -20, RA = { 40, -20 }, LA = { 40, -20 } }), "Kemp_shocked")
  return lens({ 6.4, -5.4, 4.2 }, { 5.0, 11, 3.9 }, 54, 0.14, u, T)
end)
shot("s13 she came out", "tea", "Mum", function(t, u, d, T)                           -- FULL: the doors burst open, she walks out through them, and the room turns gold
  away(DIN.Table, true); chairs(true); away(DIN.Step, true); bow(false); gift(-0.35, -2.3, true); local gd = ease((t - 0.08) / 0.4); room(0.72 - 0.2 * gd, C(lerp(86, 90, gd), lerp(76, 60, gd), lerp(72, 40, gd))); lamp(-0.8, 8.4, 7.6, 2.6 * gd, 7, C(255, 124, 56)); lamp(9.6, 8.4, 9.4, 2.0 * gd, 6, C(255, 124, 56), "Gold lamp"); lamp(2.6, 3.6, 0.6, 0.5 * gd, 4, C(255, 140, 60), "Floor lamp"); local by = rig("Boy"); face(step(by, 1.35 - 0.25 * gd, 7.5 - 1.0 * gd, -1.1 * gd, 24, 0.5, { HU = 4 + 10 * gd, BF = -8 * gd, RA = { 4, 0 }, LA = { 8 + 10 * gd, 4 } }) or by, "Boy_puzzled"); doors(100 * out((t + 0.03) / 0.27)); lamp(1.4, 6.4, 8.2, 0.4 - 0.35 * gd, 11, C(255, 176, 118), "Door lamp"); local a = 7.0 * t; local m = rig("Mum"); step(m, 4.75, 14.5 - a, a, 180, 0.62, hold({ BF = -3, HU = 6 })); face(m, "Mom_happy_talk_2")
  icing(m); tray("hers41", "forty", 4.75, 12.75 - a, 2.14, T, { k = 0.76, glow = 1.4 * gd, range = 11, col = C(255, 140, 74), wind = 24 }); face(put(rig("Gran"), 0.2, 9.2, 0, 100, { RA = { 90, 30 }, LA = { 90, 30 }, BF = -8 }), "Kemp_shocked")
  return lens({ 2.1, -2.6, 3.3 }, { 4.6, 11.0, 3.9 }, 52, -0.04, u, T)
end)
shot("s14 forty-one", "tea", "Mum", function(t, u, d, T)                              -- INSERT: she lands it at the lens: rings of yellow
  local l = clamp(t / 0.36); l = clamp(l * l * (2 - l)); local z = 0.55 * (1 - l); local land = t > 0.36 and math.exp(-(t - 0.36) * 9) * math.cos((t - 0.36) * 34) or 0
  room(0.4, C(92, 72, 56)); lamp(-3.2, 7.8, 5.6, 0.7, 12, C(255, 190, 120)); lamp(3.6, 7.8, 5.6, 0.5, 12, C(255, 190, 120), "Gold lamp"); cake("forty", "forty", 0, -0.2, 2.02 + z, T, { glow = 1.4, range = 10, col = C(255, 188, 140), wind = 26 * (1 - l) + 40 * land, tip = 3 * land }); away(DIN.Step, true); local m = rig("Mum"); put(m, 0.2, 2.75, 0, 182, { RA = { lerp(82, 46, l), -10 }, LA = { lerp(82, 46, l), -10 }, BF = lerp(2, 12, l) - 8 * ease((t - 0.6) / 0.4), HU = -4, HT = 10 * S_(t, 0.5) }); face(m, t < 0.5 and "Mom_happy_talk_1" or "Mom_happy")
  face(put(rig("F1"), -3.0, 5.0 - 0.8 * l, 0, 146, { RA = { 90 * l, 20 }, LA = { 90 * l, 20 }, HU = 4, BF = 8 * l }), "Pal_shock"); face(put(rig("N2"), 4.3, 7.0, 0, 212, {}), "Husband_glad")
  icing(m); return lens({ -1.7, -6.2, 5.2 }, { 0.05, 1.2, 3.7 }, 47, 0.2, u, T, 1.5)
end)

---------------------------------------------------------------- the night kitchen and the next morning
local KB, BITS, WHO = nil, {}, nil
local KZ = 0.85                                                                   -- her cake, his cut cake and the box, one scale
local function bit(id, prop, k, cf) local b = BITS[id]; if not b then b = { m = clone(prop, P, k) }; b.m.Name = "Bit " .. id; BITS[id] = b; for _, d in b.m:GetDescendants() do if d:IsA("BasePart") then if d.Name:find("glass") then d.Material = Enum.Material.SmoothPlastic; d.Transparency = 0.6; d.Color = C(232, 244, 250); d.CastShadow = false elseif d.Name:find("tissue") then d.Material = Enum.Material.SmoothPlastic; d.Color = C(236, 232, 222) end end end end; b.used = true; b.m:PivotTo(cf); return b.m end
local function at3(x, y, z) return CF(W(x, y, z)) end
local function tpart(name, size, col, cf, mat, shape) local p = box("Tray " .. name, size, col, mat, shape); p.CFrame = cf; return p end   -- "Tray" parts are cleared away every frame
-- the white box: lifts straight off the cake like a cover. o.lift = CF of the whole box, o.bow = CF of the ribbon, o.nobow = ribbon gone
local function kbox(x, y, z, o)
  o = o or {}; if not KB then KB = { m = clone("ca_box", P, KZ), off = {} }; KB.m.Name = "Kbox"; local p0 = KB.m:GetPivot(); for _, d in KB.m:GetDescendants() do if d:IsA("BasePart") then KB.off[d] = p0:ToObjectSpace(d.CFrame)
end end
    local d = box("Klabel", V(1.7, 1.1, 0.04), C(250, 246, 236)); KB.off[d] = CF(0, 0.64, 1.6 * KZ); local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 120; g.LightInfluence = 1; g.Parent = d
    for i, q in { { "MUM", 0.16, 0.48 }, { "FOR TOMORROW", 0.68, 0.24 } } do local l = Instance.new("TextLabel"); l.BackgroundTransparency = 1; l.Size = UDim2.fromScale(0.94, q[3]); l.Position = UDim2.fromScale(0.03, q[2]); l.Text = q[1]; l.TextScaled = true; l.Font = Enum.Font.LuckiestGuy; l.TextColor3 = C(120, 40, 44); l.Parent = g end end
  KB.used = true; local M0 = at3(x, y, z) * (o.lift or CF())
  for d, f in KB.off do local rib = d.Name:find("ribbon"); d.CFrame = M0 * (d.Name:find("^bow__") and o.bow or CF()) * f; if rib then d.Transparency = (o.nobow or (o.bow and d.Name:find("^body"))) and 1 or 0 elseif d.Name == "front__cawhite" then d.Transparency = 1 end end
end
-- a torch gripped at the end of an arm (or lying free at cf), shining at 'aim'
local function torch(from, aim, b, ang)
  local cf = CFrame.lookAt(from, aim); tpart("torch body", V(0.8, 0.26, 0.26), C(150, 46, 40), cf * CF(0, 0, -0.2) * CFrame.Angles(0, rad(90), 0), nil, Enum.PartType.Cylinder); tpart("torch head", V(0.26, 0.42, 0.42), C(206, 206, 196), cf * CF(0, 0, -0.68) * CFrame.Angles(0, rad(90), 0), Enum.Material.Metal, Enum.PartType.Cylinder)
  tpart("torch glass", V(0.05, 0.36, 0.36), C(255, 244, 214), cf * CF(0, 0, -0.82) * CFrame.Angles(0, rad(90), 0), Enum.Material.Neon, Enum.PartType.Cylinder)
  local e = tpart("torch eye", Vector3.one * 0.1, C(255, 255, 255), cf * CF(0, 0, -0.9)); e.Transparency = 1; local l = e:FindFirstChildOfClass("SpotLight"); if not l then l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Color = C(255, 232, 190); l.Shadows = true; l.Parent = e end; l.Shadows = true; l.Brightness = b or 4; l.Range = 26; l.Angle = ang or 58
end
local function ray(x, y) local z = 2.02 + KZ * (1.18 - 0.42 * (math.sqrt(x * x + y * y) / KZ) ^ 2.2) + 0.16; local g = P:FindFirstChild("Tray torch glass"); local s = tpart("ray", Vector3.one * 0.05, C(255, 255, 255), g.CFrame); s.Transparency = 1; local b = s:FindFirstChildOfClass("Beam"); if not b then b = Instance.new("Beam"); for q = 0, 1 do local a = Instance.new("Attachment"); a.Name = "A" .. q; a.Parent = s; b["Attachment" .. q] = a end
    b.FaceCamera = true; b.Segments = 12; b.LightInfluence = 0; b.LightEmission = 0.7; b.Color = ColorSequence.new(C(255, 232, 170)); b.Width0 = 0.34; b.Width1 = 0.6; b.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(0.6, 0.78), NumberSequenceKeypoint.new(1, 1) }); b.Parent = s end
  b.Attachment0.WorldPosition = g.Position; b.Attachment1.WorldPosition = W(x, y, z) end   -- the torch's beam, seen (Studio's lights are too coarse for a small spot on the icing)
local function grip(q, side, aim, b, ang) settle(q); torch(hand(q, side), aim, b, ang) end
local function smoke(id, x, y, z, age, T, n, k) if age <= 0 then return end; local h = math.min(age * 2.4, (n or 5) * 0.24); local f = clamp(1 - (age - 0.5) / 1.1); if h < 0.05 or f <= 0 then return end
  local s = tpart("smoke" .. id, Vector3.one * 0.05, C(255, 255, 255), at3(x, y, z)); s.Transparency = 1; local b = s:FindFirstChildOfClass("Beam"); if not b then b = Instance.new("Beam"); for q = 0, 1 do local a = Instance.new("Attachment"); a.Name = "A" .. q; a.Parent = s; b["Attachment" .. q] = a end; b.FaceCamera = true; b.Segments = 24; b.LightInfluence = 1; b.LightEmission = 0; b.Color = ColorSequence.new(C(226, 224, 220)); b.Parent = s end
  local w, sway = k or 1, 26 * math.sin(T * 2.1); b.Width0 = 0.05 * w; b.Width1 = (0.1 + 0.16 * h) * w; b.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1 - 0.55 * f), NumberSequenceKeypoint.new(0.5, 1 - 0.32 * f), NumberSequenceKeypoint.new(1, 1) })
  b.Attachment0.WorldCFrame = CF(W(x, y, z)) * CFrame.Angles(0, 0, rad(90 + sway)); b.Attachment1.WorldCFrame = CF(W(x, y, z + h) + V(0.12 * h * math.sin(T * 1.7), 0, 0)) * CFrame.Angles(0, 0, rad(90 - sway)); b.CurveSize0 = h * 0.45; b.CurveSize1 = h * 0.45 end
local function confetti(n, t, x0, x1, y0, y1, top) for i = 1, n do local r = function(k) return (math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1 end; local z = top - 2.2 * r(1) - (1.6 + 1.6 * r(2)) * t; if z > 0.1 then local long = i % 4 == 0
  local c = tpart("bit" .. i, long and V(0.07, 0.02, 0.6) or V(0.24, 0.03, 0.17), ({ C(206, 60, 52), C(104, 150, 98), C(246, 236, 210), C(236, 142, 112) })[i % 4 + 1], at3(lerp(x0, x1, r(3)) + 0.3 * math.sin(3 * t + i), lerp(y0, y1, r(4)), z) * CFrame.Angles(5 * t * (r(5) + 0.4) + i, 4 * t * r(6) + i * 2, i)); c.CastShadow = false end end end
local function plate(cf) tpart("plate", V(0.08, 1.15, 1.15), C(240, 236, 224), cf * CFrame.Angles(0, 0, rad(90)), nil, Enum.PartType.Cylinder) end
-- what stands in the kitchen when a shot does not touch it: the box on the worktop, his own cake under its cover, the stubs of the missing slice
local function kitchen(T, o)
  o = o or {}; if o.box ~= false then kbox(0, 0, 2.0, o.box) end; cake("cut", "stubs", -7.2, 4.4, 2.02, T, { base = "ca_cake_cut", k = KZ, glow = 0 }); if o.cover ~= false then bit("cover", "ca_cover", KZ, at3(-7.2, 4.4, 2.0)) end
  for i = 0, 5 do bit("row" .. i, "ca_stub", KZ, at3(-8.35 + 0.17 * i, 3.1 - 0.03 * (i % 2), 2.1) * CFrame.Angles(0, 0.4 * i, rad(90))) end
end
local function hers(id, x, y, z, T, o) o = o or {}; o.base = "ca_cake_holes"; o.k = o.k or KZ; o.ck = 1 / o.k; return cake(id, "one", x, y, z, T, o) end
local function tissue(cf) bit("tissue", "ca_tissue", KZ * 1.05, cf) end
local TOP = 2.02 + 1.16 * KZ                                                      -- the crown of her cake on the worktop
local PJ = "BoyPJ"
shot("s15 everybody cheered", "tea", "Boy", function(t, u, d, T)                     -- WIDE from the table edge: the whole room jumps; only the Baker stands still
  room(0.8, C(96, 82, 70)); lamp(0.4, 1.0, 6.4, 0.8, 11, C(255, 196, 148)); lamp(-6.4, 6.0, 8.4, 0.5, 9, C(255, 190, 130), "Gold lamp"); cake("forty", "forty", 0, -0.2, 2.02, T, { glow = 1.3, range = 10, col = C(255, 176, 124), wind = 12 * S_(t, 2.4) })
  local function hop(ph, h) return (h or 0.9) * math.abs(math.sin(math.pi * (t * 2.0 + ph))) end; local function up(ph) return { RA = { 158 + 14 * S_(t, 2, ph), 10 }, LA = { 158 - 14 * S_(t, 2, ph), 10 }, HU = 10 } end
  local j = ease(t / 0.36); face(put(rig("Boy"), 0, 3.3, 1.2 * j + 0.8 * math.sin(math.pi * clamp(t / 0.4)) + (t > 0.45 and hop(0.1, 0.35) or 0), 180, up(0)), "Boy_grin")
  face(put(rig("F1"), -3.0, 4.2, hop(0.3), 160, up(0.3)), "Pal_grin"); face(put(rig("F2"), 2.9, 4.4, hop(0.62), 200, up(0.6)), "Kit_grin"); face(put(rig("Mum"), 3.0, 7.3, 0.5, 194, { RA = { 74 + 16 * S_(t, 4), -18 }, LA = { 74 - 16 * S_(t, 4), -18 } }), "Mom_happy")
  face(put(rig("Gran"), -5.0, 7.4, 0, 158, { RA = { 74 + 16 * S_(t, 4, 0.4), -20 }, LA = { 74 - 16 * S_(t, 4, 0.4), -20 } }), "Kemp_happy"); face(put(rig("N2"), 1.0, 8.6, hop(0.15, 0.6), 184, up(0.15)), "Husband_glad"); face(put(rig("Baker"), -2.15, 8.6, 0.7, 176, { RA = { 26, -14 }, LA = { 26, -14 }, HU = -6 }), "Baker_no")
  confetti(46, t, -5, 5, -3, 7, 9.6); return lens({ -0.9, -12.9, 4.0 }, { 0.0, 4, 4.3 }, 66, 0.16, u, T, 1.5 * (1 - u))
end)
shot("s16 blew out", "tea", "Boy", function(t, u, d, T)                              -- MEDIUM: he rocks back with full cheeks and throws himself at the candles
  room(0.55, C(94, 74, 58)); lamp(1.6, -0.6, 5.4, 0.9, 7, C(255, 190, 130), "Boy lamp"); lamp(-3.2, 7.2, 6.2, 0.7, 11, C(255, 170, 96)); local f = key(t, { 0, -13, 0.24, -16, 0.42, 20, 0.98, 24 }); local bl = ease((t - 0.4) / 0.1)
  cake("forty", "forty", 0, -0.2, 2.02, T, { glow = 1.6 - 0.5 * bl, range = 9, col = C(255, 174, 120), wind = 66 * bl + 10 * bl * S_(t, 8) }); face(put(rig("Boy"), 0, 3.35, 1.2, 180, { BF = f, HU = f > 0 and 10 or 12, RA = { 14 - 1.4 * f, 12 }, LA = { 14 - 1.4 * f, 12 } }), t < 0.36 and "Boy_puffed" or "Boy_blow")
  face(put(rig("F1"), -1.95, 4.9, 0.5, 158, { BF = 8, RA = { 150, 8 }, LA = { 60, -6 }, HU = 4 }), "Pal_grin"); face(put(rig("F2"), 2.2, 5.3, 0.5, 206, { BF = 8, RA = { 60, -6 }, LA = { 150, 8 }, HU = 4 }), "Kit_grin"); face(put(rig("Gran"), -3.1, 8.2, 0, 160, { RA = { 70, -20 }, LA = { 70, -20 } }), "Kemp_happy")
  confetti(9, t + 0.9, -4, 4, 2, 8, 9.6); return lens({ 2.0, -5.0, 5.3 }, { 0.05, 2.4, 4.15 }, 44, 0.18, u, T)
end)
shot("s17 every single one", "tea", "Mum", function(t, u, d, T)                      -- INSERT: the flames go out right to left; Mum's face goes dark with them, the smile a second too long
  local w = clamp((t - 0.02) / 0.66); room(lerp(0.5, 0.48, w), C(lerp(92, 76, w), lerp(62, 70, w), lerp(42, 66, w))); lamp(-1.6, -1.6, 5.2, 0.34, 8, C(210, 190, 170), "Boy lamp"); local n = 0
  cake("forty", "forty", 0, -0.2, 2.02, T, { glow = 1.8 * (1 - w), range = 9, col = C(255, 146, 80), wind = 30, lit = function(i, p) local o = 0.04 + 0.6 * (0.95 - p[1]) / 1.9; if t > o and i % 2 == 0 then n += 1; smoke("a" .. i .. "_", p[1], -0.2 + p[2], 2.02 + p[3] + 0.5, t - o + 0.05, T + i, 4, 0.5) end; return t <= o end })
  chairs(true); away(DIN.Step, true); face(put(rig("Mum"), 1.5, 3.4, 0, 204, { RA = { 34, -18 }, LA = { 34, -18 }, HU = -8, BF = 6 }), t < 0.46 and "Mom_happy" or "Mom_low"); lamp(1.2, 0.4, 5.2, 0.35 * w, 4, C(220, 190, 160), "Face lamp"); face(put(rig("N2"), 5.7, 7.0, 0, 212, { RA = { 60, -16 }, LA = { 60, -16 } }), "Husband_glad")
  return lens({ -2.1, -5.4, 4.5 }, { 0.5, 1.4, 3.7 }, 42, 0.15, u, T)
end)
local function nlamp(x, y, z, b, r, c, n) lamp(x, y, z, b * 0.85, r, c, n) end   -- night: the torch is the light, these only carry it to the face
shot("s18 that night", "night", PJ, function(t, u, d, T)                             -- WIDE: he edges round the door on tiptoe, torch in one hand, plate in the other
  kitchen(T); local a = 2.7 * t; local b = rig(PJ); local y = -10.7 + a; face(step(b, -0.3, y, a, 4, 0.34, { HOP = 0.09 * math.abs(S_(t, 1.6)), BF = 10, HU = 4, HT = 16 * S_(t, 0.8), RA = { 62, -4 }, LA = { 52, 6 } }) or b, "Boy_sneak")
  grip(b, "R", W(lerp(3.4, -0.6, ease(t / d)), -2.4, lerp(0.6, 2.6, u)), 6.5); plate(CF(hand(b, "L") + V(0, 0.1, 0))); nlamp(-0.6, y + 2.6, 4.6, 1.7, 8, C(255, 214, 160), "Boy lamp"); lamp(-2.4, -1.5, 2.6, 0.3, 9, C(120, 150, 190), "Moon lamp"); return lens({ -4.4, 6.6, 3.0 }, { -0.4, -9, 3.5 }, 65, 0.2, u, T)
end)
shot("s19 another slice", "night", PJ, function(t, u, d, T)                          -- FULL: he lifts the glass cover off his own cake: burnt yellow stubs, one slice gone
  local l = lerp(0.62, 1, ease((t + 0.1) / 0.95)); kitchen(T, { cover = false }); local b = rig(PJ); local k = V(lerp(-7.2, -8.9, l), lerp(4.4, 4.5, l), lerp(3.9, 5.5, math.sin(math.pi / 2 * l)))
  put(b, -7.35 + 0.1 * l, 6.5, 0.75, 172, { BF = 4 + 12 * ease((t - 0.45) / 0.3), HU = 2 - 6 * ease((t - 0.5) / 0.4), HT = 6 + 10 * S_(t, 0.7), RA = { 60, 8 }, LA = { 52, -8 } }); tpart("stool", V(2.0, 0.75, 1.3), C(110, 78, 54), at3(-7.35, 6.5, 0.375), Enum.Material.Wood); face(b, "Boy_grin"); reach(b, "R", W(k.X, k.Y, k.Z), 1); settle(b); bit("cover", "ca_cover", KZ, CF(hand(b, "R"):Lerp(W(-7.2, 4.4, 3.88), 1 - ease(l * 3))) * CFrame.Angles(0, 0, rad(14 * l)) * CF(0, -1.88, 0)); plate(CF(hand(b, "L") + V(0, 0.08, 0.2)))
  torch(W(-5.75, 2.9, 2.16), W(-7.0 + 0.5 * S_(t, 1.1) * math.exp(-t), 4.8, 2.7), 3.6, 74); nlamp(-5.8, 2.2, 4.4, 1.7, 8, C(255, 214, 160), "Boy lamp"); return lens({ -5.4, -2.6, 4.4 }, { -7.75, 4.8, 3.55 }, 50, 0.32, u, T)
end)
shot("s20 a second cake", "night", PJ, function(t, u, d, T)                          -- FULL: he swings round after the beam and hops up onto the step: the white box
  kitchen(T); local a = ease((t + 0.38) / 0.75); local b = rig(PJ); local x, y = lerp(-3.0, -0.25, a), lerp(3.3, 2.95, a); local z = 0.7 + 0.5 * ease((a - 0.3) / 0.5) + 0.5 * math.sin(math.pi * clamp((a - 0.3) / 0.7)); put(b, x, y, z, lerp(120, 178, a), stride(b, 3.4 * a, 0.7, 1 - ease((a - 0.75) / 0.25), { RA = { 62, 0 }, LA = { 30, 20 }, HU = -6 * a, BF = 6 })); face(b, "Boy_puzzled")
  grip(b, "R", W(lerp(-4.4, 0.2, ease(t / 0.45)), -0.6, lerp(1.2, 3.2, a)), 5.5); nlamp(x + 0.9, y - 2.6, z + 4.0, 1.0, 6, C(255, 214, 160), "Boy lamp"); nlamp(1.6, -3.2, 4.4, 0.9 * ease((t - 0.25) / 0.2), 6, C(255, 224, 180), "Box lamp")
  return lens({ 6.9, -10.2, 5.4 }, { -1.3, 1.5, 3.4 }, 68, 0.15, u, T)
end)
shot("s21 mums", "night", PJ, function(t, u, d, T)                                   -- MEDIUM: one arm sweeps the ribbon off; he leans over the top to read the label
  local g = ease((t + 0.04) / 0.5); local fall = math.max(0, t - 0.4); kitchen(T, { box = { bow = CF(-2.6 * g, 0.25 * math.sin(math.pi * g) - 9 * fall * fall, 0.3 * g) * CFrame.Angles(0, 0, rad(38 * g + 60 * fall)) } }); local b = rig(PJ); local le = ease((t - 0.42) / 0.4)
  put(b, 0.12, 2.75, 1.2, 180, { BF = 5 + 11 * le, HU = 6 - 9 * le, HT = -10 * (1 - le) + 12 * le * S_(t, 1.1), RA = { 78 - 40 * le, lerp(-22, 34, g) }, LA = { 62, 14 }, BS = -5 * g * (1 - le) }); reach(b, "R", W(-2.6 * g, -0.1, 4.5), 1 - ease((t - 0.4) / 0.25)); face(b, t < 0.75 and "Boy_puzzled" or "Boy_try")
  grip(b, "L", W(0.2 + 0.1 * S_(t, 3), -0.9, 3.0), 3.4, 70); nlamp(0.3, -3.6, 4.3, 1.15, 7, C(255, 222, 176), "Box lamp"); nlamp(0.8, 0.2, 5.7, 0.7, 4.5, C(255, 214, 160), "Boy lamp"); return lens({ 0.72, -8.64, 5.28 }, { 0.05, 1, 3.75 }, 44, 0.28, u, T)
end)
shot("s22 tomorrow", "night", PJ, function(t, u, d, T)                               -- MEDIUM: a look up at the ceiling, where she sleeps; then down over the lid
  kitchen(T, { box = { nobow = true } }); local dn = ease((t - 0.72) / 0.36); local b = rig(PJ); put(b, 0.05, 2.75, 1.2, 176, { BF = lerp(-6, 16, dn), HU = lerp(22, -2, dn), HT = lerp(12, -4, dn) + 9 * dn * S_(t, 1.2), RA = { lerp(20, 58, dn), lerp(4, 6, dn) }, LA = { lerp(56, 58, dn), 6 } }); face(b, t < 0.6 and "Boy_unsure" or "Boy_sneak")
  local la = KIT.Lamp; la:PivotTo(home(la) * CFrame.Angles(0, 0, rad(4 * S_(t, 0.7)))); settle(b); local pd = ease((t - 0.74) / 0.34); torch(hand(b, "L"):Lerp(W(2.15, -1.25, 2.14), pd), W(lerp(1.0, 0.7, dn), lerp(2.2, -0.8, dn), lerp(9, 2.6, dn)):Lerp(W(-0.4, -0.3, 3.1), pd), 3.4, lerp(70, 80, pd)); P["Tray torch eye"].SpotLight.Shadows = false   -- set down in one move: the light never jumps
  nlamp(1.6, -1.2, 5.6, 0.95, 6.5, C(255, 214, 160), "Boy lamp"); return lens({ -3.22, -8.16, 4.65 }, { 0.5, 1.2, 3.75 }, 51, 0.24, u, T)
end)
shot("s23 the icing was full", "night", PJ, function(t, u, d, T)                     -- FULL: the box lifts straight off: a cake with something wrong with it
  local up, off = ease((t + 0.14) / 0.4), ease((t - 0.16) / 0.52); local bx = V(-3.3 * off, 1.9 * up - 1.6 * ease((t - 0.4) / 0.35), 0); kitchen(T, { box = { nobow = true, lift = CF(bx) * CFrame.Angles(0, 0, rad(12 * off)) } }); hers("hersnight", 0, 0, 2.02, T, { out = true, glow = 0, sink = true }); tissue(at3(0, 0, TOP) * CFrame.Angles(0, 0.3, rad(5 * S_(t, 1.6))))
  local b = rig(PJ); put(b, -0.35 * off * (1 - ease((t - 0.6) / 0.3)), 2.75, 1.2, 180 + 28 * off * (1 - ease((t - 0.6) / 0.3)), { BF = 6 + 10 * ease((t - 0.6) / 0.3), HU = -4, HT = -8 * off * (1 - ease((t - 0.55) / 0.25)), RA = { lerp(lerp(84, 118, up), 40, ease((t - 0.45) / 0.3)), 12 }, LA = { lerp(lerp(84, 112, up), 44, ease((t - 0.3) / 0.25)), 12 } }); face(b, t < 0.5 and "Boy_sneak" or t < 0.8 and "Boy_puzzled" or "Boy_worry")
  torch(W(2.2, -1.25, 2.14), W(-0.2, 0.1, 2.9), 4.0, 74); nlamp(1.7, -1.6, 5.4, 1.0, 7, C(255, 214, 160), "Boy lamp"); return lens({ 2.9, -5.6, 4.9 }, { 0, 1.3, 3.6 }, 45, 0.14, u, T)
end)
shot("s24 little holes", "night", PJ, function(t, u, d, T)                           -- INSERT: the light goes round ring after ring of small empty holes
  kitchen(T, { box = false }); away(KIT.ca_step, true); hers("hersnight", 0, 0, 2.02, T, { out = true, glow = 0, sink = true }); tissue(at3(0, 0, TOP) * CFrame.Angles(0, 0.3, 0)); local s = key(t, { 0, -1, 0.62, 0.55, 1.47, 1 }); local b = rig(PJ)
  put(b, 0.75, 2.6, 0.55, 186, { BF = 20, HU = 4, HT = -18 * s, RA = { 80, 0 }, LA = { 30, 12 } }); face(b, "Boy_puzzled"); reach(b, "R", W(lerp(-1.95, -1.75, clamp(s)), 0.0, 3.75), 1); grip(b, "R", W(0.1 + 0.7 * s, 0.35, 2.5), 2.4, 60); ray(0.62 * s, -0.55); nlamp(1.9 * s, -1.9, 3.5, 1.2, 4.2, C(255, 214, 160), "Box lamp"); nlamp(1.2, 0.2, 4.6, 0.4, 3.5, C(255, 214, 160), "Boy lamp")
  return lens({ -0.66, -5.74, 4.71 }, { 0.1, 0.1, 3 }, 40, 0.32, u, T)
end)
shot("s25 counted twice", "night", PJ, function(t, u, d, T)                          -- MEDIUM: he counts right round one way; a jump on 'twice'; faster back the other way
  kitchen(T, { box = false }); hers("hersnight", 0, 0, 2.02, T, { out = true, glow = 0, sink = true }); tissue(at3(0, 0, TOP)); local x = t < 0.552 and key(t, { 0, -0.5, 0.5, 0.75 }) or key(t, { 0.552, 0.8, 1.0, -0.5, 1.47, -0.25 }); local b = rig(PJ)
  put(b, 0.75 * x, 2.6, 1.05, 186, { BF = 13, HU = 14, BS = -11 * x, HT = 20 * x, RA = { 66, -6 + 6 * x }, LA = { 40, 10 } }); face(b, math.floor(t * 8) % 2 == 0 and "Boy_puzzled" or "Boy_count_b"); reach(b, "L", W(1.15 * x + 0.1, 0.95, TOP - 0.05 + 0.08 * math.abs(S_(t, 3))), 1); grip(b, "R", W(1.0 * x + 0.2, 0.55, 2.6), 3.0, 60); ray(0.75 * x, -0.4); nlamp(1.5 * x, -2.1, 4.0, 1.0, 5, C(255, 214, 160), "Box lamp"); nlamp(0.75 * x + 0.5, -0.6, 5.2, 0.7, 5, C(255, 214, 160), "Boy lamp")
  return lens({ -2.7, -4.0, 6.9 }, { -0.2, 1.0, 3.35 }, 53, 0.12, u, T)
end)
shot("s26 forty-one", "night", PJ, function(t, u, d, T)                              -- CLOSE from the side: he rocks back; his own cake, full of yellow stubs, comes out behind his head
  kitchen(T, { cover = false, box = false }); bit("cover", "ca_cover", KZ, at3(-9.6, 1.0, 0)); away(KIT.Apron, true); local a = ease(t / 0.42); local b = rig(PJ); put(b, 0.1, 2.5 + 0.35 * a + 0.14 * ease((t - 0.4) / 0.7), 1.05, 122, { BF = lerp(16, -9, a), HU = lerp(-10, 4, a), HT = 6 - 26 * ease((t - 0.62) / 0.3), RA = { 8 - 40 * a, 2 }, LA = { 8 + 34 * a, 2 } }); face(b, t < 0.36 and "Boy_count_b" or "Boy_shock")
  nlamp(-5.4, 2.4, 4.6, 3.2, 6, C(255, 214, 150), "Box lamp"); nlamp(2.4, 1.1, 4.2 + 0.05 * S_(t, 6), 1.05, 5, C(255, 214, 160), "Boy lamp"); return lens({ 5.78, -0.77, 5.35 }, { 0, 2.54, 4.3 }, 41, 0.26, u, T)
end)
shot("s27 in the middle", "night", PJ, function(t, u, d, T)                          -- INSERT: his arm, low, takes the twist of tissue off the top: something thin and blue
  local up, side = ease((t - 0.36) / 0.34), ease((t - 0.62) / 0.36); local b = rig(PJ)   -- straight up until the hem is clear of the wick, only then aside; the tissue hangs from the hand
  local function pose(w, n, m) put(b, -0.75, 2.05, 0.7 + 0.25 * n, 172, { BF = 12 - 8 * n, HU = 2 + 4 * n, HT = -10, RA = { 24, 6 }, LA = { 60, 0 } }); reach(b, "L", W(lerp(1.5, 0.28, w) + 1.9 * m, 0.2, TOP + 0.7 + 1.35 * n - 0.5 * m), 1); settle(b); return hand(b, "L") end
  local h0 = pose(1, 0, 0); local mv = pose(ease(t / 0.34), up, side) - h0; if t < 0.36 then mv = V(0, 0, 0) end; mv = V(mv.X, mv.Y, 0) * 0.85; local cf = at3(0, 0, TOP) + mv
  kitchen(T, { box = false }); hers("hersnight", 0, 0, 2.02, T, { out = true, glow = 0, sink = t < 0.36 }); if t >= 0.36 then local st = CAKE.hersnight.sticks[1][2]; st:PivotTo(st:GetPivot() - V(0, math.max(0, 0.26 - mv.Y), 0)) end; face(b, t < 0.62 and "Boy_puzzled" or "Boy_still"); tissue(cf * CFrame.Angles(0, 0, rad(-10 * side)))
  lamp(0.8, -2.0, 4.2, 1.0, 5, C(255, 220, 172), "Box lamp"); lamp(-0.4, 0.2, 4.6, 0.4, 3.5, C(255, 214, 160), "Boy lamp"); return lens({ 0.35, -4.3, 4.3 }, { 0, 0.2, 3.2 }, 37, 0.2, u, T, 1.5 * u)
end)
shot("s28 one candle mine", "night", PJ, function(t, u, d, T)                        -- CLOSE, framed as s2: the BLUE candle up the middle of his face. On "Mine": Mum, last night, moves it there. Back to him
  if t >= 1.238 and t < 2.0 then local q = t - 1.238; AMB = C(112, 92, 72); lamp(0, 1.0, 7.4, 0.9, 13, C(255, 206, 150)); lamp(0.4, -3.0, 5.2, 0.42, 8, C(255, 214, 164), "Boy lamp"); WHO = "Mum"; local dn = ease(q / 0.34)
    cake("yell", "forty", -1.3, -0.1, 2.02, T, { k = 0.8, glow = 0, out = true }); hers("hersflash", 1.3, -0.1, 2.02, T, { k = 0.8, glow = 0, out = true, lit = nil }); away(KIT.ca_step, true); local m = rig("Mum"); put(m, 0.3, 3.0, 0, 176, { BF = 11, HU = -11, HT = 12, RA = { 34, -10 }, LA = { 70, 0 } }); face(m, "Mom_soft"); reach(m, "L", W(1.07, 0.3 + 0.5 * ease((q - 0.45) / 0.25), 3.4 + 0.55 * (1 - dn) + 0.5 * ease((q - 0.45) / 0.25)), 1)
    local c = CAKE.hersflash; if dn < 1 then c.sticks[1][2]:PivotTo(at3(1.3, -0.1, 2.02 + 0.93 + 0.55 * (1 - dn))) end; return lens({ 0.9, -6.8, 5.2 }, { 0.5, 1.2, 3.5 }, 48, 0.12, q / 0.76, T) end
  kitchen(T, { box = false }); away(KIT.ca_step, true); hers("hersnight", 0, -0.2, 2.02, T, { out = true, glow = 0 }); local a = ease((t + 0.1) / 0.5); local late = t >= 2.0; local dim = ease((t - 0.9) / 1.2); local b = rig(PJ)
  put(b, lerp(0.6, 0, a), 3.0, lerp(0.7, 0.42, a), 180, { BF = 9 - 1 * a, HU = 9, HT = lerp(-12, 0, a), RA = { 24 * (1 - dim), 8 }, LA = { lerp(75, 20, late and 1 or a), 8 } }); face(b, "Boy_still"); nlamp(0.9, -2.4, 4.9, 1.15 - 0.35 * dim, 5.5, C(255, 216, 166), "Boy lamp"); nlamp(-1.6, 0.9, 3.6, 0.5, 4, C(255, 206, 150), "Box lamp")
  return lens({ 0, -5.0, 4.5 }, { 0, 1.6, 3.85 }, 39, 0.36, u, T)
end)
local function sun() DIM = 0.3; local q = box("Sun lamp", Vector3.one * 0.2, C(255, 255, 255)); q.Transparency = 1; q.CFrame = CFrame.lookAt(W(7.5, -13, 10.6), W(-1.2, 4, 2.4)); local l = q:FindFirstChildOfClass("SpotLight") or Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Angle = 88; l.Range = 46; l.Brightness = 1.7; l.Color = C(255, 236, 200); l.Shadows = true; l.Parent = q
  local v = box("Window lamp", Vector3.one * 0.2, C(255, 255, 255)); v.Transparency = 1; v.CFrame = CFrame.lookAt(W(-3.6, 10.6, 6.8), W(-1.6, 3, 0)); local m = v:FindFirstChildOfClass("SpotLight") or Instance.new("SpotLight"); m.Face = Enum.NormalId.Front; m.Angle = 80; m.Range = 20; m.Brightness = 0.8; m.Color = C(255, 244, 214); m.Shadows = false; m.Parent = v end   -- low morning sun from the open side, and the window's own light
local function day(T, o) o = o or {}; sun(); if not o.notable then away(DIN.Table, false, o.south) end; away(DIN.Step, not o.step); hers("hersday", o.x or 0, o.y or -0.2, 2.02, T, with({ k = 0.95, glow = 0.7, range = 5 }, o.c or {})); local f = CAKE.hersday.sticks[1][3]; if not f:GetAttribute("Day") then f:SetAttribute("Day", true); for _, q in f:GetDescendants() do if q:IsA("BasePart") then q.Color = q.Color:Lerp(C(255, 112, 16), 0.6) end end end end
local GOWN = "BoyGown"
shot("s29 in the morning", "morning", "Mum", function(t, u, d, T)                    -- WIDE, framed as s1: the friends pull Mum in by both hands to where the boy stood; one blue flame
  day(T, { south = 2.5, y = -2.7, c = { wind = 14 * S_(t, 1.3) } }); local a = ease((t + 0.12) / 0.74); local y = lerp(6.4, 2.7, a); local m = rig("Mum"); put(m, 0, y, 0, 180, stride(m, 3.7 * a, 0.55, 1 - ease((a - 0.8) / 0.2), { RA = { 16, 20 }, LA = { 16, 20 }, BF = -5 * (1 - a), HU = 2 })); face(m, "Mom_happy_talk_2"); local gd = ease((t - 0.7) / 0.2)
  for q, n in { [-1] = "F1", [1] = "F2" } do local f = rig(n); put(f, q * 2.45, y - 0.35, 0, 180 + q * 8, stride(f, 3.7 * a, 0.6, 1 - ease((a - 0.8) / 0.2), { RA = { q < 0 and 20 or 40, 10 }, LA = { q < 0 and 40 or 20, 10 }, HT = q * 24 })); settle(m); reach(f, q < 0 and "L" or "R", hand(m, q < 0 and "R" or "L"), 1 - gd); face(f, n == "F1" and (gd < 0.5 and "Pal_grin" or "Pal_worry") or (gd < 0.5 and "Kit_grin" or "Kit_worry")) end
  face(put(rig("Gran"), 3.5, 6.9, 0, 202, { RA = { 60 + 14 * S_(t, 3), -20 }, LA = { 60 - 14 * S_(t, 3), -20 } }), gd < 0.5 and "Kemp_happy" or "Kemp_sad"); face(put(rig("N2"), -3.3, 7.8, 0, 160, { RA = { 60, -16 }, LA = { 60, -16 } }), gd < 0.5 and "Husband_glad" or "Husband_sad"); face(put(rig("Baker"), -1.7, 9.2, 0, 174, { RA = { 26, -14 }, LA = { 26, -14 } }), "Baker_no")
  face(put(rig(GOWN), -4.5, 4.3, 0, 148, { RA = { 6, 4 }, LA = { 6, 4 }, HU = -8 }), "Boy_lost"); return lens({ 0.15, -12.8, 5.4 }, { 0.05, 1.6, 4.0 }, 66, 0.12, u, T)
end)
shot("s30 all sang", "morning", "Gran", function(t, u, d, T)                         -- FULL along the row: everyone sings with wet eyes; the boy, nearest, does not
  day(T, { south = -2.0, x = -0.4, y = 3.3, c = { wind = 10 * S_(t, 0.9) } }); chairs(true); local sw = 8 * S_(t, 0.8); face(put(rig("Mum"), 1.2, 6.4, 0, 250, { RA = { 6, 2 }, LA = { 6, 2 } }), "Mom_happy"); local function sing(n, x, y, fc, f, ph, o) face(put(rig(n), x, y, 0, fc, with({ BS = sw, HU = 8 + 5 * S_(t, 1.3, ph), RA = { 34, -20 }, LA = { 34, -20 } }, o or {})), f) end
  sing("Baker", -5.2, 2.0, 82, "Baker_sing", 0, { RA = { 28, -14 }, LA = { 28, -14 } }); sing("Gran", -4.7, 4.3, 92, "Kemp_sing", 0.3, { RA = { 40, 14 }, LA = { 40, -18 } }); sing("N2", -6.8, 5.6, 98, "Husband_sing", 0.6); sing("F1", -3.0, 5.7, 110, "Pal_sing", 0.2); sing("F2", -6.0, -0.9, 78, "Kit_sing", 0.5)
  face(put(rig(GOWN), -3.3, 1.75, 0, 84, { HU = 2, RA = { 4, 2 }, LA = { 4, 2 } }), "Boy_worry"); return lens({ 5, 2.55, 5.9 }, { -4.2, 2.9, 3.3 }, 55, 0.26, u, T)
end)
shot("s31 her wish", "morning", "Mum", function(t, u, d, T)                          -- MEDIUM: eyes shut, she leans over the table and blows out the blue candle
  local bl = t > 0.42; day(T, { c = { wind = t > 0.28 and 60 or 0, out = bl, glow = bl and 0 or 0.8 } }); local le = ease((t + 0.1) / 0.42); face(put(rig("Mum"), 0.45, 3.4, 0, 188, { BF = lerp(6, 21, le), HU = 6, RA = { 36, 4 }, LA = { 36, 4 } }), "Mom_wish"); if bl then smoke("w", 0, -0.2, 2.02 + 1.1 + 0.55, t - 0.42, T, 7) end
  face(put(rig(GOWN), -1.95, 4.3, 0, 166, { HU = -4, RA = { 4, 2 }, LA = { 4, 2 } }), "Boy_lost"); face(put(rig("Gran"), 3.0, 8.0, 0, 200, { RA = { 40, -24 }, LA = { 40, -24 }, HT = -8 }), "Kemp_sad"); face(put(rig("F2"), 2.7, 5.4, 0, 206, { RA = { 30, -14 }, LA = { 30, -14 } }), "Kit_worry")
  return lens({ -1.0, -6.0, 5.0 }, { -0.42, 1.9, 3.7 }, 51, 0.16, u, T)
end)
shot("s32 looked straight", "morning", "Mum", function(t, u, d, T)                   -- CLOSE: her head comes up out of the smoke; her eyes open on us
  day(T, { y = -0.6, c = { out = true, glow = 0 } }); local a = ease((t + 0.06) / 0.42); face(put(rig("Mum"), 0, 3.1, 0, 180, { BF = lerp(20, 4, a), HU = lerp(-6, 3, a), HT = -9 * ease((t - 0.45) / 0.5), RA = { 30, 2 }, LA = { 30, 2 } }), t < 0.3 and "Mom_wish" or "Mom_soft")
  face(put(rig("Gran"), -2.7, 8.4, 0, 164, { RA = { 62 + 14 * S_(t, 3), -20 }, LA = { 62 - 14 * S_(t, 3), -20 } }), "Kemp_happy"); face(put(rig("N2"), 2.6, 8.8, 0, 196, { RA = { 62 - 14 * S_(t, 3), -20 }, LA = { 62 + 14 * S_(t, 3), -20 } }), "Husband_glad"); return lens({ 0.41, -3.94, 4.82 }, { 0, 2.9, 4.35 }, 37, 0.26, u, T)
end)
shot("s33 at me", "morning", GOWN, function(t, u, d, T)                              -- MEDIUM: he steps back and shoves one hand behind him; everyone else claps
  sun(); away(DIN.Table, true); away(DIN.Step, true); chairs(true); local a = ease(t / 0.4); local b = rig(GOWN); put(b, 0, 4.2 + 1.1 * a, 0, 180 + 32 * a, stride(b, -1.1 * a, 0.6, a < 1 and a > 0 and 1 or 0, { LA = { lerp(40, -52, ease((t - 0.12) / 0.4)), lerp(4, -26, ease((t - 0.12) / 0.4)) }, RA = { 8, 4 }, HU = 10, HT = 28 * a, BF = 0 })); settle(b); if t < 0.47 then bit("stub", "ca_stub", 1.5, CF(hand(b, "L")) * CF(0, 0.05, 0.55)) end; face(b, t < 0.42 and "Boy_shock" or "Boy_lost")
  local function clap(n, x, y, fc, f, ph) face(put(rig(n), x, y, 0, fc, { RA = { 62, -14 - 9 * S_(t, 3.4, ph) }, LA = { 62, -14 - 9 * S_(t, 3.4, ph) }, HU = 2 }), f) end; clap("F1", -1.95, 5.2, 120, "Pal_grin", 0); clap("F2", 1.95, 6.0, 236, "Kit_grin", 0.3); clap("Gran", -2.6, 8.6, 150, "Kemp_happy", 0.5); clap("N2", 5.6, 9.0, 206, "Husband_glad", 0.2)
  return lens({ 0.7, -1.7, 4.0 }, { 0, 4.9, 3.3 }, 44, 0.16, u, T)
end)
shot("s34 nobodys ever", "morning", GOWN, function(t, u, d, T)                       -- FULL: Mum hugs Gran; behind her back he leans over her cake with something small and yellow
  day(T, { c = { out = true, glow = 0 } }); chairs(true); local le = ease((t + 0.08) / 0.46); local b = rig(GOWN); put(b, -1.3, 2.45, 0.75, 150, { BF = lerp(2, 20, le), HU = 0, HT = lerp(-30, 0, ease(t / 0.3)), RA = { 6, 6 }, LA = { 60, 0 } }); tpart("stool", V(2.0, 0.75, 1.3), C(110, 78, 54), at3(-1.3, 2.45, 0.375), Enum.Material.Wood); face(b, "Boy_worry")
  local tg = V(lerp(-0.5, 0.0, le), lerp(1.2, 0.45, le), lerp(4.8, 4.0, le)); reach(b, "L", W(tg.X, tg.Y, tg.Z), 1); settle(b); bit("stub", "ca_stub", 1.5, CF(hand(b, "L")) * CF(0, -0.42, 0.12)); local r = 4 * S_(t, 0.9)
  face(put(rig("Gran"), 3.5, 7.4, 0, 222, { RA = { 74, -10 }, LA = { 74, -10 }, BS = r, HT = 12 }), "Kemp_happy"); put(rig("Mum"), 2.2, 6.4, 0, 48, { RA = { 70, -8 }, LA = { 70, -8 }, BS = -r }); face(rig("Mum"), "Mom_happy"); face(put(rig("N2"), -3.0, 8.6, 0, 130, { RA = { 62 + 10 * S_(t, 3), -20 }, LA = { 62 - 10 * S_(t, 3), -20 } }), "Husband_glad")
  return lens({ -2.5, -6.9, 5.3 }, { -0.15, 2.4, 3.7 }, 47, 0.14, u, T)
end)
shot("s35 told me how to", "morning", GOWN, function(t, u, d, T)                     -- INSERT: the burnt yellow stub stands in a hole, leans, and falls down the near side
  day(T, { c = { out = true, glow = 0 } }); local fall = ease((t - 0.36) / 0.2); local rl = clamp((t - 0.52) / 0.3); rl = rl * rl; local s0 = V(-0.34, -0.72, 2.02 + 0.98); local s1 = V(-0.92, -1.35, 2.02 + 0.3); local p = s0:Lerp(s1, rl); p = V(p.X, p.Y, p.Z + 0.18 * math.sin(math.pi * rl) + 0.06 * fall)
  bit("stub", "ca_stub", 1.5, at3(p.X, p.Y, p.Z) * CFrame.Angles(rad(96 * fall + 150 * rl), 0, rad(-6 * S_(t, 3) * (1 - fall)))); local b = rig(GOWN); put(b, 0.1, 2.5, 0.55, 182, { BF = 17, HU = 4, HT = 6, RA = { 60, 0 }, LA = { 20, 8 } }); face(b, t < 0.5 and "Boy_try" or "Boy_worry"); reach(b, "R", W(lerp(-0.42, -2.6, ease(t / 0.45)), lerp(0.35, 1.6, ease(t / 0.45)), 3.75 - 1.6 * ease((t - 0.15) / 0.3)), 1)
  face(put(rig("Gran"), 2.6, 7.6, 0, 200, { RA = { 90, 10 }, LA = { 90, 10 }, BS = 8 * S_(t, 1.2) }), "Kemp_happy"); return lens({ -0.75, -5.2, 4.4 }, { -0.28, 0.1, 3.05 }, 39, 0.14, u, T)
end)
shot("s36 give them back", "morning", GOWN, function(t, u, d, T)                     -- WIDE, then closing in on him: a white paper bag of stubs against his chest; Mum holds out a hand; he does not take it
  day(T, { y = -1.4, south = 1.2, c = { out = true, glow = 0 } }); chairs(true); bit("stub", "ca_stub", 1.5, at3(-0.92, -2.55, 2.32) * CFrame.Angles(rad(246), 0, 0)); local a = ease((t - 0.05) / 0.45); local b = rig(GOWN); tpart("stool", V(2.0, 0.75, 1.3), C(110, 78, 54), at3(-0.85, 2.4, 0.375), Enum.Material.Wood)
  put(b, -0.85, 2.4, 0.75, 180, { BF = 6 - 5 * a, HU = lerp(-22, 4, a), RA = { 38, -22 }, LA = { 38, -22 } }); settle(b); face(b, "Boy_lost"); local h = (hand(b, "R") + hand(b, "L")) / 2; local bg = CF(h + V(0, -0.7, 0.1)); for _, q in bit("bag", "ca_bag", 1.5, bg):GetDescendants() do if q:IsA("BasePart") and q.Name:find("^body") and not q.Name:find("yell") and not q.Name:find("wax") then q.Color = C(236, 232, 220) end end; for k = 0, 8 do bit("top" .. k, "ca_stub", 1.5, bg * CF(-0.36 + 0.18 * (k % 5) + (k > 4 and 0.09 or 0), 1.12 + 0.07 * (k * 3 % 4), k > 4 and 0.12 or -0.1) * CFrame.Angles(rad(12 * math.sin(k * 5)), k, rad(14 * math.sin(k * 3)))) end; local da = 15 * S_(t, 1.3); local r = ease((t - 0.45) / 0.45)
  local m = rig("Mum"); face(put(m, 1.55, 4.7, 0, lerp(112, 212, r), { BS = da * (1 - r), RA = { lerp(80, 14, r), lerp(10, 4, r) }, LA = { lerp(80, 14, r), 4 }, HT = 14 * r }), "Mom_happy"); face(put(rig("Gran"), 5.0, 5.4, 0, 262, { BS = -da, RA = { 84, 10 }, LA = { 84, 10 } }), "Kemp_happy")
  face(put(rig("F1"), -3.3, 6.2, 0.7 * math.abs(S_(t, 1.2)), 150, { RA = { 130 + 20 * S_(t, 2), 8 }, LA = { 60, 8 } }), "Pal_grin"); face(put(rig("F2"), -4.5, 7.6, 0.7 * math.abs(S_(t, 1.2, 0.3)), 140, { RA = { 60, 8 }, LA = { 130 - 20 * S_(t, 2), 8 } }), "Kit_grin"); face(put(rig("N2"), 0.0, 9.6, 0, 180, { RA = { 12 + 6 * S_(t, 3), 4 }, LA = { 12 - 6 * S_(t, 3), 4 } }), "Husband_glad")
  local p = 0.86 * ease((t + 0.1) / 1.7) + 0.14 * u; return lens({ lerp(0.1, 0.2, p), lerp(-12.2, -4.4, p), lerp(5.6, 5.0, p) }, { lerp(0, -0.2, p), 2.2, lerp(3.8, 4.0, p) }, lerp(66, 54, p), 0, u, T)
end)

-- the same dining room by day: pale sky, lamps off, banner down, the front chain half fallen, balloons and his crown on the floor
local function morning(on)
  local function set(d, col, cf, tr, mat) if not d:GetAttribute("TeaC") then d:SetAttribute("TeaC", d.Color); d:SetAttribute("TeaF", d.CFrame); d:SetAttribute("TeaT", d.Transparency); d:SetAttribute("TeaM", d.Material.Name) end
    d.Color = on and col or d:GetAttribute("TeaC"); d.CFrame = on and cf or d:GetAttribute("TeaF"); d.Transparency = on and tr or d:GetAttribute("TeaT"); d.Material = on and mat or Enum.Material[d:GetAttribute("TeaM")] end
  local nb = 0; local w0 = V(100, 0, 0); for _, d in DIN:GetDescendants() do if d:IsA("BasePart") then local n, p = d.Name, d:GetAttribute("TeaF") or d.CFrame; local c0 = d:GetAttribute("TeaC") or d.Color; local h = p.Position
    if n == "Sky" then set(d, C(226, 232, 214), p, 0) elseif n == "Sky low" then set(d, C(250, 238, 204), p, 0.2) elseif n == "House" or n == "Roof" then set(d, c0:Lerp(C(236, 214, 184), 0.55), p, 0) elseif n == "Lit" then set(d, C(150, 160, 150), p, 0) elseif n == "Bulb" or n == "Lamp shade" then set(d, C(236, 226, 204), p, 0, Enum.Material.SmoothPlastic)
    elseif n == "Banner" or n == "Banner edge" or n == "String" then set(d, c0, p * CF(0, -200, 0), 0) elseif n == "Link" and h.Z > -6 and h.X < 100 then local v = (h.X - 88) / 12; set(d, c0, CF(88.4 + 2.2 * v, 11.0 - 9.6 * v, -5.6 - 0.8 * v) * p.Rotation, 0)
    elseif n == "Balloon" then nb += 1; if nb % 2 == 1 then set(d, c0, CF(100 + ({ -5.6, 0, 4.6, 0, 7.4 })[nb], 0.62, -({ 7.8, 0, 8.6, 0, 6.6 })[nb]), 0) end elseif n == "Balloon string" then set(d, c0, p, nb % 2 == 1 and 1 or 0) end end end
end
---------------------------------------------------------------- driver (recorder: count / frame / tile / finish)
local M = {}
function M.count() return math.floor(CUTS[#S + 1] * FPS + 0.5) end
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. string.format("%d", math.ceil(s.t0 * FPS - 1e-4) + 0) end; return table.concat(o, "\n") end
M.total, M.ACTORS, M.PROPS = M.count(), A, P
local loaded, hold, mooded = false, nil, nil
local function preload()
  local list = {}; local q = Instance.new("Part"); q.Name = "FacePre"; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.Size = Vector3.one; q.Transparency = 1; q.CFrame = CF(0, -950, 0); q.Parent = P
  for _, id in FACES do local d = Instance.new("Decal"); d.Texture = id; d.Parent = q; list[#list + 1] = d end
  local bad = 0; game:GetService("ContentProvider"):PreloadAsync(list, function(_, st) if st ~= Enum.AssetFetchStatus.Success then bad += 1 end end); if bad > 0 then warn("Candles: " .. bad .. " faces not loaded") end task.wait(0.5)
end
local function look(cf, fov) M.held = { cf, fov }; cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov
  if not hold then if _G.CAHold then _G.CAHold:Disconnect() end; hold = game:GetService("RunService").RenderStepped:Connect(function() cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = M.held[1]; cam.FieldOfView = M.held[2] end); _G.CAHold = hold end end
function M.frame(i)
  if not loaded then preload(); loaded = true end
  local T = i / FPS; local s = S[1]; for _, q in S do if math.ceil(q.t0 * FPS - 1e-4) <= i then s = q end end
  local t = math.max(0, T - s.t0); table.clear(used); OX = s.set == "street" and 300 or s.set == "night" and 0 or 100; if s.set ~= mooded then Moods.apply(s.set); morning(s.set == "morning"); mooded = s.set end
  for id, c in CAKE do if id ~= "cap" then c.used = false else c:PivotTo(CF(0, -300, 0)) end end; for _, q in P:GetChildren() do if q:IsA("BasePart") and ((q.Name:find("^Tray") or q.Name:find("^Icing")) or q.Name:find("^Sling") or q.Name == "Card" or q.Name:find(" lamp$")) then q.CFrame = CF(0, -300, 0) end end
  away(DIN.Table, false); away(DIN.Step, false); chairs(false); away(DIN.Kitchen.ca_box, false); doors(0); bow(true)
  if SHOT ~= s or M.last ~= i - 1 then SHOT = s; table.clear(SEEN) end; M.last = i; NEWFACE = false; DIM, AMB, WHO = 1, nil, nil; for _, b in BITS do b.used = false end; if KB then KB.used = false end; away(KIT.ca_step, false); local cf, vf = s.fn(t, t / s.d, s.d, T); if s.set ~= "street" then roomlight(s.set) end
  for id, c in CAKE do if id ~= "cap" then local on = c.used; if c.on ~= on then c.on = on; c.root.Parent = on and P or nil end end end
  for _, b in BITS do if not b.used then b.m:PivotTo(CF(0, -300, 0)) end end; if KB and not KB.used then for d in KB.off do d.CFrame = CF(0, -300, 0) end end
  for n, q in RIG do if used[n] then settle(q); if q.away then q.away = nil; q.r.Parent = A end elseif not q.away then q.away = true; q.r.Parent = nil end end
  local cap = RIG.Baker and RIG.Baker.r:FindFirstChild("Wear ca_cap"); if cap then local off = s.set ~= "street"; for _, d in cap:GetDescendants() do if d:IsA("BasePart") then d.Transparency = off and 1 or 0 end end end   -- indoors his cap is off his head
  local crown = RIG.Boy and RIG.Boy.r:FindFirstChild("Wear Head"); if crown then crown.Parent = RIG.Boy.r end
  local f = box("Fill", Vector3.one * 0.2, C(255, 255, 255)); f.Transparency = 1; local l = f:FindFirstChildOfClass("PointLight"); if not l then l = Instance.new("PointLight"); l.Color = C(255, 244, 230); l.Range = 13; l.Shadows = false; l.Parent = f end; l.Brightness = ({ street = 0.3, night = 0.2, morning = 0.3 })[s.set] or 0.42 * math.min(1, DIM + 0.15)
  local h = RIG[WHO or s.who].r.Head.Position; f.Position = h + (cf.Position - h).Unit * math.min(4, (cf.Position - h).Magnitude * 0.7) + V(0, 1.2, 0)
  look(cf * CFrame.Angles(0, 0, rad(90)), math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))); M.view = { cf = cf, vfov = vf }
  if NEWFACE and os.clock() - (M.at or 0) > 0.12 then task.wait(3.2) end; M.at = os.clock()   -- a swapped face stays grey until Studio has drawn it (up to 4 s). Checks that run frames back to back skip the wait
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.set) .. (NEWFACE and " newface" or "")
end
function M.tile(p, fov)   -- look away first: the soft shading of the last tilt stays on the next one for seconds and smudges the walls
  local rs = game:GetService("RunService").RenderStepped; look(M.view.cf * CFrame.Angles(rad(p + 85), 0, 0), fov); for _ = 1, 4 do rs:Wait() end
  look(M.view.cf * CFrame.Angles(rad(p), 0, 0), fov); for _ = 1, 4 do rs:Wait() end; return string.format("%.4f", M.view.vfov) end
function M.finish()
  DIM, AMB = 1, nil; roomlight("tea"); morning(false)
  if hold then hold:Disconnect(); hold = nil end; cam.CameraType = Enum.CameraType.Fixed; for m, h in HOME do m:PivotTo(h) end; bow(true)
  for _, c in CAKE do if typeof(c) == "Instance" then c:Destroy() else c.root:Destroy() end end; table.clear(CAKE); P:ClearAllChildren(); table.clear(BITS); KB = nil; for _, q in RIG do q.r:Destroy() end; table.clear(RIG)
end
return M
