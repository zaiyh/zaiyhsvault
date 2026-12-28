-- Candles kitchen, dressed: Mum's, late last night, two cakes to finish. Green-grey, nothing blue. Same numbers as kitchen_layout.luau.
for _, n in { "LAYOUT_KITCHEN", "SET_KITCHEN" } do local o = workspace:FindFirstChild(n); if o then o:Destroy() end end
local r = G("SET_KITCHEN", workspace); local props = game.ServerStorage:FindFirstChild("CA_Props")
local WALL, TILE, FLOOR, SAGE2, WOODC, TOP, WHITE, YELLOW, STEEL = C(112, 120, 110), C(134, 142, 130), C(92, 74, 56), C(92, 106, 92), C(126, 88, 58), C(178, 140, 96), C(236, 234, 224), C(250, 200, 44), C(120, 126, 122)
local function prop(name, x, y, z, yaw) local m = props and props:FindFirstChild(name); if not m then return end; m = m:Clone(); m.Parent = r; m:PivotTo(CF(at(x, y, z)) * CFrame.Angles(0, rad(yaw or 0), 0)); return m end
-- shell: floor boards, walls with a skirting and a rail, ceiling with beams
local sh = G("Shell", r)
B(sh, "Under", 0, 0.5, -0.6, 25, 24, 0.5, DARK)
for k = 0, 15 do local x = -11.25 + k * 1.5; local cut = -4 + (k * 5) % 9; local c = FLOOR:Lerp(DARK, (k * 7 % 4) * 0.05)
  B(sh, "Board", x, (-11 + cut) / 2, -0.1, 1.46, cut + 11 - 0.04, 0.1, c, M.Wood); B(sh, "Board", x, (12 + cut) / 2, -0.1, 1.46, 12 - cut - 0.04, 0.1, c:Lerp(DARK, 0.06), M.Wood) end
B(sh, "Ceiling", 0, 0.5, 11, 24.6, 23.6, 0.5, WALL:Lerp(WHITE, 0.25)); for _, y in { -6, 0, 6 } do B(sh, "Beam", 0, y, 10.4, 24, 0.7, 0.62, DWOOD, M.Wood) end
local function wall(x, y, z0, sx, sy, h) B(sh, "Wall", x, y, z0, sx, sy, h, WALL) end
wall(0, 12, 0, 24.6, 0.6, 11); wall(-12, 0.5, 0, 0.6, 22.4, 11); wall(12, -5.45, 0, 0.6, 10.9, 11); wall(12, 9.35, 0, 0.6, 4.7, 11); wall(12, 3.5, 0, 0.6, 7, 3.6); wall(12, 3.5, 9, 0.6, 7, 2)
wall(-7.4, -11, 0, 9.2, 0.6, 11); wall(7.4, -11, 0, 9.2, 0.6, 11); wall(0, -11, 7.6, 5.6, 0.6, 3.4)
B(sh, "Skirting", -11.6, 0.5, 0, 0.2, 22, 0.5, SAGE2); B(sh, "Skirting", 11.6, -5.5, 0, 0.2, 10.8, 0.5, SAGE2); B(sh, "Rail", -11.62, 0.5, 5.2, 0.16, 22, 0.2, SAGE2)
for _, s in { -1, 1 } do B(sh, "Door post", s * 2.95, -10.95, 0, 0.5, 0.9, 7.55, DWOOD, M.Wood) end; B(sh, "Door lintel", 0, -10.95, 7.55, 6.7, 1.02, 0.55, DWOOD, M.Wood)
-- tiles behind the counter, one cracked and one missing
local tl = G("Tiles", r); for i = 0, 14 do for j = 0, 3 do if not (i == 11 and j == 1) then local x = -10.6 + i * 1.5 + (j % 2) * 0.35
  B(tl, "Tile", x, 11.62, 3.2 + j * 1.02, 1.42, 0.12, 0.95, TILE:Lerp(((i * 3 + j) % 3 == 0) and WHITE or SAGE2, 0.12)) end end end
-- window in the east wall: frame, bars, sill with a plant, curtain; a pale night outside, never blue
local w = G("Window", r); B(w, "Night", 13.4, 3.5, 2.5, 0.2, 12, 8, C(150, 168, 146), M.Neon)
for _, y in { 0.1, 3.5, 6.9 } do B(w, "Frame", 11.95, y, 3.6, 0.5, 0.3, 5.4, WHITE:Lerp(SAGE2, 0.3)) end; for _, z in { 3.6, 6.2, 8.8 } do B(w, "Frame", 11.93, 3.5, z, 0.42, 7, 0.22, WHITE:Lerp(SAGE2, 0.3)) end
B(w, "Sill", 11.4, 3.5, 3.4, 1.2, 7.6, 0.2, DWOOD, M.Wood); cyl(w, "Pot", 0.8, 0.7, CF(at(11.3, 1.4, 3.95)), C(150, 84, 58)); for k = 0, 6 do P(w, "Leaf", V(0.12, 0.9, 0.3), CF(at(11.3, 1.4, 4.6)) * CFrame.Angles(0, k * 0.9, 0) * CFrame.Angles(0, 0, 0.45), C(70, 100, 60)) end
for s = 0, 1 do local c = G("Curtain", w); for k = 0, 3 do B(c, "Fold", 11.35 + (k % 2) * 0.12, s == 0 and (-0.5 + k * 0.42) or (7.5 - k * 0.42), 3.7, 0.16, 0.44, 5.6, C(196, 176, 140):Lerp(DARK, (k % 2) * 0.15)) end end
cyl(w, "Rod", 0.14, 0.1, CF(at(11.35, -0.9, 9.35)), DWOOD); B(w, "Rod bar", 11.35, 3.5, 9.3, 0.14, 9, 0.14, DWOOD)
-- worktop in the middle: open on all sides, legs, a shelf underneath with bowls and flour
local wt = G("Worktop", r); B(wt, "Top", 0, 0, 1.76, 5.2, 3.2, 0.24, TOP, M.Wood); B(wt, "Lip", 0, 0, 1.6, 4.9, 2.9, 0.16, WOODC, M.Wood)
for _, x in { -2.2, 2.2 } do for _, y in { -1.2, 1.2 } do B(wt, "Leg", x, y, 0, 0.36, 0.36, 1.6, SAGE2) end end; B(wt, "Shelf", 0, 0, 0.45, 4.4, 2.4, 0.14, WOODC, M.Wood)
cyl(wt, "Bowl", 1.3, 0.5, CF(at(-1.2, -0.3, 0.86)), C(206, 196, 170)); cyl(wt, "Bowl", 1.0, 0.35, CF(at(-1.2, -0.3, 1.28)), C(170, 120, 84)); B(wt, "Flour", 0.9, -0.2, 0.6, 0.8, 0.6, 0.95, PAPER); B(wt, "Flour band", 0.9, -0.2, 0.9, 0.84, 0.64, 0.25, C(176, 60, 50))
prop("ca_step", 0, 2.75, 0, 0)
-- counter, sink with the icing bowl, cooker, shelf of jars
local ct = G("Counter", r); B(ct, "Body", 2.5, 10.75, 0.3, 15, 1.9, 2.5, SAGE2); B(ct, "Kick", 2.5, 10.9, 0, 14.8, 1.6, 0.3, DARK); B(ct, "Top", 2.5, 10.62, 2.8, 15.3, 2.2, 0.22, TOP, M.Wood)
for k = 0, 5 do local x = -3.7 + k * 2.48; B(ct, "Door", x, 9.76, 0.5, 2.2, 0.1, 2.1, SAGE2:Lerp(WHITE, 0.12)); B(ct, "Knob", x + (k % 2 == 0 and 0.8 or -0.8), 9.66, 1.6, 0.16, 0.14, 0.16, BRASS) end
B(ct, "Sink", 3.7, 10.5, 2.5, 2.8, 1.7, 0.56, WHITE); B(ct, "Sink hole", 3.7, 10.5, 3.03, 2.4, 1.3, 0.05, STEEL); cyl(ct, "Tap", 0.16, 1.0, CF(at(3.7, 11.3, 3.5)), BRASS); B(ct, "Spout", 3.7, 10.95, 3.95, 0.16, 0.8, 0.16, BRASS)
cyl(ct, "Icing bowl", 1.2, 0.55, CF(at(3.4, 10.5, 3.3)), C(206, 196, 170)); cyl(ct, "Icing", 1.0, 0.06, CF(at(3.4, 10.5, 3.59)), YELLOW); P(ct, "Spoon", V(0.12, 1.3, 0.12), CF(at(3.75, 10.4, 3.85)) * CFrame.Angles(0.2, 0, -0.6), WOODC)
P(ct, "Icing bag", V(0.5, 1.0, 0.4), CF(at(6.1, 10.2, 3.22)) * CFrame.Angles(0, 0.5, rad(84)), PAPER); P(ct, "Icing smear", V(0.5, 0.04, 0.24), CF(at(6.9, 10.2, 3.04)) * CFrame.Angles(0, 0.5, 0), YELLOW)
for k = 0, 2 do cyl(ct, "Plate", 1.1, 0.07, CF(at(-0.6, 10.7, 3.07 + k * 0.09)), WHITE:Lerp(SAGE2, k * 0.1)) end; cyl(ct, "Kettle", 1.0, 0.8, CF(at(-7.0, 10.8, 3.55)), C(150, 60, 50)); B(ct, "Kettle handle", -7.0, 10.8, 4.05, 0.7, 0.12, 0.12, DARK)
B(ct, "Cooker", -7.6, 10.75, 0, 3.4, 2.0, 3.1, WHITE:Lerp(SAGE2, 0.35)); B(ct, "Oven door", -7.6, 9.7, 0.5, 2.7, 0.12, 1.5, DARK); B(ct, "Oven rail", -7.6, 9.6, 2.15, 2.4, 0.1, 0.1, BRASS); for k = 0, 3 do cyl(ct, "Dial", 0.26, 0.1, CF(at(-8.7 + k * 0.75, 9.72, 2.65)) * CFrame.Angles(rad(90), 0, 0), DARK) end
B(ct, "Jar shelf", 2.4, 11.2, 7.5, 9, 0.9, 0.18, DWOOD, M.Wood); for k = 0, 6 do local h = 0.7 + (k * 5 % 3) * 0.2; cyl(ct, "Jar", 0.7, h, CF(at(-1.4 + k * 1.25, 11.15, 7.68 + h / 2)), ({ C(196, 150, 96), C(120, 76, 50), C(206, 196, 170), C(150, 70, 54) })[k % 4 + 1]); cyl(ct, "Lid", 0.74, 0.12, CF(at(-1.4 + k * 1.25, 11.15, 7.74 + h)), DWOOD) end
-- west side: dresser of plates, her apron on its hook with yellow on the pocket
local dr = G("Dresser", r); B(dr, "Base", -10.9, -3, 0, 1.5, 6, 3, WOODC, M.Wood); B(dr, "Top", -10.85, -3, 3, 1.7, 6.2, 0.18, DWOOD, M.Wood); B(dr, "Back", -11.55, -3, 3.18, 0.2, 6, 4.8, WOODC, M.Wood)
for _, z in { 4.7, 6.3, 7.9 } do B(dr, "Shelf", -11.2, -3, z, 0.9, 6, 0.14, DWOOD, M.Wood) end
for j = 0, 1 do for k = 0, 3 do cyl(dr, "Plate", 1.2, 0.08, CF(at(-11.25, -5.1 + k * 1.4, 5.46 + j * 1.6)) * CFrame.Angles(0, 0, rad(82)), WHITE:Lerp(k % 2 == 0 and C(150, 70, 54) or SAGE2, 0.15)) end end
for k = 0, 3 do B(dr, "Drawer", -10.1, -5.2 + k * 1.47, 1.9, 0.1, 1.3, 0.8, WOODC:Lerp(WHITE, 0.08), M.Wood); B(dr, "Pull", -10.02, -5.2 + k * 1.47, 2.24, 0.12, 0.3, 0.1, BRASS) end
B(r, "Hook", -11.5, 7.6, 6.4, 0.3, 0.14, 0.14, BRASS); local ap = G("Apron", r); B(ap, "Bib", -11.45, 7.6, 4.6, 0.14, 1.1, 1.7, WHITE); B(ap, "Skirt", -11.42, 7.6, 2.4, 0.18, 1.9, 2.2, WHITE); B(ap, "Pocket", -11.28, 7.6, 3.2, 0.08, 1.0, 0.8, WHITE:Lerp(SAGE2, 0.2)); B(ap, "Yellow", -11.22, 7.45, 3.5, 0.04, 0.5, 0.26, YELLOW)
-- small table with his own cake (its cover is set per shot), and the one chair she pulled up
local st = G("Small table", r); cyl(st, "Top", 3.6, 0.2, CF(at(-7.2, 4.4, 1.9)), TOP, M.Wood); cyl(st, "Post", 0.5, 1.7, CF(at(-7.2, 4.4, 0.95)), DWOOD, M.Wood); cyl(st, "Foot", 2.0, 0.2, CF(at(-7.2, 4.4, 0.1)), DWOOD, M.Wood)
local ch = G("Chair", r); B(ch, "Seat", 3.9, -1.2, 1.5, 1.6, 1.6, 0.2, WOODC, M.Wood); for _, x in { -0.65, 0.65 } do for _, y in { -0.65, 0.65 } do B(ch, "Leg", 3.9 + x, -1.2 + y, 0, 0.2, 0.2, 1.5, DWOOD, M.Wood) end end
for _, z in { 2.4, 3.2 } do B(ch, "Slat", 4.6, -1.2, z, 0.12, 1.36, 0.45, WOODC, M.Wood) end; for _, y in { -0.65, 0.65 } do B(ch, "Back post", 4.6, -1.2 + y, 1.7, 0.2, 0.2, 2.2, DWOOD, M.Wood) end
-- ceiling lamp, off; a pan rack edge past the frame; a rag rug
local la = G("Lamp", r); B(la, "Cord", 0, 0.6, 8.2, 0.07, 0.07, 2.4, DARK); cyl(la, "Shade", 1.7, 0.6, CF(at(0, 0.6, 7.95)), C(176, 164, 130)); ball(la, "Bulb", 0.5, 0.5, 0.5, CF(at(0, 0.6, 7.6)), C(220, 214, 190))
B(r, "Rug", 0, -5.5, 0, 5.5, 3, 0.06, C(150, 84, 66)); for k = -1, 1 do B(r, "Rug stripe", 0, -5.5 + k * 0.9, 0.06, 5.5, 0.3, 0.02, C(206, 186, 146)) end
B(ct, "Hood", -7.6, 11.0, 6.4, 3.4, 1.4, 0.8, C(176, 130, 82)); B(ct, "Hood pipe", -7.6, 11.4, 7.2, 1.3, 0.8, 3.7, C(176, 130, 82)); cyl(ct, "Pot", 1.2, 0.9, CF(at(-8.2, 10.7, 3.58)), C(150, 58, 48))
-- moonlight through the window, and the dark hall the boy comes in from, its door pushed open
local mn = P(r, "Moon", V(0.2, 0.2, 0.2), CFrame.lookAt(at(11.2, 4.2, 8.4), at(-3, -1.5, 1)), DARK); mn.Transparency = 1; local ml = Instance.new("SpotLight"); ml.Face = Enum.NormalId.Front; ml.Color = C(190, 210, 178); ml.Brightness = 1.3; ml.Range = 34; ml.Angle = 80; ml.Shadows = true; ml.Parent = mn
local hl = G("Hall", r); B(hl, "Floor", 0, -14.5, -0.2, 12, 6.4, 0.2, FLOOR, M.Wood); B(hl, "Back", 0, -17.6, 0, 12, 0.3, 9, C(74, 98, 92)); for k = 0, 9 do B(hl, "Stripe", -5.4 + k * 1.2, -17.42, 2.9, 0.34, 0.05, 6.1, C(90, 116, 106)) end; B(hl, "Panel", 0, -17.4, 0, 12, 0.12, 2.9, WOODC:Lerp(DARK, 0.3), M.Wood); for _, x in { -6, 6 } do B(hl, "Side", x, -14.5, 0, 0.3, 6.4, 9, C(74, 98, 92)) end; B(hl, "Top", 0, -14.5, 9, 12, 6.4, 0.3, DARK)
B(hl, "Picture", 2.6, -17.35, 4.4, 1.5, 0.1, 1.9, DWOOD, M.Wood); B(hl, "Picture paper", 2.6, -17.28, 4.55, 1.2, 0.06, 1.6, C(226, 214, 186)); local hk = P(hl, "Hall lamp", V(0.4, 0.4, 0.4), CF(at(-3.6, -15.4, 7.6)), DARK); hk.Transparency = 1; light(hk, C(255, 196, 130), 0.7, 11)
P(r, "Door leaf", V(2.7, 7.4, 0.2), CF(at(-2.65, -9.75, 3.75)) * CFrame.Angles(0, rad(96), 0), C(126, 84, 56), M.Wood)
return "kitchen " .. #r:GetDescendants() .. " props " .. tostring(props and #props:GetChildren())
