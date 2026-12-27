-- Candles first scene: shots s1-s14 (shots.md), 30 fps. Built by studio/mkshots.py from shots_body.lua: change that, never this file.
-- Layout axes: x east, y north, z up; OX = the set's own origin (dining 100, street 300).
assert(workspace:GetAttribute("Candles"), "not Candles' own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CA_Cast; local PROPS = SS.CA_Props; local Moods = require(SS.CAMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local DIN, STR = workspace.SET_DINING, workspace.SET_STREET; local OX = 100
local FACES = { Boy_afraid = "rbxassetid://138392557986877", Boy_count_a = "rbxassetid://136941298629372", Boy_count_b = "rbxassetid://73558049899273", Boy_grin = "rbxassetid://78393140231230", Boy_puff = "rbxassetid://102591022925228", Boy_puzzled = "rbxassetid://120585793843255", Boy_sadsmile = "rbxassetid://112967450767896", Boy_shock = "rbxassetid://136320526087136", Boy_unsure = "rbxassetid://85430760898050", Boy_urgent_a = "rbxassetid://128238143409940", Boy_urgent_b = "rbxassetid://94252260432572", Boy_worry = "rbxassetid://110588030755917", F1_down = "rbxassetid://97135570888895", F1_pity = "rbxassetid://103199512978475", F2_down = "rbxassetid://134469563881828", F2_pity = "rbxassetid://73457015870162", F3_down = "rbxassetid://119808248498772", F3_pity = "rbxassetid://93806909798329", Husband_glad = "rbxassetid://98616603794804", Husband_lost = "rbxassetid://113337502384354", Kemp = "rbxassetid://122047294361928", Kemp_happy = "rbxassetid://135696855817304", Kemp_happy_talk_0 = "rbxassetid://98047324560016", Kemp_happy_talk_1 = "rbxassetid://129006786953125", Kemp_happy_talk_2 = "rbxassetid://86422805262668", Kemp_shocked = "rbxassetid://74370524245923", Kemp_talk_0 = "rbxassetid://74284883193285", Kemp_talk_1 = "rbxassetid://136446080069277", Kemp_talk_2 = "rbxassetid://81844068443338", Mom_happy = "rbxassetid://86639850596308", Mom_happy_talk_0 = "rbxassetid://136200362181398", Mom_happy_talk_1 = "rbxassetid://127286777953706", Mom_happy_talk_2 = "rbxassetid://90538906879487", Mom_low = "rbxassetid://126397026702168", Mom_low_talk = "rbxassetid://73814149834696", Mom_sad2 = "rbxassetid://129885206147137", Mom_sad_talk_0 = "rbxassetid://95441128968694", Mom_sad_talk_1 = "rbxassetid://118283524022852", Mom_sad_talk_2 = "rbxassetid://130182990852092", Mom_uneasy = "rbxassetid://90450779779199", Mom_weep = "rbxassetid://125056189652261", Mom_weep_shut = "rbxassetid://127079856649344", Mom_weep_shut_talk_0 = "rbxassetid://115132215923105", Mom_weep_talk_0 = "rbxassetid://107613085623915", Mom_weep_talk_1 = "rbxassetid://85197388075783", Mom_worried2 = "rbxassetid://105935489225914", QMan_calm = "rbxassetid://77841009223840", QOldMan_calm = "rbxassetid://81792705787616" }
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
    local r = CAST[who]:Clone(); r.Name = name; if name == "Baby" then r:ScaleTo(0.36); for _, n in { "Wear ca_party", "Hair" } do local h = r:FindFirstChild(n); if h then h:Destroy() end end end; for _, d in r:GetDescendants() do if d:IsA("BasePart") then d.Locked = true end end; local ride = {}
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
local function flame(m) for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Color = d.Name:find("core") and C(255, 214, 130) or C(236, 122, 30) end end; return m end
local function noise(T, i, hz) return math.noise(T * (hz or 2.2), i * 7.31, 3.7) end
-- kind: "one" (blue), "forty" (yellow), or a number of white candles; the cake is made once and moved. lit = share still burning
local function cake(id, kind, x, y, z, T, o)
  o = o or {}; local k = o.k or 1; local c = CAKE[id]
  if not c then
    c = { root = Instance.new("Model"), sticks = {} }; c.root.Name = "Cake_" .. id; c.root.Parent = P; c.cake = clone("ca_cake", c.root, k)
    local pts = {}; if kind == "one" then pts = { { 0, 0, 1.18 } } elseif kind == "forty" then pts = SPOTS elseif kind == 2 then pts = { { -0.24, 0, 1.17 }, { 0.24, 0, 1.17 } }
    else for i = 0, kind - 1 do local r = 1.0 * math.sqrt((i + 0.5) / kind); local a = i * 2.39996; pts[#pts + 1] = { r * math.cos(a), r * math.sin(a), 1.18 - 0.42 * r ^ 2.2 } end end
    local w = kind == "one" and "ca_candle_blue" or kind == "forty" and "ca_candle_yellow" or "ca_candle_white"; for i, p in pts do c.sticks[i] = { p, clone(w, c.root, k), flame(clone("ca_flame", c.root, k)) } end
    local g = Instance.new("Part"); g.Name = "Glow"; g.Anchored = true; g.CanCollide = false; g.CanQuery = false; g.Transparency = 1; g.Size = Vector3.one * 0.2; g.Parent = c.root; c.glow = g; local l = Instance.new("PointLight"); l.Color = C(255, 196, 112); l.Shadows = false; l.Parent = g; c.light = l; CAKE[id] = c
  end
  c.used = true; local M = CF(W(x, y, z)) * CFrame.Angles(rad(o.tip or 0), 0, 0); c.cake:PivotTo(M); local up = kind == "one" and 0.56 or 0.46
  for i, s in c.sticks do local p = s[1]; s[2]:PivotTo(M * CF(p[1] * k, (p[3] - 0.04) * k, -p[2] * k)); s[3]:PivotTo(M * CF(p[1] * k, (p[3] + up) * k, -p[2] * k) * CFrame.Angles(rad((o.wind or 0) + 14 * noise(T, i)), 0, rad((o.side or 0) + 14 * noise(T, i + 50)))) end
  c.glow.CFrame = M * CF(0, 1.95 * k, 0.35); c.light.Brightness = (o.glow or 0.6) * (1 + 0.22 * noise(T, 9, 4)); c.light.Range = o.range or 7; return c
end
local function box(name, size, col, mat, shape) local p = P:FindFirstChild(name); if not p then p = Instance.new("Part"); p.Name = name; p.Anchored = true; p.CanCollide = false; p.CanQuery = false; p.Locked = true; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth; if shape then p.Shape = shape end; p.Size = size; p.Color = col; p.Material = mat or Enum.Material.SmoothPlastic; p.Parent = P end; return p end
local function home(m) if not HOME[m] then HOME[m] = m:GetAttribute("Home") or m:GetPivot(); m:SetAttribute("Home", HOME[m]) end; return HOME[m] end
local function doors(a) for q, n in { [-1] = "DoorL", [1] = "DoorR" } do local m = DIN[n]; m:PivotTo(home(m) * CFrame.Angles(0, rad(-q * a), 0)) end end
local function away(m, gone, south) m:PivotTo(home(m) + V(0, gone and -200 or 0, south or 0)) end
local function bow(on) for _, d in DIN.Kitchen.ca_box:GetDescendants() do if d:IsA("BasePart") and d.Name:find("^bow__") then d.Transparency = on and 0 or 1 end end end
local function S_(t, hz, ph) return math.sin(2 * math.pi * (hz * t + (ph or 0))) end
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
local CUTS, S = { 0, 1.1, 2.516, 3.532, 4.828, 5.86, 7.196, 8.084, 9.244, 9.884, 10.62, 11.316, 12.116, 13.288 }, {}
local function shot(name, set, who, fn) local i = #S + 1; S[i] = { name = name, set = set, who = who, fn = fn, t0 = CUTS[i], d = CUTS[i + 1] - CUTS[i] } end

---------------------------------------------------------------- the shots
shot("s1 cake lands", "tea", "Boy", function(t, u, d, T)                              -- WIDE: the cake comes down at the lens, the party behind it stops grinning
  local z = 0.5 * (1 - out(t / 0.32)); away(DIN.Table, false, 2.5); cake("his", "one", 0, -2.7, 2.02 + z, T, { wind = 16 * (1 - ease(t / 0.6)), glow = 0.8 }); local g = ease((t - 0.52) / 0.3)
  local b = put(rig("Boy"), 0, 3.3, 1.2 + 0.7 * math.max(0, math.sin(math.pi * clamp(t / 0.36))), 180, { RA = { lerp(150, 14, g), 16 }, LA = { lerp(150, 14, g), 16 }, BF = 10 * (1 - g), HU = -6 }); face(b, g < 0.5 and "Boy_grin" or "Boy_puzzled")
  face(put(rig("F1"), -2.35, 4.7, 0.5, 158, { RA = { lerp(120, 10, g), 10 }, LA = { lerp(80, 6, g), 14 }, BF = lerp(14, -6, g), HU = -6 }), g < 0.4 and "Boy_grin" or "Boy_worry"); face(put(rig("F2"), 2.35, 4.9, 0.5, 202, { RA = { lerp(80, 6, g), 14 }, LA = { lerp(130, 10, g), 10 }, BF = lerp(14, -6, g), HU = -6 }), g < 0.5 and "Boy_grin" or "Boy_shock")
  face(put(rig("Mum"), 1.75, 7.9, 0, 188, { RA = { 60, -20 }, LA = { 60, -20 }, HU = -4 }), "Mom_happy"); face(put(rig("Gran"), -1.8, 7.7, 0, 172, { RA = { lerp(70, 40, g), -24 }, LA = { lerp(70, 40, g), -24 }, BF = -6 * g }), g < 0.5 and "Kemp_happy" or "Kemp_shocked")
  local k = ease((t - 0.3) / 0.45); face(put(rig("Baker"), -3.3 - 1.4 * k, -2.9, 0, 90 + 12 * k, { RA = { lerp(74, 30, k) + z * 16, 0 }, LA = { lerp(74, 30, k) + z * 16, 0 }, BF = 12 * (1 - k) }), "F3_pity")
  return lens({ 0, -11.9, 4.6 }, { 0, 1.6, 4.2 }, 68, 0.14, u, T, 7 * (1 - out(t / 0.22)))
end)
shot("s2 one candle", "tea", "Boy", function(t, u, d, T)                              -- INSERT: he looks round the cake for the others
  cake("his", "one", 0, -0.2, 2.02, T, { glow = 1.1, range = 6, wind = -8 * ease(t / 0.3) }); local x = 0.78 + 0.26 * (-ease((t - 0.3) / 0.3) + 2 * ease((t - 0.78) / 0.32) - ease((t - 1.22) / 0.2))
  local b = put(rig("Boy"), x, 3.05, 1.2, 180, { BF = 10 + 6 * ease(t / 0.3), HU = -10, HT = (0.78 - x) * 60 + 8, BS = (x - 0.78) * 22, RA = { 24, 8 }, LA = { 24, 8 } }); face(b, "Boy_puzzled")
  face(put(rig("Mum"), 2.6, 8.4, 0, 196, { RA = { 60, -20 }, LA = { 60, -20 } }), "Mom_uneasy"); face(put(rig("N2"), -2.5, 8.6, 0, 166, { HT = 8 * S_(t, 0.6) }), "Husband_lost")
  return lens({ 0.25, -4.9, 3.6 }, { 0.32, 1, 3.85 }, 40, 0.24, u, T)
end)
shot("s3 turning ten", "tea", "Boy", function(t, u, d, T)                             -- FULL: TEN TODAY over him; both friends step back
  away(DIN.Table, true); away(DIN.Step, true); local k = ease((t + 0.1) / 0.45)
  local b = put(rig("Boy"), 0, 4.6, 0, lerp(150, 186, k), { RA = { 14 + 20 * k, 22 }, LA = { 14 + 20 * k, 22 }, HT = lerp(24, -10, k), BF = 5 * (1 - k), HU = 2 }); face(b, t < 0.5 and "Boy_unsure" or "Boy_worry")
  local a, c = clamp((t - 0.2) / 0.5), clamp((t - 0.42) / 0.5); local f1, f2 = rig("F1"), rig("F2")
  face(put(f1, -1.9 - 0.7 * a, 5.6 + 1.2 * a, 0, 130, stride(f1, -1.4 * a, 0.5, a > 0 and a < 1 and 1 or 0, { HT = -14, HU = 2 })), "Boy_worry"); face(put(f2, 1.95 + 0.7 * c, 5.8 + 1.2 * c, 0, 230, stride(f2, -1.4 * c, 0.5, c > 0 and c < 1 and 1 or 0, { HT = 14, HU = 2 })), t < 0.45 and "Boy_unsure" or "Boy_worry")
  return lens({ 1.2, -4.4, 3.0 }, { 0, 5, 4.0 }, 54, 0.12, u, T)
end)
shot("s4 our town", "street", "Woman", function(t, u, d, T)                           -- WIDE: people leave the baker's with their cakes
  local a = 1.9 * t; local w, o, bk, k = rig("Woman"), rig("Old"), rig("Baker"), rig("F2")
  step(w, -1.0, 4.9 - a, a + 1, 180, 0.6, near(58)); face(w, "Boy_unsure"); cake("w31", 31, -1.0, 3.15 - a, 2.0, T, { k = 0.72, glow = 0.3, wind = 16 })
  step(o, 2.4 - 0.2 * a, 5.0 - 0.7 * a, a, 194, 0.42, near(58)); face(o, "QOldMan_calm"); cake("w7", 7, 2.0 - 0.2 * a, 3.35 - 0.7 * a, 2.0, T, { k = 0.72, glow = 0.3, wind = 12 })
  put(bk, 0.75, 8.9, 0, 180, { LA = { 20, 6 }, RA = { 96 + 14 * S_(t, 1.3), 34 }, HT = -8 }); face(bk, "F3_pity"); local g = ease((t - 0.45) / 0.4); put(k, 3.6 - 0.5 * a, 6.4 - 0.4 * a, 0, 262, stride(k, 0.7 * a, 0.45, 1 - g, { BF = 12 * g, HT = 24 * g })); face(k, "Boy_grin")
  return lens({ 0.6, -14.6, 2.6 }, { 0.2, 5, 4.7 }, 61.5, 0.2, u, T)
end)
shot("s5 four days old", "street", "Mother", function(t, u, d, T)                     -- FULL: a new baby, about ninety candles
  local a = 1.1 * t; local dad, m, by = rig("Dad"), rig("Mother"), rig("F2", "Baby"); local h = ease((t - 0.55) / 0.25)
  step(dad, -1.5, 2.6 - a, a, 172, 0.45, with(near(58), { HT = 22 * h, BS = -7 * h })); face(dad, "Husband_glad"); step(m, 1.55, 2.9 - a, a + 1.8, 188, 0.45, with(near(58), { HT = 10 })); face(m, t < 0.5 and "Mom_happy_talk_2" or "Mom_happy_talk_1")
  put(by, 1.3, 1.95 - a, 1.7, 176, { RA = { 60 + 50 * ease((t - 0.25) / 0.25) + 8 * S_(t, 3), 6 }, LA = { 70 + 20 * S_(t, 2.4), 10 }, RL = 30 + 14 * S_(t, 2.6), LL = 30 - 14 * S_(t, 2.6), HU = 6 }); face(by, "Boy_grin")
  local M = CF(W(1.3, 2.02 - a, 1.95)); box("Sling", V(1.5, 1.0, 0.8), C(236, 226, 206), Enum.Material.Fabric, Enum.PartType.Ball).CFrame = M; box("Sling band", V(0.4, 2.6, 0.12), C(226, 212, 186), Enum.Material.Fabric).CFrame = CF(W(1.5, 2.28 - a, 2.9)) * CFrame.Angles(0, 0, rad(34))
  cake("w90", 90, 0, 0.95 - a, 1.72, T, { k = 0.94, glow = 0.7, wind = 12 }); local cd = box("Card", V(2.3, 0.62, 0.08), C(252, 246, 230)); cd.CFrame = CF(W(0, -0.5 - a, 1.42)) * CFrame.Angles(rad(4 * S_(t, 2)), 0, 0)
  if not cd:FindFirstChild("G") then local g = Instance.new("SurfaceGui"); g.Name = "G"; g.Face = Enum.NormalId.Back; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 90; g.LightInfluence = 1; g.Parent = cd; local l = Instance.new("TextLabel"); l.Size = UDim2.fromScale(0.94, 0.86); l.Position = UDim2.fromScale(0.03, 0.07); l.BackgroundTransparency = 1; l.Text = "4 DAYS OLD"; l.TextScaled = true; l.Font = Enum.Font.LuckiestGuy; l.TextColor3 = C(120, 44, 42); l.Parent = g end
  return lens({ 0, -7.6 - 0.75 * a, 3.0 }, { 0.1, 1.5 - a, 3.0 }, 46, 0.14, u, T)
end)
shot("s6 ninety-three", "street", "Old", function(t, u, d, T)                         -- MEDIUM: two candles, two nods, a laugh
  local n = (t > 0.3 and t < 0.92) and 16 * math.max(0, S_(t - 0.3, 1 / 0.31)) or 0; local up = ease((t - 0.92) / 0.22); local g = ease(t / 0.45); local o, b = rig("Old"), rig("Baker")
  put(o, 0.1, 2.4, 0, 180, { RA = { 56 + 12 * up, -4 }, LA = { 56 + 12 * up, -4 }, HU = 2 - n + 8 * up, BF = -6 * up }); face(o, "QOldMan_calm"); cake("w2", 2, 0.1, 0.65, 1.62 + 0.16 * up, T, { k = 0.8, glow = 0.4, wind = -6 })
  put(b, -2.5 - 1.3 * g, 2.3 + 0.7 * g, 0, 128 + 20 * g, stride(b, -1.4 * g, 0.4, g < 1 and 1 or 0, { RA = { 60 - 44 * g, 0 }, LA = { 60 - 44 * g, 0 }, BF = 5 * (1 - g) })); face(b, "F3_pity")
  return lens({ 0.1, -5.0, 3.7 }, { 0.05, 1.8, 3.5 }, 42, 0.22, u, T)
end)
shot("s8 nobody sang", "tea", "Boy", function(t, u, d, T)                             -- WIDE, pulling back: a ring of space round one boy
  cake("his", "one", 0, -0.2, 2.02, T, { glow = 0.8 }); local a = ease((t + 0.08) / 0.62); face(put(rig("Boy"), 0, 3.3, 1.2, 180, { RA = { 6, 6 }, LA = { 6, 6 }, HU = -8, HT = 16 * S_(t, 0.55) }), "Boy_worry")
  local f1, f2, n1, n2, g, b = rig("F1"), rig("F2"), rig("N1"), rig("N2"), rig("Gran"), rig("Baker"); local w = a < 1 and 1 or 0
  face(put(f1, -2.3 - 1.0 * a, 4.4 + 1.3 * a, 0, 148, stride(f1, -1.6 * a, 0.5, w, { HU = -2 })), "Boy_shock"); face(put(f2, 2.3 + 1.0 * a, 4.6 + 1.3 * a, 0, 212, stride(f2, -1.6 * a, 0.5, w, { HU = -2 })), "Boy_worry")
  face(put(n1, 1.5 + 0.8 * a, 7.6 + 1.2 * a, 0, 190, stride(n1, -1.4 * a, 0.4, w)), "Kemp_shocked"); face(put(n2, -0.4, 8.9 + 1.0 * a, 0, 180, stride(n2, -a, 0.4, w)), "Husband_lost")
  local s = ease((t - 0.3) / 0.25); face(put(g, -2.7 - 0.6 * a, 7.4 + 0.8 * a, 0, 166, { BF = -8 * s, RA = { 50 * s, -14 }, LA = { 50 * s, -14 } }), "Kemp_shocked")
  return lens({ -0.7, -10.6, 4.6 }, { 0, 3, 4.1 }, 62, -0.12, u, T)
end)
shot("s9 got it wrong", "tea", "Mum", function(t, u, d, T)                            -- MEDIUM: a smile much too bright
  away(DIN.Table, true); away(DIN.Step, true); local w = ease((t + 0.15) / 0.6); local m = rig("Mum"); local a = ease((t - 0.35) / 0.35); local r = ease((t - 0.85) / 0.25)
  put(m, lerp(-1.6, 0.15, w), 3.6 - 0.5 * w, 0, lerp(150, 184, w), stride(m, 1.8 * w, 0.4, 1 - w, { RA = { lerp(20, 66, a), lerp(6, 40, a) - 40 * r }, LA = { lerp(40, 70, a), lerp(6, 40, a) - 40 * r }, HT = 14 * S_(t, 0.8), HU = 2, BF = 6 * r })); face(m, ({ "Mom_happy_talk_1", "Mom_happy_talk_2", "Mom_happy_talk_1", "Mom_happy" })[math.floor(t * 7) % 4 + 1])
  face(put(rig("Gran"), 2.5, 6.6, 0, 214, { HT = 14, RA = { 40, -20 }, LA = { 40, -20 } }), "Kemp_shocked"); face(put(rig("N2"), -2.7, 7.2, 0, 150, { HT = -12 }), "Husband_lost")
  return lens({ 0, -2.9, 4.2 }, { 0.1, 3, 4.15 }, 42, 0.17, u, T)
end)
shot("s10 he shakes his head", "tea", "Baker", function(t, u, d, T)                   -- FULL past Mum's yellow shoulder: he was not wrong
  away(DIN.Table, true); away(DIN.Step, true); local b = rig("Baker"); put(b, -9.4, -1.6, 0, 92, { RA = { 46, -22 }, LA = { 46, -22 }, HT = t < 0.46 and 30 * S_(t + 0.1, 2.0) or 0, HU = -6 }); face(b, "F3_pity"); for _, c in b.r:GetChildren() do if c.Name == "Wear ca_cap" then c:SetAttribute("Off", true) end end
  local cp = CAKE.cap; if not cp then cp = clone("ca_cap", P, 0.95); CAKE.cap = cp end; cp:PivotTo(CF(W(-7.8, -1.6, 2.5)) * CFrame.Angles(rad(0), rad(90), 0) * CFrame.Angles(rad(38), 0, 0))
  put(rig("Mum"), -2.7, 0.2, 0, 262, { RA = { 10, 4 }, LA = { 10, 4 }, HT = 4 }); face(RIG.Mum, "Mom_uneasy")
  return lens({ 0.6, -1.9, 4.6 }, { -9, -1.5, 3.75 }, 39.5, 0.15, u, T)
end)
shot("s11 carries it back", "tea", "Mum", function(t, u, d, T)                        -- FULL, backing away from her: her smile drops
  away(DIN.Table, true); away(DIN.Step, true); local a = 2.6 * t; local m, b = rig("Mum"), rig("Boy"); step(m, 0, 2.6 - a, a, 180, 0.6, with(near(50), { HU = -4 })); face(m, t < 0.24 and "Mom_happy" or "Mom_low"); cake("his", "one", 0, 0.72 - a, 1.55, T, { glow = 0.9, wind = 26, k = 0.86 })
  step(b, 1.95, 6.6 - 1.3 * a, 1.3 * a, 188, 0.6); face(b, "Boy_worry"); face(put(rig("F1"), -2.2, 7.4, 0, 160, { HT = -10 }), "Boy_worry"); face(put(rig("N2"), -0.9, 9.4, 0, 180, {}), "Husband_lost")
  return lens({ 0.1, -6.2 - 0.85 * a, 3.6 }, { 0.15, 1.6 - a, 3.35 }, 44, 0.05, u, T)
end)
shot("s12 to the kitchen", "tea", "Mum", function(t, u, d, T)                         -- WIDE: the white box behind her, then the doors swing shut on him
  bow(true); doors(96 * (1 - ease((t - 0.34) / 0.24))); local a = clamp((t + 0.1) / 0.6); local m, b = rig("Mum"), rig("Boy"); local y = 12.9 + 2.0 * a
  put(m, 4.6, y, 0, 180, stride(m, -2 * a, 0.5, 1, with(near(56), { HU = -6 }))); face(m, "Mom_uneasy"); cake("his", "one", 4.6, y - 1.85, 1.6, T, { glow = 0.6, k = 0.8 })
  step(b, 3.55 + 0.5 * t, 3.4 + 5.2 * t, 5.2 * t, 6, 0.8); face(b, "Boy_worry"); face(put(rig("Gran"), 1.4, 8.6, 0, 120, { HT = -20, RA = { 40, -20 }, LA = { 40, -20 } }), "Kemp_shocked")
  return lens({ 7.6, -12.4, 3.9 }, { 5.3, 11, 4.4 }, 64.5, 0.2, u, T)
end)
shot("s13 she came out", "tea", "Mum", function(t, u, d, T)                           -- FULL: the room turns gold
  away(DIN.Table, true); bow(false); doors(100 * ease((t + 0.22) / 0.3)); local a = 2.4 * t; local m = rig("Mum"); step(m, 5.4, 12.4 - a, a, 180, 0.55, with(near(52), { BF = -7 - 5 * ease((t - 0.45) / 0.3), HU = 6 })); face(m, "Mom_happy_talk_2")
  cake("hers41", "forty", 5.4, 10.5 - a, 1.5, T, { k = 0.86, glow = 0.45, range = 11, wind = 14 })
  return lens({ 5.4, 1.4, 3.9 }, { 5.45, 11.0, 3.6 }, 48, 0.1, u, T)
end)
shot("s14 forty-one", "tea", "Mum", function(t, u, d, T)                              -- INSERT: rings of yellow
  local z = 0.6 * (1 - out(t / 0.3)); cake("forty", "forty", 0, -0.2, 2.02 + z, T, { glow = 0.8, range = 11, wind = 18 * (1 - ease(t / 0.6)) }); away(DIN.Step, true); local m = rig("Mum"); put(m, 0, 2.95, 0, 180, { RA = { 58, -4 }, LA = { 58, -4 }, BF = 8 - 5 * ease((t - 0.5) / 0.4), HU = -4 }); face(m, "Mom_happy")
  face(put(rig("F1"), -2.7, 5.4, 0, 150, { RA = { 40, 0 }, LA = { 40, 0 }, HU = 4 }), "Boy_shock"); face(put(rig("N2"), 2.9, 7.6, 0, 200, {}), "Husband_glad")
  return lens({ 0, -5.6, 3.9 }, { 0, 1, 3.75 }, 44, 0.25, u, T, 1.5)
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
  local bad = 0; game:GetService("ContentProvider"):PreloadAsync(list, function(_, st) if st ~= Enum.AssetFetchStatus.Success then bad += 1 end end); if bad > 0 then warn("Candles: " .. bad .. " faces not loaded") end; task.wait(0.5)
end
local function look(cf, fov) M.held = { cf, fov }; cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = cf; cam.FieldOfView = fov
  if not hold then if _G.CAHold then _G.CAHold:Disconnect() end; hold = game:GetService("RunService").RenderStepped:Connect(function() cam.CameraType = Enum.CameraType.Scriptable; cam.CFrame = M.held[1]; cam.FieldOfView = M.held[2] end); _G.CAHold = hold end end
function M.frame(i)
  if not loaded then preload(); loaded = true end
  local T = i / FPS; local s = S[1]; for _, q in S do if math.ceil(q.t0 * FPS - 1e-4) <= i then s = q end end
  local t = math.max(0, T - s.t0); table.clear(used); OX = s.set == "street" and 300 or 100; if s.set ~= mooded then Moods.apply(s.set); mooded = s.set end
  for id, c in CAKE do if id ~= "cap" then c.used = false else c:PivotTo(CF(0, -300, 0)) end end; for _, n in { "Sling", "Sling band", "Card" } do local q = P:FindFirstChild(n); if q then q.CFrame = CF(0, -300, 0) end end
  away(DIN.Table, false); away(DIN.Step, false); doors(0); bow(true)
  if SHOT ~= s or M.last ~= i - 1 then SHOT = s; table.clear(SEEN) end; M.last = i; NEWFACE = false; local cf, vf = s.fn(t, t / s.d, s.d, T)
  for id, c in CAKE do if id ~= "cap" then local on = c.used; if c.on ~= on then c.on = on; c.root.Parent = on and P or nil end end end
  for n, q in RIG do if used[n] then settle(q); if q.away then q.away = nil; q.r.Parent = A end elseif not q.away then q.away = true; q.r.Parent = nil end end
  local cap = RIG.Baker and RIG.Baker.r:FindFirstChild("Wear ca_cap"); if cap then local off = s.set == "tea"; for _, d in cap:GetDescendants() do if d:IsA("BasePart") then d.Transparency = off and 1 or 0 end end end   -- indoors his cap is off his head
  local crown = RIG.Boy and RIG.Boy.r:FindFirstChild("Wear Head"); if crown then crown.Parent = RIG.Boy.r end
  local f = box("Fill", Vector3.one * 0.2, C(255, 255, 255)); f.Transparency = 1; local l = f:FindFirstChildOfClass("PointLight"); if not l then l = Instance.new("PointLight"); l.Color = C(255, 244, 230); l.Range = 13; l.Shadows = false; l.Parent = f end; l.Brightness = s.set == "street" and 0.3 or 0.32
  local h = RIG[s.who].r.Head.Position; f.Position = h + (cf.Position - h).Unit * math.min(4, (cf.Position - h).Magnitude * 0.7) + V(0, 1.2, 0)
  look(cf * CFrame.Angles(0, 0, rad(90)), math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))); M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.set) .. (NEWFACE and " newface" or "")
end
function M.tile(p, fov) look(M.view.cf * CFrame.Angles(rad(p), 0, 0), fov); return string.format("%.4f", M.view.vfov) end
function M.finish()
  if hold then hold:Disconnect(); hold = nil end; cam.CameraType = Enum.CameraType.Fixed; for m, h in HOME do m:PivotTo(h) end; bow(true)
  for _, c in CAKE do if typeof(c) == "Instance" then c:Destroy() else c.root:Destroy() end end; table.clear(CAKE); P:ClearAllChildren(); for _, q in RIG do q.r:Destroy() end; table.clear(RIG)
end
return M
