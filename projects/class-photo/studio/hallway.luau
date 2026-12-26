local old = workspace:FindFirstChild("SET_HALLWAY"); if old then old:Destroy() end
OX = 200
local root = G("SET_HALLWAY"); root.Parent = nil
local HE, HW, HS, HN, HH = 7, -7, -14, 44, 12
CREAM, LINECOL = C(204, 180, 138), C(198, 174, 133)   -- a shade deeper than the classroom: his dark coat fills these shots
local TEAL, SAND = C(104, 143, 146), C(200, 182, 142)
local sh = G("Shell", root)
for i = 0, 6 do for j = 0, 28 do B(sh, "Tile", HW + 1 + i * 2, HS + 1 + j * 2, -0.4, 1.97, 1.97, 0.4, (i + j) % 2 == 0 and SAND or TEAL) end; if i % 3 == 2 then task.wait() end end
for _, s in { -1, 1 } do for i = 0, 6 do for j = 0, 5 do B(sh, "Tile", s * (8 + i * 2), HS + 1 + j * 2, -0.4, 1.97, 1.97, 0.4, (i + j) % 2 == 0 and SAND or TEAL) end end end
B(sh, "Floor under", 0, 15, -0.7, 42, 58, 0.3, DARK)
B(sh, "ceiling", 0, (HS + HN) / 2, HH, 14, HN - HS, 0.5, CEIL); for _, x in { -14, 14 } do B(sh, "crossing corridor ceiling", x, HS + 6, HH, 14, 12, 0.5, CEIL) end
for k = 0, 7 do B(sh, "ceiling beam", 0, 0.5 + k * 6, HH - 0.6, 14, 0.7, 0.6, RAIL, M.Wood) end
-- photo wall (east): classroom door at y -2..2, photos y 8.8..22.4
B(sh, "photo wall", HE + 0.3, 23, 0, 0.6, 42, HH, CREAM); B(sh, "door head", HE + 0.3, 0, 7.5, 0.6, 4, HH - 7.5, CREAM); panel(sh, "y", 2.3, HN, HE, -1, 1.7); B(sh, "Picture rail", HE - 0.08, 23, 9.4, 0.16, 42, 0.22, RAIL, M.Wood)
do local d = G("ClassroomDoor", root); B(d, "classroom door", HE + 0.3, 0, 0, 0.4, 4, 7.5, C(78, 128, 120)); for _, y in { -2.1, 2.1 } do B(d, "Door frame", HE + 0.1, y, 0, 0.8, 0.3, 7.7, RAIL, M.Wood) end; B(d, "Door frame", HE + 0.1, 0, 7.5, 0.8, 4.6, 0.35, RAIL, M.Wood)
  B(d, "Door glass frame", HE + 0.06, 0, 4.2, 0.1, 2.5, 2.6, RAIL, M.Wood); B(d, "Door glass", HE + 0.02, 0, 4.4, 0.06, 2.1, 2.2, C(255, 232, 178)); for _, y in { -0.9, 0.9 } do B(d, "Door panel", HE + 0.06, y, 0.7, 0.08, 1.3, 2.6, C(62, 104, 98)) end; ball(d, "Door knob", 0.28, 0.28, 0.28, CF(at(HE - 0.1, 1.6, 3.5)), BRASS, M.Metal)
  local s = B(d, "Class sign", HE - 0.1, 0, 8.3, 0.12, 3.4, 0.9, C(70, 116, 150)); label(gui(s, N.Left, 70), "CLASS FOUR", 0.5, 0.5, 0.9, 0.8, C(252, 232, 170), Enum.Font.GothamBlack) end
-- far end (north): double doors with light behind, clock, trophy shelf
B(sh, "end wall", 0, HN + 0.3, 0, 14, 0.6, HH, CREAM); panel(sh, "x", HW, HE, HN, -1, 1.7)
for _, x in { -1.6, 1.6 } do B(root, "End door", x, HN - 0.1, 0, 3.1, 0.3, 7.4, C(78, 128, 120)); B(root, "End door glass", x, HN - 0.28, 3.6, 1.9, 0.08, 3, C(255, 236, 190)); B(root, "Push bar", x, HN - 0.36, 3.1, 2.4, 0.16, 0.18, BRASS, M.Metal); B(root, "End door frame", x * 2.05, HN - 0.1, 0, 0.3, 0.5, 7.7, RAIL, M.Wood) end; B(root, "End door frame", 0, HN - 0.1, 7.4, 6.9, 0.5, 0.35, RAIL, M.Wood)
-- crossing corridor (south)
B(sh, "Roof cap", 0, HS - 0.75, 11.2, 44, 1.3, 1.9, DARK); B(sh, "Cornice", 0, HS + 0.16, 11.58, 41.9, 0.32, 0.4, RAIL, M.Wood)   -- daylight leaked through the wall-to-ceiling joint
for _, x in { HE - 0.14, HW + 0.14 } do B(sh, "Cornice", x, (HN + 3) / 2, 11.6, 0.28, HN - 3.2, 0.38, RAIL, M.Wood) end
B(sh, "crossing corridor wall", 0, HS - 0.3, 0, 42, 0.6, HH, CREAM); panel(sh, "x", -21, 21, HS, 1, 2.2)
for _, s in { -1, 1 } do B(sh, "crossing corridor side", s * 14, HS + 12.3, 0, 14, 0.6, HH, CREAM); B(sh, "crossing corridor end", s * 21.3, HS + 6, 0, 0.6, 12.6, HH, CREAM); B(sh, "Corner post", s * 7.05, HS + 12.2, 0, 0.5, 0.9, HH, RAIL, M.Wood) end
do local nb = B(root, "Notice board", -1, HS + 0.12, 4, 9, 0.2, 3.8, C(190, 140, 86)); for k = 0, 7 do local p = B(root, "Notice", -4.4 + (k % 4) * 2.2, HS + 0.26, 4.3 + math.floor(k / 4) * 1.75, 1.6, 0.05, 1.4, ({ PAPER, C(250, 220, 140), C(170, 206, 220) })[k % 3 + 1]); drawing(gui(p, N.Front, 60), k + 2) end
  local s = B(root, "Notice sign", -1, HS + 0.14, 8.2, 6, 0.12, 0.9, C(70, 116, 150)); label(gui(s, N.Front, 60), "SCHOOL NEWS", 0.5, 0.5, 0.9, 0.8, C(252, 232, 170), Enum.Font.GothamBlack) end
do local g = ball(root, "Corridor lamp", 1.2, 1.1, 1.2, CF(at(0, -8, 10)), C(236, 186, 110), M.Neon); g.CastShadow = false; light(g, C(255, 204, 136), 0.8, 22); cyl(root, "Lamp rod", 0.1, 1.6, CF(at(0, -8, 11.2)), BRASS, M.Metal) end
-- window wall (west): high windows
B(sh, "window wall", HW - 0.3, 21, 0, 0.6, 46, 6.5, CREAM); B(sh, "window wall top", HW - 0.3, 21, 10.5, 0.6, 46, 1.5, CREAM); panel(sh, "y", -2, HN, HW, 1, 3.4)
for i = 0, 4 do B(sh, "pier", HW - 0.3, HS + 12 + i * 11.4, 6.5, 0.6, 1.6, 4, CREAM) end
for i = 0, 3 do local m = HS + 12 + 5.7 + i * 11.4; local g = B(sh, "pane", HW - 0.4, m, 6.5, 0.06, 9.9, 4, C(214, 236, 246)); g.Transparency = 0.9; g.CastShadow = false; B(sh, "Sill", HW + 0.1, m, 6.4, 0.7, 10.2, 0.16, PAPER); for j = 1, 4 do B(sh, "Mullion", HW - 0.3, m - 4.95 + j * 1.98, 6.5, 0.18, 0.16, 4, PAPER) end; B(sh, "Glazing bar", HW - 0.3, m, 8.5, 0.18, 9.9, 0.14, PAPER) end
-- lamps on chains: each a model whose pivot is the ceiling hook, so it can sway
local lamps = G("Lamps", root)
for k, y in { 4, 16, 28, 40 } do local l = G("Lamp" .. k, lamps); for j = 0, 5 do B(l, "Chain", 0, y, HH - 0.5 - j * 0.42, 0.1 + (j % 2) * 0.08, 0.18 - (j % 2) * 0.08, 0.4, IRON, M.Metal) end
  cyl(l, "Shade", 2.1, 0.22, CF(at(0, y, 9.25)), C(70, 122, 116), M.Metal); cyl(l, "Shade top", 1.3, 0.4, CF(at(0, y, 9.5)), C(70, 122, 116), M.Metal); cyl(l, "Shade rim", 2.2, 0.08, CF(at(0, y, 9.13)), BRASS, M.Metal); local g = ball(l, "Bulb", 0.9, 0.8, 0.9, CF(at(0, y, 8.95)), C(236, 186, 110), M.Neon); g.CastShadow = false; light(g, C(255, 204, 136), 0.8, 17); l.WorldPivot = CF(at(0, y, HH)) end
-- the five class photos, newest (last year) first
local HALL = { 10, 12.8, 15.6, 18.4, 21.2 }
local AGE = { 0, 0.2, 0.42, 0.62, 0.85 }
for i, y in HALL do local f = G("HallPhoto" .. i, root); local old, z = AGE[i], 3.15; local wood = WOOD:Lerp(DWOOD, old)
  B(f, "Frame back", HE - 0.08, y, z - 0.96, 0.12, 2.6, 1.95, C(12, 11, 12)); B(f, "hall photo " .. i, HE - 0.16, y, z - 0.85, 0.05, 2.4, 1.7, C(214, 200, 172):Lerp(C(214, 178, 110), old))
  for _, q in { { 0, 0.92, 2.7, 0.14 }, { 0, -0.92, 2.7, 0.14 }, { 1.27, 0, 0.14, 1.96 }, { -1.27, 0, 0.14, 1.96 } } do P(f, "Frame", V(0.2, q[4], q[3]), CF(at(HE - 0.16, y + q[1], z + q[2])), wood, M.Wood) end
  for _, s in { -1, 1 } do P(f, "Wire", V(0.04, 0.04, 0.82), CF(at(HE - 0.12, y + s * 0.36, 4.3)) * CFrame.Angles(rad(-s * 28), 0, 0), IRON, M.Metal) end; f.WorldPivot = CF(at(HE - 0.1, y, 4.5))
  ball(root, "Photo hook", 0.16, 0.2, 0.16, CF(at(HE - 0.1, y, 4.5)), BRASS, M.Metal); local pl = B(root, "Year plate", HE - 0.1, y, 1.88, 0.08, 1.1, 0.24, BRASS:Lerp(C(120, 90, 50), old * 0.6), M.Metal); label(gui(pl, N.Left, 120), ({ "LAST YEAR", "2 YEARS AGO", "3 YEARS AGO", "4 YEARS AGO", "5 YEARS AGO" })[i], 0.5, 0.5, 0.92, 0.86, C(50, 34, 20), Enum.Font.GothamBold) end
do local s = B(root, "OUR CLASSES sign", HE - 0.1, 15.6, 6.2, 0.18, 9, 1.4, C(58, 104, 92)); B(root, "Sign edge", HE - 0.06, 15.6, 6.08, 0.14, 9.3, 1.64, BRASS, M.Metal); label(gui(s, N.Left, 60), "OUR CLASSES", 0.5, 0.5, 0.92, 0.84, C(252, 232, 170), Enum.Font.GothamBlack) end
-- photo day: a thin fairy-light wire over the newest photos only (shots 9-14); it hangs between the photo hooks
do local fw = G("FairyLights", root); for _, y0 in { 7.2, 10, 12.8 } do for j = 0, 21 do local u = j / 22; local v = (j + 1) / 22
  local p, q = at(HE - 0.24, y0 + 2.8 * u, 5.15 - 3 * u * (1 - u)), at(HE - 0.24, y0 + 2.8 * v, 5.15 - 3 * v * (1 - v))
  local b = P(fw, "Bead", V(0.055, 0.055, 0.055), CF(p + V(0, j % 2 * 0.09 - 0.045, 0)), C(255, 240, 200), M.Neon, Enum.PartType.Ball); b.CastShadow = false
  local w = P(fw, "Wire", V(0.016, 0.016, (q - p).Magnitude), CFrame.lookAt((p + q) / 2, q), C(160, 134, 90)); w.CastShadow = false end end end
-- past the photos: a glass cabinet of cups, pictures; before them: a fire bucket hook and an umbrella stand
do local cb = G("Cabinet", root); B(cb, "Case", HE - 0.7, 31, 0, 1.3, 7, 3, DWOOD, M.Wood); B(cb, "Case top", HE - 0.7, 31, 3, 1.5, 7.2, 0.2, WOOD, M.Wood); for k = 0, 2 do B(cb, "Case door", HE - 1.38, 28.7 + k * 2.3, 0.3, 0.08, 2.1, 2.5, WOOD, M.Wood); ball(cb, "Knob", 0.16, 0.16, 0.16, CF(at(HE - 1.46, 29.5 + k * 2.3, 1.7)), BRASS, M.Metal) end
  for k = 0, 4 do local c = CF(at(HE - 0.7, 28.4 + k * 1.3, 3.2)); local s = 0.8 + (k % 2) * 0.35; cyl(cb, "Cup foot", 0.5 * s, 0.24, c * CF(0, 0.12, 0), DARK); cyl(cb, "Cup stem", 0.14, 0.4 * s, c * CF(0, 0.24 + 0.2 * s, 0), BRASS, M.Metal); ball(cb, "Cup bowl", 0.66 * s, 0.9 * s, 0.66 * s, c * CF(0, 0.24 + 0.8 * s, 0), BRASS, M.Metal); for _, o in { -1, 1 } do cyl(cb, "Cup handle", 0.36 * s, 0.07, c * CF(0, 0.3 + 0.8 * s, o * 0.4 * s) * CFrame.Angles(0, 0, rad(90)), BRASS, M.Metal) end end end
for k = 0, 2 do local p = B(root, "Hall painting", HE - 0.05, 28 + k * 4.4, 5.6, 0.06, 3, 2.3, PAPER); drawing(gui(p, N.Left, 60), k + 1) end
-- lockers, bench with bags, radiator, mop bucket along the window wall
local lk = G("Lockers", root); local LC = { C(214, 150, 60), C(84, 140, 146), C(222, 184, 96) }
for k = 0, 7 do local y = 24.75 + k * 1.5; B(lk, "Locker", HW + 0.8, y, 0.3, 1.5, 1.46, 5.6, LC[k % 3 + 1]); B(lk, "Locker door", HW + 1.58, y, 0.42, 0.08, 1.3, 5.36, LC[k % 3 + 1]:Lerp(PAPER, 0.14)); for j = 0, 3 do B(lk, "Vent", HW + 1.64, y, 4.7 + j * 0.2, 0.04, 0.8, 0.08, LC[k % 3 + 1]:Lerp(DARK, 0.6)) end; B(lk, "Latch", HW + 1.68, y + 0.45, 2.9, 0.1, 0.12, 0.5, IRON, M.Metal); local n = B(lk, "Number", HW + 1.65, y, 4.2, 0.03, 0.5, 0.36, PAPER); label(gui(n, N.Right, 80), tostring(k + 1), 0.5, 0.5, 0.9, 0.9, DARK, Enum.Font.GothamBold) end; B(lk, "Locker base", HW + 0.8, 30, 0, 1.4, 12, 0.3, DARK); B(lk, "Locker top", HW + 0.8, 30, 5.9, 1.64, 12.1, 0.12, IRON, M.Metal)
for k, q in { { 26, C(90, 130, 178) }, { 29.4, C(214, 164, 70) }, { 33.4, C(120, 92, 160) } } do B(lk, "Bag on lockers", HW + 0.8, q[1], 6.02, 1, 1.3, 0.8, q[2]); B(lk, "Bag strap", HW + 0.8, q[1], 6.8, 0.16, 0.9, 0.2, q[2]:Lerp(DARK, 0.4)) end
do local b = G("Bench", root); for k = 0, 2 do B(b, "Bench slat", HW + 0.6 + k * 0.52, 14, 1.4, 0.46, 6, 0.16, HONEY, M.Wood) end; for _, y in { 11.5, 16.5 } do B(b, "Bench leg", HW + 1.1, y, 0, 1.4, 0.24, 1.4, IRON, M.Metal) end; B(b, "Lunch box", HW + 1.1, 12.4, 1.56, 0.7, 1, 0.6, C(70, 126, 180)); B(b, "Lunch box handle", HW + 1.1, 12.4, 2.16, 0.12, 0.5, 0.14, DARK); B(b, "Folded coat", HW + 1.1, 15.4, 1.56, 1.2, 1.5, 0.34, C(210, 150, 60)); B(b, "Boots", HW + 0.9, 14, 0, 0.8, 0.9, 0.9, C(74, 120, 80)) end
do local r = G("Radiator", root); for k = -6, 6 do B(r, "Fin", HW + 0.5, 5 + k * 0.32, 0.4, 0.55, 0.24, 2.4, C(226, 214, 190), M.Metal) end; B(r, "Pipe", HW + 0.5, 5, 0.25, 0.16, 4.4, 0.16, C(180, 150, 110), M.Metal) end
do local m = G("MopBucket", root); local c = CF(at(HW + 1.4, 20.6, 0)); cyl(m, "Bucket", 1.3, 1.1, c * CF(0, 0.65, 0), C(140, 146, 152), M.Metal); cyl(m, "Bucket rim", 1.42, 0.12, c * CF(0, 1.2, 0), C(176, 182, 188), M.Metal); cyl(m, "Water", 1.16, 0.04, c * CF(0, 1.1, 0), C(120, 160, 176)); cyl(m, "Mop handle", 0.14, 5.6, c * CF(-0.42, 3.2, 0.1) * CFrame.Angles(0, 0, rad(10)), HONEY, M.Wood); for k = 0, 8 do ball(m, "Mop string", 0.16, 0.7, 0.16, c * CF(0.1 + math.cos(k) * 0.22, 1.1, 0.1 + math.sin(k) * 0.22) * CFrame.Angles(math.sin(k) * 0.4, 0, -math.cos(k) * 0.4), PAPER) end end
do local t = CF(at(HE - 0.8, 5.4, 0)); cyl(root, "Umbrella stand", 0.9, 1.7, t * CF(0, 0.85, 0), C(84, 140, 146), M.Metal); for k = 0, 2 do cyl(root, "Umbrella", 0.26, 2.4, t * CF((k - 1) * 0.2, 1.9, (k % 2) * 0.2) * CFrame.Angles(0, 0, rad((k - 1) * 7)), ({ C(222, 164, 50), C(120, 92, 160), C(74, 120, 80) })[k + 1]) end end
-- outside the high windows: tree tops and roofs
local yd = G("Yard", root); B(yd, "Grass", HW - 45, 20, -1, 88, 160, 0.9, C(104, 150, 66), M.LeafyGrass)
for k, q in { { -34, 4, 18 }, { -37, 20, 20 }, { -33, 37, 18 }, { -36, 54, 20 }, { -36, -10, 19 } } do tree(yd, HW + q[1], q[2], q[3], ({ C(255, 160, 60), C(150, 196, 70), C(255, 196, 80) })[k % 3 + 1]) end
root.Parent = workspace
local n = 0; for _, d in root:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
do local fl, bl = G("PhotoDayLights", root), G("BoardLines", root); for y = 2.6, 37, 5.6 do swag(fl, HE - 0.3, y, y + 5.6, 8.9) end
  for y = 2.7, HN - 0.5, 2.8 do boardline(bl, HE, -1, y, 1.95, 9.4) end; for x = -20.3, 20.5, 1.4 do B(bl, "Board line", x, HS + 0.02, 2.4, 0.05, 0.05, 7.6, LINECOL) end; for x = HW + 0.7, HE - 0.5, 1.4 do B(bl, "Board line", x, HN - 0.02, 1.95, 0.05, 0.05, 7.6, LINECOL) end end
local pw = 0; for _, d in sh:GetDescendants() do if d:IsA("BasePart") and d.Color == CREAM then d.Material = M.Plaster; d.Color = C(236, 211, 168); pw += 1 end end; print("plaster walls", pw)   -- painted plaster: a fine surface instead of a flat one (plaster darkens the paint, so it is mixed lighter)
return "hallway built: " .. pw .. " plaster walls, " .. n .. " parts"
