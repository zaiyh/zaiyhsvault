-- TERN BAY DOCK (Memory Shop set 4, 2026-12-26): quay wall, pier with lamps, harbour clock with moving hands, boats that rock,
-- the ONE empty mooring, fish market, net loft and the three fishermen's corner. Run: run_bay.py dock (needs MS_Kit boats).
-- Moving things: Sway_* models (pivot on the hinge); Boat_* models (WorldPivot at the waterline); ClockFace_* attribute Face
-- (hands HandH / HandM turn about it); PierLamp_1..4 (Glass + PointLight, off until a shot lights them).
-- @plots
local Lay = root:FindFirstChild("Layout"); local kit = game:GetService("ServerStorage").MS_Kit
if Lay then for _, c in Lay:GetChildren() do if c.Name:find("^Boat") or ({ Pier = 1, HarbourClock = 1, EmptyMooring = 1, NetLoft = 1, FishMarket = 1, BoatShed1 = 1, BoatShed2 = 1, Lighthouse = 1, Lantern = 1 })[c.Name] then c:Destroy() end end end
local S = reset("Dock"); local SP = M.SmoothPlastic
local plank, plankD, tar, rope, navyC = C(190, 152, 108), C(142, 104, 70), C(74, 60, 52), C(206, 182, 134), C(52, 84, 108)
local qy = gy(41, 4)
local function sway(name, parent, hinge) local m = G("Sway_" .. name, parent); m:SetAttribute("Hinge", hinge); return m end
local function hang(m) m.WorldPivot = m:GetAttribute("Hinge") end
local function rod(p, name, a, b, d, col) local q = P(p, name, V(d, d, (b - a).Magnitude), CFrame.lookAt((a + b) / 2, b), col); q.CastShadow = d > 0.12; return q end
-- quay wall: big blocks with modelled joints, coping, rings, steps down
local qw = G("QuayWall", S)
for x = -104, 160, 6 do
  P(qw, "Coping", V(5.94, 0.7, 2.6), CF(W(x, 0.4, qy - 0.05)), x % 12 == 0 and C(206, 200, 188) or C(196, 190, 178))
  for r = 0, 2 do P(qw, "Block", V(5.9, 1.7, 1.6), CF(W(x + (r % 2) * 3, 0.5, qy - 1.3 - r * 1.75)), ({ C(150, 146, 138), C(162, 157, 148), C(142, 140, 134) })[(x // 6 + r) % 3 + 1]) end
  if x % 24 == 0 then cyl(qw, "Bollard", 1.0, 1.3, CF(W(x, 2.6, qy + 0.65)), tar); cyl(qw, "BollardCap", 1.35, 0.3, CF(W(x, 2.6, qy + 1.4)), tar) end
end
-- pier: planks laid across, stringers, piles with caps, a T head
local pr = G("Pier", S)
local function deck(x0, x1, z0, z1)
  local i = 0; for z = z0 + 0.5, z1 - 0.4, 1.0 do i += 1; P(pr, "Plank", V(x1 - x0 + ((i * 7) % 3) * 0.12, 0.34, 0.93), CF(W((x0 + x1) / 2, z, qy - 0.17)), ({ plank, C(180, 142, 98), C(200, 164, 120), C(172, 136, 96) })[(i * 5) % 4 + 1]) end
  for _, x in { x0 + 0.5, x1 - 0.5 } do P(pr, "Stringer", V(0.7, 0.9, z1 - z0), CF(W(x, (z0 + z1) / 2, qy - 0.8)), plankD) end
  P(pr, "KerbW", V(0.4, 0.4, z1 - z0), CF(W(x0 + 0.15, (z0 + z1) / 2, qy + 0.2)), plankD); P(pr, "KerbE", V(0.4, 0.4, z1 - z0), CF(W(x1 - 0.15, (z0 + z1) / 2, qy + 0.2)), plankD)
end
deck(36, 46, -72, 0); deck(26, 56, -84, -72)
for z = -5, -72, -9.5 do for _, x in { 35.8, 46.2 } do cyl(pr, "Pile", 1.0, 20, CF(W(x, z, qy - 8.6)), tar); cyl(pr, "PileCap", 1.12, 0.25, CF(W(x, z, qy + 1.5)), C(226, 220, 204)); for r = 0, 2 do cyl(pr, "PileRope", 1.08, 0.14, CF(W(x, z, qy + 0.6 + r * 0.16)), rope) end end; P(pr, "Cross", V(10, 0.6, 0.6), CF(W(41, z, qy - 1.4)), plankD) end
for _, q in { { 26.5, -83.5 }, { 41, -83.8 }, { 55.5, -83.5 }, { 26.5, -72.5 }, { 55.5, -72.5 } } do cyl(pr, "Pile", 1.0, 20, CF(W(q[1], q[2], qy - 8.6)), tar); cyl(pr, "PileCap", 1.12, 0.25, CF(W(q[1], q[2], qy + 1.5)), C(226, 220, 204)) end
for i, z in { -12, -29, -46, -63 } do                          -- lamps on the east side, lit one after another in s27
  local m = G("PierLamp_" .. i, pr); local c = CF(W(45.6, z, qy)); cyl(m, "Post", 0.34, 8, c * CF(0, 4, 0), navyC); cyl(m, "Foot", 0.8, 0.5, c * CF(0, 0.25, 0), navyC); P(m, "Arm", V(1.7, 0.16, 0.16), c * CF(0.75, 7.8, 0), navyC); rod(m, "Brace", (c * CF(0.1, 6.9, 0)).Position, (c * CF(1.1, 7.7, 0)).Position, 0.12, navyC)
  local g = cyl(m, "Glass", 0.72, 0.8, c * CF(1.4, 7.1, 0), C(238, 230, 206)); cyl(m, "Shade", 1.3, 0.2, c * CF(1.4, 7.6, 0), navyC); cyl(m, "Ring", 0.8, 0.1, c * CF(1.4, 6.68, 0), brass, M.Metal); local l = light(g, C(255, 206, 134), 1.6, 20); l.Enabled = false; g.CastShadow = false
end
local cl = G("PierClutter", pr)
local function pot(c) P(cl, "PotBase", V(1.9, 0.12, 1.4), c * CF(0, 0.06, 0), plankD); for _, z in { -0.65, 0, 0.65 } do for k = 0, 5 do local a, b = k * math.pi / 6, (k + 1) * math.pi / 6; rod(cl, "Hoop", (c * CF(math.cos(a) * 0.92, 0.1 + math.sin(a) * 1.05, z)).Position, (c * CF(math.cos(b) * 0.92, 0.1 + math.sin(b) * 1.05, z)).Position, 0.1, plank) end end
  for k = 1, 5 do local a = k * math.pi / 6; for _, z in { -0.33, 0.33 } do rod(cl, "Net", (c * CF(math.cos(a) * 0.9, 0.1 + math.sin(a) * 1.02, z - 0.33)).Position, (c * CF(math.cos(a - 0.5) * 0.9, 0.1 + math.sin(a - 0.5) * 1.02, z + 0.33)).Position, 0.05, C(70, 112, 112)); rod(cl, "Net", (c * CF(math.cos(a) * 0.9, 0.1 + math.sin(a) * 1.02, z + 0.33)).Position, (c * CF(math.cos(a - 0.5) * 0.9, 0.1 + math.sin(a - 0.5) * 1.02, z - 0.33)).Position, 0.05, C(70, 112, 112)) end end end
local function coil(p, c, r) for i = 0, 2 do local n = 14; for k = 0, n - 1 do local a, b = k / n * 2 * math.pi, (k + 1) / n * 2 * math.pi; local q = r - i * 0.14; rod(p, "Coil", (c * CF(math.cos(a) * q, 0.1 + i * 0.15, math.sin(a) * q)).Position, (c * CF(math.cos(b) * q, 0.1 + i * 0.15, math.sin(b) * q)).Position, 0.17, rope) end end end
for _, q in { { 37.6, -66, 0, 20 }, { 37.7, -63.6, 0, -8 }, { 37.65, -64.8, 1.2, 6 }, { 44.4, -22, 0, 80 }, { 37.6, -20, 0, 4 } } do pot(CF(W(q[1], q[2], qy + q[3])) * A(0, rad(q[4]), 0)) end
coil(cl, CF(W(38, -69.4, qy)), 0.9); coil(cl, CF(W(44.3, -41, qy)), 0.85); coil(cl, CF(W(44.4, -4, qy)), 0.9)
-- net drying rack at the shore end: posts, rail, a draped net with floats
local function netOver(par, a, b, drop, sag)                 -- a net hung over a rail from a to b
  local n = math.floor((b - a).Magnitude / 0.7); local side = (b - a).Unit:Cross(V(0, 1, 0)); local function at2(i, j) local p = a:Lerp(b, i / n); return p - V(0, j * drop / 6, 0) + side * (0.25 + 0.1 * math.sin(i * 1.7 + j)) + V(0, -sag * math.sin(i / n * math.pi) * j / 6, 0) end
  for i = 0, n do for j = 0, 5 do if i < n then rod(par, "Mesh", at2(i, j), at2(i + 1, j + 1), 0.05, C(64, 118, 118)) end; if i > 0 then rod(par, "Mesh", at2(i, j), at2(i - 1, j + 1), 0.05, C(64, 118, 118)) end end end
  for i = 0, n, 2 do ball(par, "Float", 0.42, CF(at2(i, 6)), C(236, 176, 84)) end
end
local rk = G("NetRack", S)
do local a, b = W(30.5, 5.5, qy + 6), W(30.5, 14, qy + 6); for _, p in { a, b } do cyl(rk, "RackPost", 0.36, 6.4, CF(p - V(0, 3, 0)), plankD) end; rod(rk, "RackRail", a, b, 0.24, plankD); netOver(rk, a, b, 4.4, 0.3) end
-- harbour clock: stone tower with modelled courses, four faces, hands that turn
do
  local m = G("HarbourClock", S); local b = CF(W(CLOCK[1], CLOCK[2], qy)); P(m, "Foot", V(7, 1.4, 7), b * CF(0, 0.7, 0), C(150, 146, 138)); P(m, "Shaft", V(5.4, 17, 5.4), b * CF(0, 9, 0), C(214, 207, 192))
  for y = 2.4, 16.5, 1.4 do P(m, "Joint", V(5.46, 0.07, 5.46), b * CF(0, y, 0), C(178, 171, 156)) end
  for _, x in { -2.7, 2.7 } do for _, z in { -2.7, 2.7 } do for y = 1.9, 16.6, 1.4 do P(m, "Quoin", V(1.0 - (y // 1.4 % 2) * 0.25, 1.24, 1.0 - ((y // 1.4 + 1) % 2) * 0.25), b * CF(x, y + 0.6, z), C(234, 228, 212)) end end end
  P(m, "HeadSill", V(8, 0.6, 8), b * CF(0, 17.6, 0), C(234, 228, 212)); P(m, "Head", V(7.2, 7, 7.2), b * CF(0, 21.3, 0), C(92, 132, 156)); P(m, "HeadTop", V(8.2, 0.7, 8.2), b * CF(0, 25.1, 0), C(234, 228, 212))
  for i = 0, 5 do local s = 7.4 - i * 1.25; P(m, "Roof", V(s, 0.9, s), b * CF(0, 25.8 + i * 0.85, 0), i % 2 == 0 and slate or C(76, 82, 94)) end; P(m, "Vane", V(0.16, 2.6, 0.16), b * CF(0, 31.5, 0), brass, M.Metal); P(m, "VaneFish", V(1.8, 0.5, 0.12), b * CF(0, 32.4, 0), brass, M.Metal)
  for a = 0, 3 do
    local c = b * A(0, a * math.pi / 2, 0) * CF(0, 21.3, -3.62); local f = G("ClockFace_" .. a, m); f:SetAttribute("Face", c * CF(0, 0, -0.3))
    cyl(f, "Rim", 6.3, 0.3, c * A(rad(90), 0, 0), brass, M.Metal); cyl(f, "Dial", 5.8, 0.42, c * A(rad(90), 0, 0), C(250, 246, 232))
    for k = 0, 11 do P(f, "Tick", V(k % 3 == 0 and 0.34 or 0.18, k % 3 == 0 and 0.8 or 0.5, 0.06), c * A(0, 0, k * math.pi / 6) * CF(0, 2.35, -0.23), C(40, 46, 58)) end
    P(f, "HandH", V(0.42, 1.7, 0.08), c * CF(0, 0.6, -0.28), C(40, 46, 58)); P(f, "HandM", V(0.28, 2.6, 0.08), c * CF(0, 1.1, -0.34), C(40, 46, 58)); ball(f, "Boss", 0.5, c * CF(0, 0, -0.3), brass, M.Metal)
  end
  local bell = sway("Bell", m, b * CF(-4.4, 17.0, 0)); P(m, "BellArm", V(1.8, 0.3, 0.3), b * CF(-3.6, 17.1, 0), iron); cyl(bell, "BellTop", 0.9, 0.7, b * CF(-4.4, 16.4, 0), brass, M.Metal); cyl(bell, "BellMid", 1.3, 0.7, b * CF(-4.4, 15.8, 0), brass, M.Metal); cyl(bell, "BellLip", 1.7, 0.25, b * CF(-4.4, 15.4, 0), brass, M.Metal); ball(bell, "Clapper", 0.4, b * CF(-4.4, 15.1, 0), iron); hang(bell)
end
-- boats: ours, from Blender. Front (bow) is +Z of the model = plan north, so a bow to sea turns half round
local function boat(i, kind, x, z, deg, hull, trim)
  local m = kit[kind]:Clone(); m.Name = "Boat_" .. i; local tr = kind == "Trawler"
  for _, d in m:GetChildren() do d.CastShadow = true; if d.Name == "cream" then d.Color = hull elseif d.Name == "darkwood" and trim then d.Color = trim elseif d.Name == "wood" then d.Material = SP; d.Color = plank elseif d.Name == "flour" and tr then d.Color = C(242, 240, 232) elseif d.Material == M.Fabric or d.Material == M.Wood then d.Material = SP end end
  m.WorldPivot = CF(0, tr and 2.0 or 0.75, 0); m.Parent = S; local c = CF(W(x, z, 0)) * A(0, rad(deg), 0); m:PivotTo(c); m:SetAttribute("Home", c); return m
end
local hulls = { C(172, 204, 226), white, C(150, 196, 176), C(240, 224, 168), C(84, 130, 160), C(238, 236, 226) }
boat(1, "Rowboat", 50.6, -14, 180, hulls[1]); boat(2, "Rowboat", 50.8, -32, 184, hulls[2]); boat(3, "Rowboat", 50.6, -56, 177, hulls[4]); boat(4, "Rowboat", 31.2, -14, 182, hulls[3]); boat(5, "Rowboat", 31.0, -58, 178, hulls[5])
boat(6, "Trawler", 41, -96, 90, C(58, 128, 132)); boat(7, "Rowboat", -12, -5, 96, hulls[6]); boat(8, "Rowboat", 4, -5.5, 86, hulls[1]); boat(9, "Trawler", 84, -20, 96, C(64, 98, 134)); boat(10, "Rowboat", 118, -8, 84, hulls[3])
boat(11, "Trawler", -58, -52, 66, C(214, 196, 150)); boat(12, "Rowboat", -34, -26, 120, hulls[2]); boat(13, "Rowboat", 74, -62, 30, hulls[4]); boat(14, "Rowboat", 96, -46, 200, hulls[1])
for _, q in { { 46, -14, 50, -9 }, { 46, -32, 50, -27 }, { 46, -56, 50, -51 }, { 36, -14, 31.6, -9 }, { 36, -58, 31.4, -53 } } do rod(S, "Mooring", W(q[1], q[2], qy + 0.8), W(q[3], q[4], 1.9), 0.09, rope) end
do -- the empty mooring: a bare post with a loose rope trailing in the water, a gap big enough for a boat
  local m = G("EmptyMooring", S); local c = CF(W(35.4, -37, qy)); cyl(m, "Post", 1.0, 5, c * CF(0, -0.2, 0), tar); cyl(m, "PostCap", 1.15, 0.25, c * CF(0, 2.4, 0), C(226, 220, 204)); for r = 0, 3 do cyl(m, "Turn", 1.12, 0.16, c * CF(0, 1.4 + r * 0.17, 0), rope) end
  local t = sway("LooseRope", m, c * CF(0, 1.4, 0)); local pts = { V(0.5, 1.4, 0), V(1.0, 0.2, 0.3), V(1.4, -2, 0.5), V(1.7, -4.2, 0.7), V(2.6, -5.1, 1.2), V(3.8, -5.15, 1.0), V(5.0, -5.15, 1.7), V(6.0, -5.15, 1.3) }; for i = 1, #pts - 1 do rod(t, "Rope", c * pts[i], c * pts[i + 1], 0.16, rope); ball(t, "RopeJoint", 0.16, CF(c * pts[i]), rope) end; hang(t)
end
-- buildings on the quay: boarded walls, big doors, signs
local by = {}; for _, p in PLOTS do by[p.name] = p end
local function loft(name, col, text, open)
  local p = by[name]; local b = plotCF(p); local m = G(name, S); local w, d, h, f = p.w, p.d, p.h, -p.d / 2; P(m, "Body", V(w, h, d), b * CF(0, h / 2, 0), col)
  for x = -w / 2 + 1, w / 2 - 1, 1.1 do for _, s in { f - 0.02, -f + 0.02 } do P(m, "BoardLine", V(0.07, h, 0.07), b * CF(x, h / 2, s), C(math.floor(col.R * 215), math.floor(col.G * 215), math.floor(col.B * 215))) end end
  for _, x in { -w / 2, w / 2 } do for _, z in { f, -f } do P(m, "Corner", V(0.55, h, 0.55), b * CF(x, h / 2, z), white) end end
  local rise = 4.5; Wd(m, "RoofF", V(w + 1, rise, d / 2 + 0.6), b * CF(0, h + rise / 2, -d / 4 - 0.3), slate); Wd(m, "RoofB", V(w + 1, rise, d / 2 + 0.6), b * CF(0, h + rise / 2, d / 4 + 0.3) * A(0, math.pi, 0), slate); P(m, "Fascia", V(w + 1.1, 0.45, 0.25), b * CF(0, h, f - 0.55), white)
  for _, s in { -1, 1 } do local c = b * CF(s * 1.9, 0, f - 0.15); P(m, "BigDoor", V(3.7, 7, 0.25), c * CF(0, 3.5, 0), navyC); for _, y in { 0.9, 6.2 } do P(m, "DoorBar", V(3.6, 0.5, 0.12), c * CF(0, y, -0.18), white) end; rod(m, "DoorBrace", (c * CF(-1.6, 1.1, -0.2)).Position, (c * CF(1.6, 6.0, -0.2)).Position, 0.36, white) end
  sign(m, text, V(math.min(w - 2, 10), 1.5, 0.25), b * CF(0, 8.4, f - 0.2), C(38, 62, 84), C(248, 238, 208)); return m, b, f
end
local nl, nb, nf = loft("NetLoft", C(186, 206, 212), "NET LOFT"); loft("BoatShed1", C(224, 214, 190), "BOATS"); loft("BoatShed2", C(196, 214, 200), "REPAIRS")
do -- fish market: roof on posts, tables with ice and fish, scales, crates
  local p = by.FishMarket; local b = plotCF(p); local m = G("FishMarket", S); for x = -18, 18, 9 do for _, z in { -5, 5 } do P(m, "MPost", V(0.6, 7, 0.6), b * CF(x, 3.5, z), white) end end; Wd(m, "MRoof", V(42, 3.6, 7), b * CF(0, 8.8, -3.5), slate); Wd(m, "MRoof", V(42, 3.6, 7), b * CF(0, 8.8, 3.5) * A(0, math.pi, 0), slate); P(m, "MBeam", V(41, 0.6, 0.6), b * CF(0, 7, -5), white); sign(m, "FISH MARKET", V(13, 1.6, 0.25), b * CF(0, 6.6, -5.5), C(38, 62, 84), C(248, 238, 208))
  for x = -14, 14, 7 do local c = b * CF(x, 0, -1); P(m, "MTable", V(5, 0.25, 2.6), c * CF(0, 2.8, 0), C(206, 220, 226)); P(m, "MFront", V(4.8, 2.6, 2.2), c * CF(0, 1.35, 0), C(120, 160, 180)); for i = 0, 5 do P(m, "Fish", V(1.1, 0.22, 0.4), c * CF(-1.7 + (i % 3) * 1.6, 3.05, -0.6 + (i // 3) * 1.1) * A(0, i * 0.4, 0), i % 2 == 0 and C(160, 184, 196) or C(198, 206, 206)) end end
end
-- the fishermen's corner in front of the net loft: three crates to sit on, the net over its rail, lamp, floats, pots
do
  local m = G("Corner", S); local c = CF(W(84, 8, qy))
  for i, x in { -5.2, 0, 5.2 } do local k = c * CF(x, 0, 0.6); P(m, "SeatCrate", V(2.2, 1.7, 1.7), k * CF(0, 0.85, 0), C(196, 156, 106)); for _, y in { 0.3, 0.85, 1.4 } do P(m, "SeatSlat", V(2.28, 0.36, 1.78), k * CF(0, y, 0), ({ C(210, 170, 118), C(200, 160, 110), C(214, 176, 126) })[i]) end end
  local a, b = (c * CF(-8, 2.5, -3.2)).Position, (c * CF(8, 2.5, -3.2)).Position; for u = 0, 1, 0.25 do cyl(m, "RailPost", 0.3, 2.6, CF(a:Lerp(b, u) - V(0, 1.25, 0)), plankD) end; rod(m, "Rail", a, b, 0.24, plankD); netOver(m, a, b, 2.2, 0.1)
  local k = c * CF(-8.6, 0, 2); cyl(m, "LampPost", 0.32, 8.4, k * CF(0, 4.2, 0), navyC); P(m, "LampArm", V(2.4, 0.16, 0.16), k * CF(1.1, 8.2, 0), navyC); local s = sway("CornerLamp", m, k * CF(2.2, 8.1, 0)); P(s, "Chain", V(0.06, 0.8, 0.06), k * CF(2.2, 7.7, 0), iron); cyl(s, "Shade", 1.4, 0.22, k * CF(2.2, 7.2, 0), navyC); local g = cyl(s, "Glass", 0.75, 0.8, k * CF(2.2, 6.7, 0), C(238, 230, 206)); g.CastShadow = false; light(g, C(255, 206, 134), 2.0, 22).Enabled = false; hang(s)
  for i, q in { { 8.6, 1.6 }, { 9.6, 0.2 }, { 8.9, -1.4 } } do ball(m, "BigFloat", 1.5 - i * 0.15, c * CF(q[1], 0.7, q[2]), ({ C(236, 176, 84), C(120, 176, 190), C(240, 236, 220) })[i]) end; coil(m, c * CF(-2.6, 0, 2.2), 0.8); coil(m, c * CF(2.7, 0, 2.4), 0.7)
  P(m, "Mug", V(0.4, 0.45, 0.4), c * CF(2.6, 0.24, -0.3), C(172, 204, 226)); cyl(m, "Flask", 0.45, 1.1, c * CF(2.1, 0.55, 0), C(86, 126, 120))
end
do -- lighthouse: white tower, blue bands, gallery, lantern
  local x, z = LIGHTHOUSE[1], LIGHTHOUSE[2]; local b = CF(W(x, z, gy(x, z))); local m = G("Lighthouse", S)
  for i = 0, 7 do cyl(m, "Tower", 10 - i * 0.55, 4.3, b * CF(0, 2.1 + i * 4.2, 0), i % 3 == 1 and C(84, 130, 164) or C(246, 244, 236)) end; cyl(m, "Gallery", 8.6, 0.6, b * CF(0, 34, 0), navyC); for a = 0, 330, 30 do P(m, "RailBar", V(0.16, 1.7, 0.16), b * A(0, rad(a), 0) * CF(0, 35, -4), navyC) end; cyl(m, "LanternRoom", 4.8, 4.2, b * CF(0, 36.4, 0), C(255, 240, 200)); for a = 0, 315, 45 do P(m, "LanternBar", V(0.2, 4.2, 0.2), b * A(0, rad(a), 0) * CF(0, 36.4, -2.45), navyC) end; for i = 0, 3 do cyl(m, "LanternRoof", 6 - i * 1.5, 0.8, b * CF(0, 38.8 + i * 0.75, 0), navyC) end
end
return ("Tern Bay dock: quay %.2f, %d instances"):format(qy, #S:GetDescendants())
