-- Classroom 2-A, a Japanese high-school classroom (Back Row, 2026-12-14), built the Old Souls way:
--   smooth painted parts, real materials on the big surfaces, one palette (pale blue-grey walls, pale wood, warm sun),
--   practicals in frame (fluorescent tubes, sun through the window wall), story signs you can change at the top.
-- From zaiyh's refs (projects/back-row/ref): a wall of tall windows on the students' LEFT (-X), green board centred on
-- the front wall (-Z), raised teacher platform + podium, sliding wooden doors front + back on the corridor wall (+X)
-- with the "2-A" plate sticking out, metal cubby lockers on the back wall (+Z), 6 x 6 single desks, curtains half drawn.
-- The room is on the 2nd floor: the yard (y -12) and the old sakura are right outside the back-row window.
-- Rebuilds workspace.SetClass. Origin O, floor top y = 0. Seat tops y = 2.0 (R6Actions sitDown { seat = 2.0, back = 1.8 }).
-- MC's desk: workspace.SetClass.Desks.MC (last row, window column). Desk words toggle with MCDesk.Words.Enabled.
local O = Vector3.new(16000, 0, 0)
local SIGNS = {
  plate = "2-A", date = "12月14日（月）", duty = { "日直", "佐藤", "田中" }, lesson = "数学　二次関数",
  goal = "クラス目標\n仲良く・明るく", timetable = "時間割", clock = { h = 8, m = 25 },
  desk = { "FREAK", "LOSER", "GHOST" },
}
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local C = Color3.fromRGB
local M = Enum.Material
local old = workspace:FindFirstChild("SetClass"); if old then old:Destroy() end
local root = Instance.new("Model"); root.Name = "SetClass"
local function P(parent, name, size, cf, color, mat, shape)
  local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Anchored = true
  p.Color = color; p.Material = mat or M.SmoothPlastic; p.TopSurface = Enum.SurfaceType.Smooth; p.BottomSurface = Enum.SurfaceType.Smooth
  if shape then p.Shape = shape end; p.Parent = parent or root; return p
end
local function at(x, z, y) return O + V(x, y or 0, z) end
local function G(name, parent) local m = Instance.new("Model"); m.Name = name; m.Parent = parent or root; return m end
local function light(part, col, b, r, sh) local l = Instance.new("PointLight"); l.Color = col; l.Brightness = b; l.Range = r; l.Shadows = sh or false; l.Parent = part; return l end
local function text(part, face, s, color, font, ppu)
  local g = Instance.new("SurfaceGui"); g.Face = face; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = ppu or 60
  g.LightInfluence = 1; g.Parent = part
  local t = Instance.new("TextLabel"); t.Size = UDim2.fromScale(1, 1); t.BackgroundTransparency = 1; t.Text = s
  t.Font = font or Enum.Font.GothamBold; t.TextScaled = true; t.TextColor3 = color; t.Parent = g; return t, g
end
local function cyl(parent, name, d, h, cf, color, mat)   -- upright cylinder (Roblox cylinders lie along X)
  return P(parent, name, V(h, d, d), cf * CFrame.Angles(0, 0, rad(90)), color, mat, Enum.PartType.Cylinder)
end
local rnd = Random.new(214)

-- palette (zaiyh's refs): pale blue-grey walls, warm pale wood, metal grey frames, orange-wood chairs, green board
local wall, wallLow, ceil = C(176, 190, 198), C(150, 164, 172), C(214, 214, 206)
local wood, woodPale, woodDark = C(178, 132, 88), C(218, 190, 146), C(112, 78, 50)
local metal, metalDark, chair = C(150, 154, 158), C(92, 96, 100), C(196, 128, 66)
local board, chalk, alu = C(44, 78, 60), C(236, 236, 226), C(196, 200, 204)
local cream, cork = C(234, 224, 198), C(176, 136, 92)
local W, D, H = 32, 38, 11
local X0, X1, Z0, Z1 = -W / 2, W / 2, -D / 2, D / 2

-- ===== shell =====
local floor = P(root, "Floor", V(W, 1, D), CF(at(0, 0, -0.5)), C(170, 128, 86), M.WoodPlanks); floor.Reflectance = 0.06
P(root, "Ceiling", V(W, 1, D), CF(at(0, 0, H + 0.5)), ceil)
for x = X0 + 4, X1 - 4, 4 do P(root, "CeilLine", V(0.08, 0.04, D - 0.4), CF(at(x, 0, H - 0.02)), C(190, 190, 182)) end
for z = Z0 + 4, Z1 - 4, 4 do P(root, "CeilLine", V(W - 0.4, 0.04, 0.08), CF(at(0, z, H - 0.02)), C(190, 190, 182)) end
-- front + back walls with a lower band and a skirting board
for _, z in { Z0, Z1 } do
  local s = z < 0 and 1 or -1
  P(root, z < 0 and "FrontWall" or "BackWall", V(W, H, 1), CF(at(0, z - s * 0.5, H / 2)), wall)
  P(root, "Skirting", V(W - 0.2, 0.5, 0.12), CF(at(0, z + s * 0.06, 0.25)), woodDark)
end
-- corridor wall (+X): sliding doors front (z -15..-11) and back (z 11..15), high windows between them
local cw = G("CorridorWall")
local function cwall(z0, z1, y0, y1) P(cw, "Wall", V(1, y1 - y0, z1 - z0), CF(at(X1 + 0.5, (z0 + z1) / 2, (y0 + y1) / 2)), wall) end
cwall(Z0, -15, 0, H); cwall(-11, 11, 0, 3.4); cwall(-11, 11, 7.6, H); cwall(15, Z1, 0, H)
cwall(-15, -11, 7.6, H); cwall(11, 15, 7.6, H)
for z = -11, 11, 5.5 do P(cw, "Mullion", V(1.1, 4.2, 0.25), CF(at(X1 + 0.5, z, 5.5)), alu, M.Metal) end
local hw = P(cw, "HallGlass", V(0.1, 4.2, 22), CF(at(X1 + 0.5, 0, 5.5)), C(200, 220, 230), M.Glass); hw.Transparency = 0.8; hw.CastShadow = false
P(cw, "Sill", V(1.4, 0.2, 22), CF(at(X1 + 0.4, 0, 3.4)), alu, M.Metal)
P(cw, "Skirting", V(0.12, 0.5, D - 0.2), CF(at(X1 - 0.06, 0, 0.25)), woodDark)
local doors = G("Doors")
for i, zc in { -13, 13 } do
  local d = G(i == 1 and "FrontDoor" or "BackDoor", doors)
  P(d, "Rail", V(1.2, 0.2, 4.2), CF(at(X1 + 0.5, zc, 0.1)), alu, M.Metal)
  P(d, "Head", V(1.2, 0.4, 4.2), CF(at(X1 + 0.5, zc, 7.4)), woodDark, M.Wood)
  -- the door panel is a model so a shot can slide it open along -Z/+Z (SetPrimaryPartCFrame on "Panel")
  local pm = G("Slide", d)
  local pnl = P(pm, "Panel", V(0.3, 7.1, 4), CF(at(X1 + 0.35, zc, 3.65)), wood, M.Wood); pm.PrimaryPart = pnl
  P(pm, "Frame", V(0.34, 0.3, 4), CF(at(X1 + 0.35, zc, 6.1)), woodDark, M.Wood)
  local g = P(pm, "Window", V(0.36, 1.8, 1.6), CF(at(X1 + 0.35, zc + 0.9, 5)), C(190, 214, 226), M.Glass); g.Transparency = 0.6; g.CastShadow = false
  P(pm, "Handle", V(0.38, 0.8, 0.15), CF(at(X1 + 0.3, zc - 1.6, 3.6)), metalDark, M.Metal)
end
-- the class plate sticks out into the corridor above the front door, readable from the hall
local plate = P(doors, "ClassPlate", V(2.6, 0.9, 0.12), CF(at(X1 + 2.3, -13, 8.6)), C(246, 244, 236))
P(doors, "PlateArm", V(1.4, 0.15, 0.15), CF(at(X1 + 1.6, -13, 9.15)), metal, M.Metal)
text(plate, Enum.NormalId.Front, SIGNS.plate, C(30, 30, 34), Enum.Font.GothamBlack)
text(plate, Enum.NormalId.Back, SIGNS.plate, C(30, 30, 34), Enum.Font.GothamBlack)

-- window wall (-X): sill y 3, glass to y 9, aluminium mullions every 4.75 studs, transom at y 7.2
local ww = G("WindowWall")
P(ww, "Lower", V(1, 3, D), CF(at(X0 - 0.5, 0, 1.5)), wallLow)
P(ww, "Upper", V(1, H - 9, D), CF(at(X0 - 0.5, 0, 9 + (H - 9) / 2)), wall)
P(ww, "Sill", V(1.6, 0.25, D), CF(at(X0 + 0.1, 0, 3.05)), alu, M.Metal)
for z = Z0, Z1 + 0.01, D / 8 do P(ww, "Mullion", V(0.9, 6, 0.3), CF(at(X0 - 0.5, z, 6)), alu, M.Metal) end
P(ww, "Transom", V(0.9, 0.25, D), CF(at(X0 - 0.5, 0, 7.2)), alu, M.Metal)
local gl = P(ww, "Glass", V(0.08, 6, D), CF(at(X0 - 0.5, 0, 6)), C(214, 232, 240), M.Glass); gl.Transparency = 0.9; gl.CastShadow = false
-- cream curtains bunched at the mullions, half drawn (front two pulled further: the sun is in the teacher's eyes)
for i, z in { -14.25, -4.75, 4.75, 14.25 } do
  local wdt = (i <= 2) and 2.6 or 1.4
  for k = 0, 2 do
    P(ww, "Curtain", V(0.35, 6.6, wdt / 3), CF(at(X0 + 0.25 + (k % 2) * 0.15, z - wdt / 3 + k * wdt / 3, 6.1)), cream, M.Fabric)
  end
end
P(ww, "CurtainRail", V(0.2, 0.2, D), CF(at(X0 + 0.3, 0, 9.4)), alu, M.Metal)

-- ===== front: board, platform, podium =====
local fr = G("Front")
P(fr, "Platform", V(22, 0.6, 4.5), CF(at(0, Z0 + 2.25, 0.3)), wood, M.WoodPlanks)
P(fr, "PlatformEdge", V(22, 0.62, 0.15), CF(at(0, Z0 + 4.5, 0.31)), woodDark, M.Wood)
local bd = P(fr, "Board", V(18, 4.8, 0.15), CF(at(0, Z0 + 0.1, 5.6)), board, M.Slate)
P(fr, "BoardFrame", V(18.6, 0.3, 0.3), CF(at(0, Z0 + 0.15, 8.15)), alu, M.Metal)
P(fr, "ChalkTray", V(18.6, 0.2, 0.6), CF(at(0, Z0 + 0.3, 3.15)), alu, M.Metal)
for i, c in { chalk, C(236, 120, 120), C(240, 220, 110), C(120, 180, 236) } do P(fr, "Chalk", V(0.5, 0.12, 0.12), CF(at(-6 + i * 0.8, Z0 + 0.4, 3.3)), c) end
P(fr, "Eraser", V(1, 0.3, 0.4), CF(at(4, Z0 + 0.4, 3.4)), C(60, 60, 70), M.Fabric)
-- chalk writing: lesson in the middle, the date and the day-duty names down the right edge (Japanese only)
local function chalkText(s, x, y, w, h, sz)
  local p = P(fr, "ChalkText", V(w, h, 0.02), CF(at(x, Z0 + 0.19, y)), board); p.Transparency = 1; p.CanQuery = false
  local t = text(p, Enum.NormalId.Back, s, chalk, Enum.Font.PatrickHand, 80); t.TextScaled = false; t.TextSize = sz or 60
  t.TextXAlignment = Enum.TextXAlignment.Left; t.TextYAlignment = Enum.TextYAlignment.Top; t.TextTransparency = 0.08
end
chalkText(SIGNS.lesson, -5, 7.4, 9, 1.4, 70)
chalkText("y = ax² + bx + c\n頂点 (p, q)", -6.5, 6.0, 8, 2.4, 56)
chalkText(SIGNS.date, 6.8, 7.6, 3.6, 0.8, 44)
chalkText(table.concat(SIGNS.duty, "\n"), 8.2, 6.6, 1, 3, 44)
-- podium, teacher's desk, chair
P(fr, "Podium", V(3.4, 2.6, 1.8), CF(at(0, Z0 + 5.6, 1.9)), wood, M.Wood)
P(fr, "PodiumTop", V(3.6, 0.15, 2.1), CF(at(0, Z0 + 5.6, 3.25)), woodDark, M.Wood)
P(fr, "Register", V(1.2, 0.1, 0.9), CF(at(-0.6, Z0 + 5.6, 3.38)) * CFrame.Angles(0, rad(8), 0), C(40, 60, 120))
P(fr, "TeacherDesk", V(5, 0.2, 2.6), CF(at(13, Z0 + 3, 2.9)), C(120, 124, 128), M.Metal)
P(fr, "TeacherDeskBody", V(4.8, 2.6, 2.4), CF(at(13, Z0 + 3, 1.5)), C(170, 172, 168), M.Metal)
for k = 0, 2 do P(fr, "Papers", V(1.1, 0.12 + k * 0.05, 0.8), CF(at(12 + k * 0.6, Z0 + 2.6 + k * 0.2, 3.05 + k * 0.03)) * CFrame.Angles(0, rad(k * 7 - 6), 0), C(246, 244, 236)) end
P(fr, "Mug", V(0.35, 0.45, 0.35), CF(at(14.6, Z0 + 2.4, 3.25)), C(150, 60, 50))
-- clock over the board, PA speaker, TV on its bracket, timetable + notice board either side of the board
local clk = cyl(fr, "Clock", 1.6, 0.2, CF(at(0, Z0 + 0.15, 9.6)) * CFrame.Angles(0, rad(90), 0), C(246, 244, 236))
cyl(fr, "ClockRim", 1.8, 0.15, CF(at(0, Z0 + 0.08, 9.6)) * CFrame.Angles(0, rad(90), 0), metalDark, M.Metal)
local function hand(len, ang, w)
  local c = at(0, Z0 + 0.3, 9.6)
  P(fr, "Hand", V(w, len, 0.04), CF(c) * CFrame.Angles(0, 0, -rad(ang)) * CF(0, len / 2, 0), C(30, 30, 30)).CanQuery = false
end
hand(0.5, (SIGNS.clock.h % 12 + SIGNS.clock.m / 60) * 30, 0.1); hand(0.7, SIGNS.clock.m * 6, 0.06)
P(fr, "Speaker", V(1.4, 1, 0.5), CF(at(8.5, Z0 + 0.3, 10.1)), C(226, 222, 210))
P(fr, "SpeakerGrille", V(1.1, 0.7, 0.05), CF(at(8.5, Z0 + 0.56, 10.1)), C(90, 90, 92), M.Fabric)
P(fr, "TVArm", V(0.3, 0.3, 1.6), CF(at(-13.5, Z0 + 0.8, 9.6)), metalDark, M.Metal)
P(fr, "TV", V(3.2, 2.2, 1.6), CF(at(-13.5, Z0 + 1.8, 9)) * CFrame.Angles(rad(-8), 0, 0), C(40, 40, 44))
local tt = P(fr, "Timetable", V(3.2, 3.6, 0.1), CF(at(-11.5, Z0 + 0.08, 5.4)), C(246, 244, 236))
local _, ttg = text(tt, Enum.NormalId.Back, "", C(30, 30, 34))
do
  local lab = ttg:FindFirstChildOfClass("TextLabel"); lab.Text = SIGNS.timetable .. "\n月 国 数 英 理 社 体\n火 数 英 国 音 理 社\n水 英 数 体 国 美 学"
  lab.TextScaled = true; lab.Font = Enum.Font.Gotham; lab.TextYAlignment = Enum.TextYAlignment.Top
end
local nb = P(fr, "NoticeBoard", V(4, 3.4, 0.15), CF(at(12, Z0 + 0.1, 6.4)), cork, M.Fabric)
for k = 0, 4 do
  local c = ({ C(246, 244, 236), C(250, 214, 214), C(214, 232, 250), C(246, 236, 190), C(246, 244, 236) })[k + 1]
  P(fr, "Notice", V(1.1, 1.3, 0.04), CF(at(10.6 + (k % 3) * 1.4, Z0 + 0.2, 7.3 - math.floor(k / 3) * 1.6)) * CFrame.Angles(0, 0, rad(rnd:NextNumber(-5, 5))), c)
end
local goal = P(fr, "ClassGoal", V(6, 1.2, 0.1), CF(at(-9.5, Z0 + 0.08, 9.6)), C(246, 244, 236))
text(goal, Enum.NormalId.Back, SIGNS.goal, C(40, 40, 60), Enum.Font.GothamBold)
-- wall fan in the window-side front corner, trash bins, broom
P(fr, "FanBox", V(1.2, 1.2, 0.6), CF(at(X0 + 1.2, Z0 + 0.6, 9.6)), C(230, 228, 220))
cyl(fr, "FanGuard", 1.8, 0.4, CF(at(X0 + 1.2, Z0 + 1.1, 9.3)) * CFrame.Angles(0, rad(90), rad(-20)), C(220, 220, 214), M.Metal)
for k, c in { C(60, 110, 170), C(220, 220, 210) } do cyl(fr, "Bin", 1.3, 1.8, CF(at(X1 - 1.2 - k * 1.6, Z0 + 1.2, 0.9)), c) end

-- ===== back: metal cubby lockers, cork board, cleaning locker, bookshelf =====
local bk = G("Back")
local lockW, lockD, lockH = 26, 1.7, 4.4
P(bk, "Lockers", V(lockW, lockH, lockD), CF(at(-1, Z1 - lockD / 2, lockH / 2)), C(204, 200, 188), M.Metal)
local cols, rows = 13, 2
for c = 0, cols - 1 do
  for r = 0, rows - 1 do
    local x = -1 - lockW / 2 + (c + 0.5) * lockW / cols
    local y = 0.3 + (r + 0.5) * (lockH - 0.5) / rows
    local dr = P(bk, "LockerDoor", V(lockW / cols - 0.2, (lockH - 0.5) / rows - 0.2, 0.1), CF(at(x, Z1 - lockD - 0.05, y)), C(214, 210, 198), M.Metal)
    dr:SetAttribute("Col", c); dr:SetAttribute("Row", r)
    P(bk, "Latch", V(0.4, 0.12, 0.08), CF(at(x + lockW / cols / 2 - 0.5, Z1 - lockD - 0.12, y + 0.3)), metalDark, M.Metal)
    P(bk, "NameTag", V(0.9, 0.25, 0.04), CF(at(x, Z1 - lockD - 0.12, y + 0.55)), C(246, 244, 236))
  end
end
P(bk, "LockerTop", V(lockW, 0.12, lockD + 0.1), CF(at(-1, Z1 - lockD / 2, lockH + 0.06)), C(190, 186, 176), M.Metal)
for k = 0, 5 do   -- bags and a ball on top of the lockers
  local c = ({ C(40, 44, 60), C(80, 50, 40), C(40, 44, 60), C(140, 40, 40), C(40, 44, 60), C(60, 80, 60) })[k + 1]
  P(bk, "BagOnTop", V(1.6, 1.1, 0.9), CF(at(-12 + k * 4.2 + rnd:NextNumber(-0.5, 0.5), Z1 - 1, lockH + 0.65)) * CFrame.Angles(0, rad(rnd:NextNumber(-12, 12)), 0), c, M.Fabric)
end
P(bk, "Ball", V(1.2, 1.2, 1.2), CF(at(11, Z1 - 0.9, lockH + 0.7)), C(220, 120, 50), M.Fabric, Enum.PartType.Ball)
P(bk, "CleaningLocker", V(2.6, 6.2, 1.7), CF(at(X1 - 1.6, Z1 - 0.85, 3.1)), C(176, 182, 186), M.Metal)
P(bk, "CleaningVent", V(1.6, 0.5, 0.05), CF(at(X1 - 1.6, Z1 - 1.72, 5.4)), metalDark, M.Metal)
local cb = P(bk, "CorkBoard", V(18, 3.4, 0.15), CF(at(-2, Z1 - 0.1, 7.4)), cork, M.Fabric)
for k = 0, 13 do
  local c = ({ C(246, 244, 236), C(250, 214, 214), C(214, 232, 250), C(246, 236, 190), C(214, 240, 214) })[k % 5 + 1]
  P(bk, "Poster", V(1.6, 1.4, 0.04), CF(at(-10 + (k % 7) * 2.4 + rnd:NextNumber(-0.3, 0.3), Z1 - 0.2, 8.2 - math.floor(k / 7) * 1.7)) * CFrame.Angles(0, 0, rad(rnd:NextNumber(-4, 4))), c)
end
local bs = G("Bookshelf", bk)
P(bs, "Body", V(3.2, 4.6, 1.4), CF(at(X0 + 2, Z1 - 0.7, 2.3)), wood, M.Wood)
for r = 0, 2 do
  for k = 0, 6 do
    P(bs, "Book", V(0.32, 1.1 + rnd:NextNumber(-0.2, 0.2), 1), CF(at(X0 + 0.8 + k * 0.38, Z1 - 0.8, 0.9 + r * 1.45)), ({ C(140, 40, 40), C(40, 70, 130), C(200, 170, 80), C(60, 100, 70), C(230, 226, 214) })[(k + r) % 5 + 1])
  end
end
cyl(bk, "Globe", 1.2, 0.2, CF(at(X0 + 2, Z1 - 0.7, 4.75)), metalDark, M.Metal)
P(bk, "GlobeBall", V(1.4, 1.4, 1.4), CF(at(X0 + 2, Z1 - 0.7, 5.6)), C(80, 140, 190), M.SmoothPlastic, Enum.PartType.Ball)
P(bk, "Broom", V(0.2, 5, 0.2), CF(at(X1 - 3.2, Z1 - 0.4, 2.5)) * CFrame.Angles(rad(-10), 0, 0), woodPale, M.Wood)
P(bk, "BroomHead", V(1.2, 0.8, 0.3), CF(at(X1 - 3.2, Z1 - 0.05, 0.4)), C(170, 140, 90), M.Fabric)

-- ===== fluorescent tubes (two rows of three, hung on short rods) =====
local lt = G("Tubes")
for _, x in { -7, 7 } do
  for _, z in { -11, 0, 11 } do
    P(lt, "Rod", V(0.08, 0.8, 0.08), CF(at(x, z - 2, H - 0.4)), metal, M.Metal)
    P(lt, "Rod", V(0.08, 0.8, 0.08), CF(at(x, z + 2, H - 0.4)), metal, M.Metal)
    P(lt, "Housing", V(0.7, 0.25, 5.4), CF(at(x, z, H - 0.9)), C(226, 226, 222), M.Metal)
    local tube = P(lt, "Tube", V(0.25, 0.25, 5), CF(at(x, z, H - 1.12)), C(196, 204, 206), M.Neon)
    local sl = Instance.new("SurfaceLight"); sl.Face = Enum.NormalId.Bottom; sl.Color = C(236, 242, 246); sl.Brightness = 0.55
    sl.Range = 14; sl.Angle = 110; sl.Shadows = false; sl.Parent = tube
  end
end

-- ===== desks: 6 columns x 6 rows, single desks, chairs behind (students face -Z) =====
local dk = G("Desks")
local COLS, ROWS = { -11, -6.6, -2.2, 2.2, 6.6, 11 }, { -9, -5, -1, 3, 7, 11 }
local bagCol = { C(36, 40, 56), C(36, 40, 56), C(70, 46, 36), C(36, 40, 56), C(120, 40, 40) }
local function desk(name, x, z, jit)
  local m = G(name, dk)
  local cf = CF(at(x, z, 0)) * CFrame.Angles(0, rad(jit), 0)
  local function p(n, s, off, c, mt) return P(m, n, s, cf * CF(off), c, mt) end
  m.PrimaryPart = p("Top", V(2.3, 0.15, 1.7), V(0, 3.45, 0), woodPale, M.Wood)
  p("TopEdge", V(2.34, 0.1, 1.74), V(0, 3.33, 0), C(120, 100, 70))
  p("Tray", V(2.1, 0.3, 1.4), V(0, 3.13, -0.1), metal, M.Metal)
  for _, sx in { -1.05, 1.05 } do
    p("Leg", V(0.12, 3.3, 0.12), V(sx, 1.65, -0.7), metalDark, M.Metal); p("Leg", V(0.12, 3.3, 0.12), V(sx, 1.65, 0.7), metalDark, M.Metal)
    p("Foot", V(0.12, 0.12, 1.5), V(sx, 0.06, 0), metalDark, M.Metal)
  end
  p("Hook", V(0.1, 0.1, 0.3), V(1.18, 3.15, 0), metalDark, M.Metal)
  -- chair: seat top y 2.0, behind the desk
  local cc = cf * CF(0, 0, 1.75) * CFrame.Angles(0, rad(rnd:NextNumber(-6, 6)), 0)
  local function q(n, s, off, c, mt) return P(m, n, s, cc * CF(off), c, mt) end
  q("Seat", V(1.7, 0.15, 1.6), V(0, 1.93, 0), chair, M.Wood)
  q("Back", V(1.7, 1.1, 0.12), V(0, 2.95, 0.78), chair, M.Wood)
  for _, sx in { -0.75, 0.75 } do
    q("ChairLeg", V(0.1, 1.9, 0.1), V(sx, 0.95, -0.7), metalDark, M.Metal); q("ChairLeg", V(0.1, 2.9, 0.1), V(sx, 1.45, 0.72), metalDark, M.Metal)
  end
  return m, cf
end
local n = 0
for r, z in ROWS do
  for c, x in COLS do
    n += 1
    local isMC = (c == 1 and r == #ROWS)
    local m, cf = desk(isMC and "MC" or string.format("D%d_%d", r, c), x, z, isMC and 0 or rnd:NextNumber(-3, 3))
    if not isMC and rnd:NextNumber() < 0.6 then   -- a school bag on the side hook
      P(m, "Bag", V(0.4, 1.2, 1.3), cf * CF(1.4, 2.55, 0) * CFrame.Angles(0, 0, rad(4)), bagCol[rnd:NextInteger(1, #bagCol)], M.Fabric)
    end
    if not isMC and rnd:NextNumber() < 0.45 then   -- a textbook / notebook on top
      P(m, "Book", V(1.0, 0.12, 1.3), cf * CF(rnd:NextNumber(-0.5, 0.5), 3.59, 0) * CFrame.Angles(0, rad(rnd:NextNumber(-20, 20)), 0), ({ C(230, 226, 214), C(80, 120, 170), C(200, 90, 80) })[rnd:NextInteger(1, 3)])
    end
  end
  task.wait()
end
-- MC's desk: the purple words (toggle MCDesk.Words), his bag on the hook
do
  local mc = dk.MC; local top = mc.Top
  local words = Instance.new("Folder"); words.Name = "Words"; words.Parent = mc
  local w = P(mc, "DeskWords", V(2.2, 0.01, 1.6), top.CFrame * CF(0, 0.08, 0), woodPale); w.Transparency = 1; w.CanQuery = false
  local g = Instance.new("SurfaceGui"); g.Name = "Words"; g.Face = Enum.NormalId.Top; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 120; g.LightInfluence = 1; g.Parent = w
  local pos = { { 0.05, 0.05, -8 }, { 0.45, 0.35, 6 }, { 0.15, 0.62, -4 } }
  for i, s in SIGNS.desk do
    local t = Instance.new("TextLabel"); t.BackgroundTransparency = 1; t.Size = UDim2.fromScale(0.55, 0.3); t.Position = UDim2.fromScale(pos[i][1], pos[i][2])
    t.Rotation = pos[i][3]; t.Text = s; t.Font = Enum.Font.PermanentMarker; t.TextScaled = true; t.TextColor3 = C(120, 40, 170); t.Parent = g
  end
  P(mc, "Bag", V(0.4, 1.2, 1.3), top.CFrame * CF(1.4, -0.9, 0) * CFrame.Angles(0, 0, rad(4)), C(36, 40, 56), M.Fabric)
end
-- a few papers on the floor near the back
for k = 1, 5 do P(root, "FloorPaper", V(0.9, 0.03, 1.2), CF(at(rnd:NextNumber(-12, 12), rnd:NextNumber(6, 15), 0.02)) * CFrame.Angles(0, rad(rnd:NextNumber(0, 180)), 0), C(244, 242, 234)) end

-- ===== outside the window: the 2nd floor over the yard, the old sakura by the back-row window =====
local out = G("Outside")
local GY = -12   -- yard level
-- the building front (spandrels under these windows) is library/sets/school/build.luau
P(out, "Ledge", V(2, 0.4, D + 30), CF(at(X0 - 2, 0, -0.2)), C(190, 184, 172), M.Concrete)
P(out, "Yard", V(260, 1, 260), CF(at(X0 - 130, 0, GY - 0.5)), C(176, 150, 112), M.Ground)
P(out, "YardPath", V(14, 0.05, 260), CF(at(X0 - 10, 0, GY + 0.03)), C(156, 140, 120), M.Concrete)
for z = -120, 120, 8 do   -- fence at the far side of the sports ground
  P(out, "FencePost", V(0.4, 9, 0.4), CF(at(X0 - 150, z, GY + 4.5)), C(70, 90, 80), M.Metal)
end
local fn = P(out, "FenceMesh", V(0.2, 8, 240), CF(at(X0 - 150, 0, GY + 4)), C(80, 110, 96), M.DiamondPlate); fn.Transparency = 0.5
-- the far building across the yard (gym) and houses/hills beyond the fence give the window a world
P(out, "Gym", V(30, 22, 60), CF(at(X0 - 120, -30, GY + 11)), C(200, 196, 186), M.Concrete)
P(out, "GymRoof", V(32, 2, 62), CF(at(X0 - 120, -30, GY + 23)), C(110, 120, 130), M.Metal)
for k = 0, 7 do P(out, "GymWin", V(0.2, 3, 5), CF(at(X0 - 104.9, -52 + k * 6.4, GY + 15)), C(150, 170, 186), M.Glass) end
for k = 0, 9 do
  local h = rnd:NextNumber(8, 16)
  P(out, "House", V(14, h, 12), CF(at(X0 - 175 - rnd:NextNumber(0, 20), -100 + k * 22, GY + h / 2)), ({ C(210, 200, 186), C(196, 184, 170), C(220, 214, 200) })[k % 3 + 1], M.Concrete)
  P(out, "HouseRoof", V(15, 1.2, 13), CF(at(X0 - 175, -100 + k * 22, GY + h + 0.6)), ({ C(70, 80, 100), C(120, 70, 60), C(90, 96, 104) })[k % 3 + 1], M.Slate)
end
P(out, "Hills", V(40, 60, 400), CF(at(X0 - 300, 0, GY + 10)), C(110, 140, 100), M.Grass)
-- sakura: trunk + spreading branches + layered blossom clusters, petals drifting past the windows
local sk = G("Sakura", out)
local base = at(X0 - 9, 9, GY)
local bark, barkDark = C(92, 66, 56), C(66, 48, 42)
-- an old tree: a thick tapered trunk that leans a little, then 5 main limbs that each fork twice; a dense, low, rounded
-- crown of blossom clusters on every twig end (Old Souls trees are round blob crowns, not sticks with balls on top)
local function limb(a, b, d0, d1, col)
  local n = 3
  for k = 0, n - 1 do
    local p0, p1 = a:Lerp(b, k / n), a:Lerp(b, (k + 1) / n)
    local d = d0 + (d1 - d0) * (k + 0.5) / n
    P(sk, "Limb", V(d, d, (p1 - p0).Magnitude + d * 0.6), CFrame.lookAt((p0 + p1) / 2, p1), col or bark, M.Wood)
  end
end
local top = base + V(-0.8, 9, 0.4)
limb(base, top, 3.0, 2.2, barkDark)
P(sk, "Roots", V(4.4, 1, 4.4), CF(base + V(0, 0.4, 0)), barkDark, M.Wood, Enum.PartType.Ball)
local ends = {}
for k = 0, 4 do
  local a = rad(95 + k * 42 + rnd:NextNumber(-8, 8))   -- away from the building (+X is the classroom wall)
  local dir = V(math.cos(a), rnd:NextNumber(0.45, 0.8), math.sin(a)).Unit
  local m1 = top + dir * rnd:NextNumber(5, 7)
  limb(top, m1, 1.6, 1.1)
  for f = -1, 1, 2 do
    local a2 = a + f * rad(rnd:NextNumber(20, 35))
    local d2 = V(math.cos(a2), rnd:NextNumber(0.2, 0.6), math.sin(a2)).Unit
    local m2 = m1 + d2 * rnd:NextNumber(4, 6)
    limb(m1, m2, 1.0, 0.6)
    ends[#ends + 1] = m2
    local tw = m2 + V(math.cos(a2 + f * 0.5), 0.5, math.sin(a2 + f * 0.5)).Unit * 3
    limb(m2, tw, 0.5, 0.3); ends[#ends + 1] = tw
  end
end
local pinks = { C(232, 150, 182), C(240, 172, 198), C(222, 132, 170), C(246, 190, 210), C(236, 160, 190) }
local function blossom(c, s)
  c = V(math.min(c.X, O.X + X0 - 2.2 - s / 2), c.Y, c.Z)   -- never through the window wall
  for k = 1, 3 do   -- chunky blocky clump (balls read as balloons)
    local q = s * rnd:NextNumber(0.55, 0.8)
    P(sk, "Blossom", V(q, q * 0.7, q), CF(c + V(rnd:NextNumber(-0.3, 0.3), rnd:NextNumber(-0.2, 0.2), rnd:NextNumber(-0.3, 0.3)) * s)
      * CFrame.Angles(rad(rnd:NextNumber(-25, 25)), rad(rnd:NextNumber(0, 90)), rad(rnd:NextNumber(-25, 25))), pinks[rnd:NextInteger(1, #pinks)], M.Fabric)
  end
end
for _, e in ends do for k = 1, 5 do blossom(e + V(rnd:NextNumber(-2.2, 2.2), rnd:NextNumber(-1, 1.6), rnd:NextNumber(-2.2, 2.2)), rnd:NextNumber(3, 5.5)) end end
-- the crown body: an ellipsoid shell of clusters round the limbs so no sky shows through the middle
local cc = top + V(-2, 5, 0)
for k = 1, 60 do
  local u, v = rnd:NextNumber(0, 2 * math.pi), rnd:NextNumber(-0.35, 1)
  local r = math.sqrt(1 - v * v)
  blossom(cc + V(math.cos(u) * r * 10, v * 5.5, math.sin(u) * r * 10), rnd:NextNumber(3.5, 6))
end
-- a few low hanging clusters and fallen petals on the ground
for k = 1, 8 do blossom(cc + V(rnd:NextNumber(-9, 6), rnd:NextNumber(-6.5, -4), rnd:NextNumber(-9, 9)), rnd:NextNumber(2, 3.2)) end
for k = 1, 40 do
  local a, r = rnd:NextNumber(0, 2 * math.pi), rnd:NextNumber(1, 12)
  P(sk, "Fallen", V(0.5, 0.04, 0.4), CF(base + V(math.cos(a) * r, 0.03, math.sin(a) * r)) * CFrame.Angles(0, a, 0), pinks[rnd:NextInteger(1, #pinks)])
end
local em = P(sk, "PetalSource", V(16, 1, 22), CF(base + V(-2, 16, 0)), C(0, 0, 0)); em.Transparency = 1; em.CanQuery = false; em.CanCollide = false
local pe = Instance.new("ParticleEmitter"); pe.Color = ColorSequence.new(C(250, 200, 216)); pe.Size = NumberSequence.new(0.18)
pe.Rate = 14; pe.Lifetime = NumberRange.new(6, 9); pe.Speed = NumberRange.new(0.5, 1.5); pe.Acceleration = V(1.2, -1.4, 0)
pe.Rotation = NumberRange.new(0, 360); pe.RotSpeed = NumberRange.new(-90, 90); pe.SpreadAngle = Vector2.new(60, 60)
pe.Shape = Enum.ParticleEmitterShape.Box; pe.LightInfluence = 1; pe.Parent = em

-- ===== V1 detail pass (Back Row V1 look_check detail 0.79x: the teacher stood at a blank stretch of board, the back
-- door had a bare wall, the desk insert was one flat slab). Revert this block if it reads busier than Old Souls. =====
local dz = G("DetailV1")
-- 1. board behind the teacher's spot (x 0..6): a worked example, a sketched parabola, homework
local function chalkAt(s, x, y, w, h, sz, col)
  local p = P(dz, "ChalkText", V(w, h, 0.02), CF(at(x, Z0 + 0.19, y)), board); p.Transparency = 1; p.CanQuery = false
  local t = text(p, Enum.NormalId.Back, s, col or chalk, Enum.Font.PatrickHand, 80); t.TextScaled = false; t.TextSize = sz
  t.TextXAlignment = Enum.TextXAlignment.Left; t.TextYAlignment = Enum.TextYAlignment.Top; t.TextTransparency = 0.1
end
chalkAt("例題 1\ny = 2x² − 4x + 1\n  = 2(x − 1)² − 1\n頂点 (1, −1)", 3.2, 7.2, 5.4, 2.6, 46)
chalkAt("宿題  p.38  ① 〜 ⑤", 3.0, 4.4, 5, 0.7, 40, C(240, 220, 110))
for i = -6, 6 do   -- a chalk parabola: short dashes along y = x²
  local x0, x1 = i * 0.18, (i + 1) * 0.18
  local a0, a1 = V(x0, x0 * x0 * 2.2, 0), V(x1, x1 * x1 * 2.2, 0)
  local mid, len = (a0 + a1) / 2, (a1 - a0).Magnitude
  P(dz, "ChalkLine", V(len, 0.05, 0.02), CF(at(5.9 + mid.X, Z0 + 0.18, 4.9 + mid.Y)) * CFrame.Angles(0, 0, math.atan2(a1.Y - a0.Y, a1.X - a0.X)), chalk)
end
P(dz, "ChalkAxisX", V(3, 0.04, 0.02), CF(at(5.9, Z0 + 0.18, 4.9)), chalk)
P(dz, "ChalkAxisY", V(0.04, 2.6, 0.02), CF(at(5.9, Z0 + 0.18, 5.9)), chalk)
-- 2. back door, class side (wall x = X1, door z 11..15, right of it as the s2 lens sees it): class notice board, timetable, switch, posters
P(dz, "DoorBoard", V(0.12, 2.6, 3.4), CF(at(X1 - 0.08, 16.8, 5.2)), cork, M.Fabric)
P(dz, "DoorBoardFrame", V(0.14, 2.8, 3.6), CF(at(X1 - 0.06, 16.8, 5.2)), C(120, 96, 70), M.Wood)
local pc = { C(246, 244, 236), C(196, 224, 244), C(246, 200, 210), C(250, 236, 170), C(214, 236, 200) }
for k, q in { { 15.8, 5.8, 0.8, 1.0 }, { 16.8, 5.9, 0.9, 0.7 }, { 17.7, 5.6, 0.7, 1.1 }, { 16.0, 4.6, 1.0, 0.8 }, { 17.2, 4.5, 1.2, 0.9 } } do
  P(dz, "Notice", V(0.04, q[4], q[3]), CF(at(X1 - 0.16, q[1], q[2])) * CFrame.Angles(math.rad((k % 3 - 1) * 3), 0, 0), pc[k])
  P(dz, "Pin", V(0.08, 0.1, 0.1), CF(at(X1 - 0.2, q[1], q[2] + q[4] / 2 - 0.1)), C(200, 40, 40))
end
P(dz, "Timetable", V(0.04, 1.6, 1.2), CF(at(X1 - 0.1, 18.2, 7.4)), C(248, 248, 240))
for r = 0, 5 do P(dz, "TTLine", V(0.02, 0.03, 1.1), CF(at(X1 - 0.13, 18.2, 6.8 + r * 0.25)), C(90, 110, 150)) end
P(dz, "Switch", V(0.08, 0.5, 0.35), CF(at(X1 - 0.06, 18.6, 4.0)), C(236, 234, 226))
P(dz, "Clock", V(0.1, 1, 1), CF(at(X1 - 0.08, 17.8, 8.6)), C(240, 240, 236), M.SmoothPlastic, Enum.PartType.Cylinder)
-- 3. MC's desk top (desk (1,6): x -11, z 11, top 3.525): pencil, eraser and its crumbs, a ruler, old pencil scribbles
local top = 3.53
P(dz, "Pencil", V(1.1, 0.07, 0.07), CF(at(-11.6, 10.45, top + 0.035)) * CFrame.Angles(0, math.rad(18), 0), C(236, 196, 60))
P(dz, "PencilTip", V(0.12, 0.05, 0.05), CF(at(-12.12, 10.62, top + 0.035)) * CFrame.Angles(0, math.rad(18), 0), C(60, 50, 44))
P(dz, "Eraser", V(0.35, 0.12, 0.2), CF(at(-10.2, 11.6, top + 0.06)) * CFrame.Angles(0, math.rad(-12), 0), C(246, 246, 240))
P(dz, "EraserSleeve", V(0.2, 0.13, 0.21), CF(at(-10.24, 11.6, top + 0.065)) * CFrame.Angles(0, math.rad(-12), 0), C(60, 110, 200))
for i = 1, 7 do P(dz, "Crumb", V(0.06, 0.03, 0.04), CF(at(-10.6 + (i % 4) * 0.09, 11.35 + (i % 3) * 0.08, top + 0.015)) * CFrame.Angles(0, i, 0), C(150, 140, 150)) end
P(dz, "Ruler", V(0.25, 0.02, 1.5), CF(at(-10.15, 10.7, top + 0.01)) * CFrame.Angles(0, math.rad(6), 0), C(200, 230, 240))
local sc = P(dz, "Scribbles", V(2.1, 0.01, 1.5), CF(at(-11, 11, top + 0.004)), cream); sc.Transparency = 1; sc.CanQuery = false
local st = text(sc, Enum.NormalId.Top, "  2-A          ♡\n                 |||| |||| |\n 田中           ☆  ", C(120, 116, 112), Enum.Font.PatrickHand, 60)
st.TextScaled = false; st.TextSize = 26; st.TextTransparency = 0.45; st.TextXAlignment = Enum.TextXAlignment.Left

-- ===== Back Row block-2 detail pass (per-shot detail 0.17-0.77x on the cubby inserts s26-s28, the through-door
-- wides s17/s29 and the back-corner shots): names on the cubby tags, stickers and scuffs on the doors, notices on the
-- corridor side of the class wall by both doors. Revert this block if it reads busier than Old Souls. =====
local d2 = G("DetailB2")
local NAMES = { "佐藤", "鈴木", "高橋", "田中", "伊藤", "渡辺", "山本", "中村", "小林", "加藤", "吉田", "山田", "佐々木",
  "山口", "松本", "井上", "木村", "林", "清水", "斎藤", "山崎", "森", "池田", "橋本", "阿部", "石川" }
local STICK = { C(236, 92, 110), C(92, 170, 230), C(250, 206, 70), C(120, 200, 120), C(190, 120, 220), C(250, 150, 70) }
local k = 0
for _, tg in bk:GetChildren() do
  if tg.Name == "NameTag" then
    k += 1
    local t = text(tg, Enum.NormalId.Front, NAMES[(k - 1) % #NAMES + 1], C(40, 44, 60), Enum.Font.GothamBold, 80)
  elseif tg.Name == "LockerDoor" then
    local cf = tg.CFrame
    for j = 1, rnd:NextInteger(0, 3) do   -- stickers
      local sz = rnd:NextNumber(0.18, 0.4)
      local st = P(d2, "Sticker", V(sz, sz * rnd:NextNumber(0.7, 1.2), 0.02), cf * CF(rnd:NextNumber(-0.6, 0.6), rnd:NextNumber(-0.55, 0.25), -0.07) * CFrame.Angles(0, 0, rnd:NextNumber(-0.4, 0.4)), STICK[rnd:NextInteger(1, #STICK)])
      if rnd:NextNumber() < 0.5 then st.Shape = Enum.PartType.Cylinder; st.Size = V(0.02, sz, sz); st.CFrame = st.CFrame * CFrame.Angles(0, rad(90), 0) end
    end
    for j = 1, rnd:NextInteger(1, 4) do   -- scuffs and scratches
      P(d2, "Scuff", V(rnd:NextNumber(0.2, 0.7), 0.025, 0.02), cf * CF(rnd:NextNumber(-0.6, 0.6), rnd:NextNumber(-0.7, 0.3), -0.065) * CFrame.Angles(0, 0, rnd:NextNumber(-0.5, 0.5)), C(170, 166, 156))
    end
    for j = 0, 2 do P(d2, "Vent", V(0.9, 0.05, 0.02), cf * CF(0, -0.55 + j * 0.12, -0.065), C(150, 146, 138)) end
  end
end
-- corridor side of the class wall (x X1 + 0.6, facing +X): notices, a club poster, a duty chart by each door
local NOTE = { { "保健だより", C(250, 250, 240), C(200, 60, 60) }, { "図書室 新着", C(236, 246, 252), C(40, 90, 160) }, { "美術部 部員募集!", C(255, 236, 214), C(200, 100, 40) },
  { "掃除当番表", C(246, 246, 238), C(40, 40, 40) }, { "文化祭 まで 12日", C(250, 226, 236), C(190, 40, 100) }, { "落とし物", C(240, 248, 232), C(60, 120, 60) } }
for i, z in { -19.2, -8.6, 8.2, 18.4, -6.4, 6.0 } do
  local nt = NOTE[i]; local w, h = rnd:NextNumber(1.6, 2.4), rnd:NextNumber(2.0, 2.8)
  local bd = P(d2, "CorrNotice", V(0.04, h, w), CF(at(X1 + 1.14, z, rnd:NextNumber(4.2, 5.6))) * CFrame.Angles(0, 0, rnd:NextNumber(-0.03, 0.03)), nt[2])
  local t = text(bd, Enum.NormalId.Right, nt[1], nt[3], Enum.Font.GothamBold, 60); t.Size = UDim2.fromScale(1, 0.3)
  for j = 1, 4 do P(d2, "CorrLine", V(0.02, 0.06, w * 0.8), bd.CFrame * CF(0.03, h * 0.15 - j * h * 0.13, 0), C(150, 150, 150)) end
  P(d2, "Pin", V(0.08, 0.12, 0.12), bd.CFrame * CF(0.05, h / 2 - 0.15, 0), STICK[i])
end

-- stage-3 rule: smooth parts, texture only on big surfaces (busy small textures failed edges/detail on tune_check)
local KEEP = { [M.Glass] = true, [M.Neon] = true, [M.SmoothPlastic] = true, [M.Grass] = true, [M.Ground] = true }
for _, d in root:GetDescendants() do
  if d:IsA("BasePart") and not KEEP[d.Material] then
    local s = d.Size; local a, b, c = math.max(s.X, s.Y, s.Z), s.X + s.Y + s.Z, 0
    c = b - a - math.min(s.X, s.Y, s.Z)   -- middle dimension
    if a * c < 120 then d.Material = M.SmoothPlastic end
  end
end
root.Parent = workspace
local parts, lights = 0, 0
for _, d in root:GetDescendants() do if d:IsA("BasePart") then parts += 1 elseif d:IsA("Light") then lights += 1 end end
return string.format("SetClass built: %d parts, %d lights, %d desks", parts, lights, n)
