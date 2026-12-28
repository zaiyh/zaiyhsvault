-- Candles first scene: shots s1-s14 (shots.md), 30 fps. Built by studio/mkshots.py from shots_body.lua: change that, never this file.
-- Layout axes: x east, y north, z up; OX = the set's own origin (dining 100, street 300).
assert(workspace:GetAttribute("Candles"), "not Candles' own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CA_Cast; local PROPS = SS.CA_Props; local Moods = require(SS.CAMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local DIN, STR = workspace.SET_DINING, workspace.SET_STREET; local OX = 100
local FACES = { Baby_laugh = "rbxassetid://100261473313065", Baby_new = "rbxassetid://129440684682180", Baker_no = "rbxassetid://91583851370932", Boy_afraid = "rbxassetid://138392557986877", Boy_count_a = "rbxassetid://136941298629372", Boy_count_b = "rbxassetid://73558049899273", Boy_grin = "rbxassetid://107284848761649", Boy_puzzled = "rbxassetid://133142064926653", Boy_sadsmile = "rbxassetid://112967450767896", Boy_shock = "rbxassetid://128130880398597", Boy_unsure = "rbxassetid://85542519072887", Boy_urgent_a = "rbxassetid://128238143409940", Boy_urgent_b = "rbxassetid://94252260432572", Boy_worry = "rbxassetid://108832584531990", F1_down = "rbxassetid://97135570888895", F1_pity = "rbxassetid://103199512978475", F2_down = "rbxassetid://134469563881828", F2_pity = "rbxassetid://73457015870162", F3_down = "rbxassetid://119808248498772", F3_pity = "rbxassetid://113097034130175", Husband_glad = "rbxassetid://124618671554233", Husband_lost = "rbxassetid://76633741856431", Husband_sad = "rbxassetid://84592565137344", Icing_smear = "rbxassetid://113716138414958", Kemp = "rbxassetid://122047294361928", Kemp_happy = "rbxassetid://127137981711916", Kemp_happy_talk_0 = "rbxassetid://98047324560016", Kemp_happy_talk_1 = "rbxassetid://129006786953125", Kemp_happy_talk_2 = "rbxassetid://86422805262668", Kemp_sad = "rbxassetid://95238409607753", Kemp_shocked = "rbxassetid://96664699368239", Kemp_talk_0 = "rbxassetid://74284883193285", Kemp_talk_1 = "rbxassetid://136446080069277", Kemp_talk_2 = "rbxassetid://81844068443338", Kit_grin = "rbxassetid://76946805720591", Kit_puzzled = "rbxassetid://94982843303335", Kit_shock = "rbxassetid://102831438934746", Kit_unsure = "rbxassetid://82113861826916", Kit_worry = "rbxassetid://112935372844482", Mom_happy = "rbxassetid://103974410213703", Mom_happy_talk_0 = "rbxassetid://136200362181398", Mom_happy_talk_1 = "rbxassetid://89161255831067", Mom_happy_talk_2 = "rbxassetid://112645232475075", Mom_low = "rbxassetid://128772992278826", Mom_low_talk = "rbxassetid://73814149834696", Mom_sad2 = "rbxassetid://129885206147137", Mom_sad_talk_0 = "rbxassetid://95441128968694", Mom_sad_talk_1 = "rbxassetid://118283524022852", Mom_sad_talk_2 = "rbxassetid://130182990852092", Mom_uneasy = "rbxassetid://109270288625642", Mom_weep = "rbxassetid://125056189652261", Mom_weep_shut = "rbxassetid://127079856649344", Mom_weep_shut_talk_0 = "rbxassetid://115132215923105", Mom_weep_talk_0 = "rbxassetid://107613085623915", Mom_weep_talk_1 = "rbxassetid://85197388075783", Mom_worried2 = "rbxassetid://105935489225914", Old_laugh = "rbxassetid://116352036206382", Pal_grin = "rbxassetid://94307263745304", Pal_puzzled = "rbxassetid://112418131830581", Pal_shock = "rbxassetid://83491934896949", Pal_unsure = "rbxassetid://88221689864382", Pal_worry = "rbxassetid://78156158844384", QMan_calm = "rbxassetid://77841009223840", QOldMan_calm = "rbxassetid://100204002534459" }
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
    c = { root = Instance.new("Model"), sticks = {} }; c.root.Name = "Cake_" .. id; c.root.Parent = P; c.cake = clone("ca_cake", c.root, k)
    local pts = {}; if kind == "one" then pts = { { 0, 0, 1.18 } } elseif kind == "forty" then pts = SPOTS elseif kind == 2 then pts = { { -0.5, 0, 1.07 }, { -0.06, 0, 1.18 } }
    else for i = 0, kind - 1 do local r = 1.0 * math.sqrt((i + 0.5) / kind); local a = i * 2.39996; pts[#pts + 1] = { r * math.cos(a), r * math.sin(a), 1.18 - 0.42 * r ^ 2.2 } end end
    local w = kind == "one" and "ca_candle_blue" or kind == "forty" and "ca_candle_yellow" or "ca_candle_white"; for i, p in pts do c.sticks[i] = { p, clone(w, c.root, k * (o.ck or 1)), flame(clone("ca_flame", c.root, k * (o.ck or 1))) } end
    local g = Instance.new("Part"); g.Name = "Glow"; g.Anchored = true; g.CanCollide = false; g.CanQuery = false; g.Transparency = 1; g.Size = Vector3.one * 0.2; g.Parent = c.root; c.glow = g; local l = Instance.new("PointLight"); l.Color = C(255, 176, 92); l.Shadows = false; l.Parent = g; c.light = l; CAKE[id] = c
  end
  c.used = true; local M = CF(W(x, y, z)) * CFrame.Angles(rad(o.tip or 0), 0, 0); c.cake:PivotTo(M); local up = (kind == "one" and 0.56 or 0.46) * (o.ck or 1)
  for i, s in c.sticks do local p = s[1]; s[2]:PivotTo(M * CF(p[1] * k, (p[3] - 0.04) * k, -p[2] * k)); s[3]:PivotTo(M * CF(p[1] * k, (p[3] + up) * k, -p[2] * k) * CFrame.Angles(rad((o.wind or 0) + 14 * noise(T, i)), 0, rad((o.side or 0) + 14 * noise(T, i + 50)))) end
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
local function roomlight() game:GetService("Lighting").Ambient = AMB or C(92, 80, 74); for _, l in DIN:GetDescendants() do if l:IsA("Light") then local b = l:GetAttribute("Full") or l.Brightness; l:SetAttribute("Full", b); l.Brightness = b * DIM end end end
local CUTS, S = { 0, 1.1, 2.516, 3.532, 4.828, 5.86, 7.196, 8.084, 9.244, 9.884, 10.62, 11.316, 12.116, 13.288 }, {}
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
  put(o, 0.1, 2.4, 0, 180, { RA = { GRIP + 10 * up, -15 }, LA = { GRIP + 10 * up, -15 }, HU = -4 * (1 - up) - n + 14 * up, BF = 3 - 13 * up, BS = 6 * up * S_(t, 3) }); face(o, up > 0.3 and "Old_laugh" or "QOldMan_calm"); tray("w2", 2, 0.1, 0.62 + 0.08 * up, 1.95 + 0.3 * up + j, T, { k = 0.66, glow = 0.4, wind = -6 + 20 * up })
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
  face(put(rig("Boy"), 0.3, 3.4, 1.2, 214, { HT = -20, HU = 4, RA = { 10, 4 }, LA = { 10, 4 } }), "Boy_worry"); face(put(rig("N2"), -4.4, 7.6, 0, 150, { HT = -16 * w }), "Husband_lost")
  return lens({ 3.4, -5.6, 5.0 }, { -1.3, 2.4, 3.6 }, 48, 0.16, u, T)
end)
shot("s10 he shakes his head", "tea", "Baker", function(t, u, d, T)                   -- FULL past Mum: the Baker, cap in both hands, shakes his head: he was not wrong
  away(DIN.Table, true); away(DIN.Step, true); local b = rig("Baker"); put(b, -8.8, -1.5, 0, 92, { RA = { 26, -14 }, LA = { 26, -14 }, HT = key(t, { 0, 30, 0.2, -34, 0.4, 34, 0.56, -20, 0.64, -20 }), HU = 3, BF = 2 }); face(b, "Baker_no")
  local cp = CAKE.cap; if not cp then cp = clone("ca_cap", P, 0.95); CAKE.cap = cp end; settle(b); local mid = (hand(b, "R") + hand(b, "L")) / 2; cp:PivotTo(CF(mid + V(0.35, -0.1, 0)) * CFrame.Angles(0, rad(90), 0) * CFrame.Angles(rad(-20), 0, 0))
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
  away(DIN.Table, true); chairs(true); away(DIN.Step, true); bow(false); gift(-0.35, -2.3, true); local gd = ease((t - 0.08) / 0.4); room(0.6 - 0.1 * gd, C(lerp(66, 90, gd), lerp(58, 60, gd), lerp(56, 40, gd))); lamp(-0.8, 8.4, 7.6, 2.6 * gd, 7, C(255, 124, 56)); lamp(9.6, 8.4, 9.4, 2.0 * gd, 6, C(255, 124, 56), "Gold lamp"); lamp(2.6, 3.6, 0.6, 0.5 * gd, 4, C(255, 140, 60), "Floor lamp"); local by = rig("Boy"); face(step(by, 2.3 - 0.25 * gd, 6.4 - 1.0 * gd, -1.1 * gd, 24, 0.5, { HU = 4 + 10 * gd, BF = -8 * gd, RA = { 4, 0 }, LA = { 8 + 10 * gd, 4 } }) or by, "Boy_puzzled"); doors(100 * out((t + 0.03) / 0.27)); lamp(1.4, 6.4, 8.2, 0.4 - 0.35 * gd, 11, C(255, 176, 118), "Door lamp"); local a = 7.0 * t; local m = rig("Mum"); step(m, 4.75, 14.5 - a, a, 180, 0.62, hold({ BF = -3, HU = 6 })); face(m, "Mom_happy_talk_2")
  icing(m); tray("hers41", "forty", 4.75, 12.75 - a, 2.14, T, { k = 0.76, glow = 1.4 * gd, range = 11, col = C(255, 140, 74), wind = 24 }); face(put(rig("Gran"), 0.2, 9.2, 0, 100, { RA = { 90, 30 }, LA = { 90, 30 }, BF = -8 }), "Kemp_shocked")
  return lens({ 2.1, -2.6, 3.3 }, { 4.6, 11.0, 3.9 }, 52, -0.04, u, T)
end)
shot("s14 forty-one", "tea", "Mum", function(t, u, d, T)                              -- INSERT: she lands it at the lens: rings of yellow
  local l = clamp(t / 0.36); l = clamp(l * l * (2 - l)); local z = 0.55 * (1 - l); local land = t > 0.36 and math.exp(-(t - 0.36) * 9) * math.cos((t - 0.36) * 34) or 0
  room(0.4, C(92, 60, 36)); lamp(-3.2, 7.8, 5.6, 0.7, 12, C(255, 158, 58)); lamp(3.6, 7.8, 5.6, 0.5, 12, C(255, 158, 58), "Gold lamp"); cake("forty", "forty", 0, -0.2, 2.02 + z, T, { glow = 1.65, range = 10, col = C(255, 146, 80), wind = 26 * (1 - l) + 40 * land, tip = 3 * land }); away(DIN.Step, true); local m = rig("Mum"); put(m, 0.2, 2.75, 0, 182, { RA = { lerp(82, 46, l), -10 }, LA = { lerp(82, 46, l), -10 }, BF = lerp(2, 12, l) - 8 * ease((t - 0.6) / 0.4), HU = -4, HT = 10 * S_(t, 0.5) }); face(m, t < 0.5 and "Mom_happy_talk_1" or "Mom_happy")
  face(put(rig("F1"), -3.0, 5.0 - 0.8 * l, 0, 146, { RA = { 90 * l, 20 }, LA = { 90 * l, 20 }, HU = 4, BF = 8 * l }), "Pal_shock"); face(put(rig("N2"), 4.3, 7.0, 0, 212, {}), "Husband_glad")
  icing(m); return lens({ -1.7, -5.8, 5.2 }, { 0.05, 1.2, 3.75 }, 45, 0.24, u, T, 1.5)
end)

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
  local t = math.max(0, T - s.t0); table.clear(used); OX = s.set == "street" and 300 or 100; if s.set ~= mooded then Moods.apply(s.set); mooded = s.set end
  for id, c in CAKE do if id ~= "cap" then c.used = false else c:PivotTo(CF(0, -300, 0)) end end; for _, q in P:GetChildren() do if q:IsA("BasePart") and ((q.Name:find("^Tray") or q.Name:find("^Icing")) or q.Name:find("^Sling") or q.Name == "Card" or q.Name:find(" lamp$")) then q.CFrame = CF(0, -300, 0) end end
  away(DIN.Table, false); away(DIN.Step, false); chairs(false); away(DIN.Kitchen.ca_box, false); doors(0); bow(true)
  if SHOT ~= s or M.last ~= i - 1 then SHOT = s; table.clear(SEEN) end; M.last = i; NEWFACE = false; DIM, AMB = 1, nil; local cf, vf = s.fn(t, t / s.d, s.d, T); if s.set == "tea" then roomlight() end
  for id, c in CAKE do if id ~= "cap" then local on = c.used; if c.on ~= on then c.on = on; c.root.Parent = on and P or nil end end end
  for n, q in RIG do if used[n] then settle(q); if q.away then q.away = nil; q.r.Parent = A end elseif not q.away then q.away = true; q.r.Parent = nil end end
  local cap = RIG.Baker and RIG.Baker.r:FindFirstChild("Wear ca_cap"); if cap then local off = s.set == "tea"; for _, d in cap:GetDescendants() do if d:IsA("BasePart") then d.Transparency = off and 1 or 0 end end end   -- indoors his cap is off his head
  local crown = RIG.Boy and RIG.Boy.r:FindFirstChild("Wear Head"); if crown then crown.Parent = RIG.Boy.r end
  local f = box("Fill", Vector3.one * 0.2, C(255, 255, 255)); f.Transparency = 1; local l = f:FindFirstChildOfClass("PointLight"); if not l then l = Instance.new("PointLight"); l.Color = C(255, 244, 230); l.Range = 13; l.Shadows = false; l.Parent = f end; l.Brightness = s.set == "street" and 0.3 or 0.42 * math.min(1, DIM + 0.15)
  local h = RIG[s.who].r.Head.Position; f.Position = h + (cf.Position - h).Unit * math.min(4, (cf.Position - h).Magnitude * 0.7) + V(0, 1.2, 0)
  look(cf * CFrame.Angles(0, 0, rad(90)), math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))); M.view = { cf = cf, vfov = vf }
  if NEWFACE and os.clock() - (M.at or 0) > 0.12 then task.wait(3.2) end; M.at = os.clock()   -- a swapped face stays grey until Studio has drawn it (up to 4 s). Checks that run frames back to back skip the wait
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.set) .. (NEWFACE and " newface" or "")
end
function M.tile(p, fov)   -- look away first: the soft shading of the last tilt stays on the next one for seconds and smudges the walls
  local rs = game:GetService("RunService").RenderStepped; look(M.view.cf * CFrame.Angles(rad(p + 85), 0, 0), fov); for _ = 1, 4 do rs:Wait() end
  look(M.view.cf * CFrame.Angles(rad(p), 0, 0), fov); for _ = 1, 4 do rs:Wait() end; return string.format("%.4f", M.view.vfov) end
function M.finish()
  DIM, AMB = 1, nil; roomlight()
  if hold then hold:Disconnect(); hold = nil end; cam.CameraType = Enum.CameraType.Fixed; for m, h in HOME do m:PivotTo(h) end; bow(true)
  for _, c in CAKE do if typeof(c) == "Instance" then c:Destroy() else c.root:Destroy() end end; table.clear(CAKE); P:ClearAllChildren(); for _, q in RIG do q.r:Destroy() end; table.clear(RIG)
end
return M
