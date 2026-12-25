-- Wickham: the lamplighter's hall inside Works, with the wall of switches (one for every house in town, the baby's
-- bootee on no. 9, and the old unnamed knife switch in the corner). Ported from the rejected Lamp Lane set's hall.
-- Run: run_wick.py props+tableware+hall. Lining walls are Models named Flat_* so a shot can hide the one the lens stands behind.
local H = reset("Hall")
local wb = B("Works")
local FY = 1.30   -- just over the building's own floor (1.4): at 0.75 the rug and every foot were sunk in it
                                                                  -- floor top above the building's base
-- old hall coordinates (x -4.6..20.6, z 159.8..176.2, floor y 0.6) mapped into the works; x is mirrored so Mr. Pike's
-- chair sits by HIS window (works local x +8.75) and the nameless switch is at the viewer's right
local function at(x, z, y) return (wb.cf * CF(-(x - 8) * 0.96, (y or 0) - 0.6 + FY, z - 168)).Position end
do
  local wz = 168
  local m = G("WorksInside", H)
  local x0, x1, zf, zb, y0, top = -4.6, 20.6, 159.8, 176.2, 0.6, 23.3
  -- inner skin: dark boards low, sooty plaster above
  local fb = G("Flat_Front", m)
  wall(fb, "Wall", wb.cf * CF(0, FY, -8.2), 24.4, top - y0, 0.2, { { -3.0, 3.0, 0, 10.2 }, { 6.5, 11, 3.6, 9.1 } }, C(92, 88, 86), M.Plaster)
  for _, e in { -1, 1 } do
    local sd = G(e == -1 and "Flat_Left" or "Flat_Right", m)
    P(sd, "Wall", V(0.2, top - y0, 16.4), CF(at(e == -1 and x0 or x1, wz, (top + y0) / 2)), C(92, 88, 86), M.Plaster)
    P(sd, "Boards", V(0.12, 5, 16.4), CF(at((e == -1 and x0 or x1) - e * 0.14, wz, y0 + 2.5)), C(70, 54, 42), M.WoodPlanks)
  end
  P(m, "Ceiling", V(25.2, 0.2, 16.4), CF(at(8, wz, top - 0.1)), C(64, 50, 40), M.WoodPlanks)   -- plaster this size read as rock
  for k = 0, 3 do P(m, "Beam", V(25.2, 0.9, 0.7), CF(at(8, zf + 2 + k * 4.2, top - 0.6)), woodDark, M.Wood) end
  P(m, "FloorBoards", V(25.2, 0.12, 16.4), CF(at(8, wz, y0 + 0.06)), C(84, 66, 50), M.WoodPlanks)
  -- THE WALL: boards, a switch for every house in town
  local wl = G("SwitchWall", m)
  local zw = zb - 0.25
  P(wl, "Backing", V(25.2, top - y0, 0.3), CF(at(8, zb - 0.1, (top + y0) / 2)), C(46, 36, 30), M.WoodPlanks)
  local streets = { "QUAY STREET", "LAMP STREET", "CHAPEL ROW", "CHURCH HILL", "TANNERS YARD", "BELL COURT", "FERRY ROAD", "COOPERS END", "HIGH CROSS",
    "ROPE WALK", "SALT LANE", "ORCHARD ROW", "KILN STREET", "MARKET GATE", "ABBEY STEPS", "NORTH BANK" }
  local cols, rows = 20, 16
  local function sw(x, y, name, up, big)
    local s = G(name, wl)
    local k = big and 1.5 or 1
    P(s, "Plate", V(0.62 * k, 0.92 * k, 0.08), CF(at(x, zw - 0.06, y)), big and C(92, 70, 48) or C(40, 40, 44), big and M.Wood or M.Metal)
    P(s, "Hinge", V(0.3 * k, 0.12 * k, 0.16), CF(at(x, zw - 0.16, y - 0.08 * k)), brass, M.Metal)
    local pivot = CF(at(x, zw - 0.18, y - 0.08 * k))
    -- NEGATIVE angles: the wall is at +z, so a positive turn sank every lever into its plate (the port mirrored the room; found 2026-12-25)
    local lv = P(s, "Lever", V(0.12 * k, 0.5 * k, 0.12 * k), pivot * A(rad(up and -40 or -140), 0, 0) * CF(0, 0.25 * k, 0), brass, M.Metal)
    ball(s, "Knob", 0.2 * k, pivot * A(rad(up and -40 or -140), 0, 0) * CF(0, 0.52 * k, 0), C(98, 26, 24), M.SmoothPlastic)
    s:SetAttribute("Pivot", pivot); s:SetAttribute("UpDeg", -40); s:SetAttribute("DownDeg", -140)   -- a shot sets Lever = Pivot * Angles(rad(deg), 0, 0) * (0, 0.25 K, 0), Knob the same at 0.52 K
    P(s, "Tag", V(0.76 * k, 0.26 * k, 0.04), CF(at(x, zw - 0.115, y - 0.43 * k)), brass, M.Metal)
    local b = ball(s, "Bulb", 0.14 * k, CF(at(x + 0.2 * k, zw - 0.12, y + 0.34 * k)), up and C(255, 200, 110) or C(50, 40, 34), up and M.Neon or M.Glass); b.CastShadow = false
    s:SetAttribute("Up", up); s:SetAttribute("PivotX", x); s:SetAttribute("PivotY", y - 0.08 * k); s:SetAttribute("K", k)
    return s
  end
  -- "Every switch had a name": a number and a family on every tag, lettered on the side that faces the ROOM (Front; they
  -- were all on Back, against the wall, so the wall showed no names at all). Lamp Street's are the houses in the town.
  local LAMP = { "FERRIMAN", "BAXTER", "HOLLOWAY", "JOYNER", "PENROSE", "SALLOW", "ASHBY", "LOCKE", "HARPER", "SMITHSON", "TULLY", "MOSS", "FENN", "BRIAR", "COLE", "WREN" }
  local NAMES = { "ABBOT", "ALDER", "ARKWRIGHT", "BARLOW", "BECK", "BELL", "BIRCH", "BLYTHE", "BOLT", "BRAMBLE", "BRIGGS", "BROOK", "BURR", "CALLOW", "CARVER", "CHANDLER", "CLAY", "COBB", "COOPER", "CROFT",
    "CROWE", "DALE", "DEAN", "DRAPER", "DUNN", "EDGE", "ELM", "FARROW", "FIELD", "FINCH", "FLETCHER", "FORD", "FOX", "FROST", "GALE", "GARLAND", "GATES", "GLOVER", "GRANGE", "GREEN", "GROVE", "HALE", "HAWTHORN",
    "HAY", "HEATH", "HILL", "HOLT", "HOOPER", "HORN", "HURST", "KEEL", "KEMP", "KNOTT", "LARK", "LEE", "LOFT", "MARSH", "MASON", "MEAD", "MILLER", "NASH", "NORTH", "OAKES", "PAGE", "PARR", "PEEL", "PIPER",
    "POOLE", "POTTER", "QUILL", "REED", "RIDGE", "ROOK", "ROPER", "ROWE", "SAWYER", "SHAW", "SLATER", "SNOW", "STONE", "SWIFT", "TANNER", "THATCHER", "THORN", "TILL", "TURNER", "VALE", "WADE", "WAINWRIGHT", "WARD", "WEAVER", "WEBB", "WELLS", "WEST", "WICK", "WINTER", "YARROW" }
  local function nameTag(s, n, who)
    local g = gui(s.Tag, Enum.NormalId.Front, 200); local ink = C(34, 22, 12)
    label(g, tostring(n), 0.15, 0.5, 0.24, 0.9, ink, F); label(g, who, 0.62, 0.5, 0.68, 0.62, ink, F)
  end
  for r = 0, rows - 1 do
    local y = y0 + 2.6 + r * 1.3
    P(wl, "Board", V(21.4, 1.14, 0.14), CF(at(6.6, zw + 0.02, y - 0.02)), C(62, 46, 36), M.WoodPlanks)
    local np = P(wl, "StreetPlate", V(2.5, 0.5, 0.06), CF(at(-3.2, zw - 0.05, y)), C(28, 40, 70), M.Metal)
    label(gui(np, Enum.NormalId.Front, 70), streets[r + 1], 0.5, 0.5, 0.94, 0.8, C(236, 232, 220), F)
    for c = 0, cols - 1 do
      local x = -1.5 + c * 0.86
      local name, up = "Sw_" .. r .. "_" .. c, true
      if r == 1 and c >= 2 and c <= 17 then
        local n = c - 1                           -- Lamp Street: houses 1..16
        name = "Sw_" .. n; up = n ~= 7
        local s = sw(x, y, name, up)
        nameTag(s, n, LAMP[n]); s:SetAttribute("House", n)
      else
        nameTag(sw(x, y, name, up), c + 1, NAMES[(r * 31 + c * 7) % #NAMES + 1])
      end
    end
    if r % 4 == 3 then task.wait() end
  end
  -- number 9, the new baby: a knitted bootee hangs on its tag
  local s9 = wl.Sw_9
  local px, py = s9:GetAttribute("PivotX"), s9:GetAttribute("PivotY")
  P(s9, "BooteeString", V(0.03, 0.3, 0.03), CF(at(px - 0.2, zw - 0.14, py - 0.5)), C(236, 232, 222), M.Fabric)
  P(s9, "Bootee", V(0.22, 0.2, 0.3), CF(at(px - 0.2, zw - 0.2, py - 0.72)), C(244, 190, 200), M.Fabric)
  P(s9, "BooteeCuff", V(0.24, 0.16, 0.2), CF(at(px - 0.2, zw - 0.16, py - 0.6)), C(250, 236, 236), M.Fabric)
  local pt = P(s9, "PaperTag", V(0.5, 0.2, 0.02), CF(at(px + 0.2, zw - 0.14, py - 0.66)) * A(0, 0, rad(6)), C(240, 232, 208), M.SmoothPlastic)   -- the newest name on the wall, on paper: no brass yet
  label(gui(pt, Enum.NormalId.Front, 220), "BABY ROSE", 0.5, 0.5, 0.9, 0.8, C(150, 60, 80), Enum.Font.PatrickHand)
  -- conduits climbing from the boards into a trunk under the ceiling
  for c = 0, cols - 1, 2 do cyl(wl, "Conduit", 0.1, 1.6, CF(at(-1.5 + c * 0.86, zw - 0.12, top - 1.7)), C(60, 56, 50), M.Metal) end
  P(wl, "Trunk", V(22, 0.5, 0.5), CF(at(6.6, zw - 0.25, top - 0.9)), C(50, 46, 44), M.Metal)
  local hd = P(wl, "Header", V(9, 1.1, 0.12), CF(at(6.6, zw - 0.1, y0 + 1.25)), C(34, 34, 38), M.Metal)
  label(gui(hd, Enum.NormalId.Front, 60), "ONE LIGHT FOR EVERY HOUSE", 0.5, 0.5, 0.94, 0.7, C(214, 178, 96), Enum.Font.Antique)
  -- THE NAMELESS SWITCH: alone in the bottom right corner, older than everything else in the hall. A real model (board, lever,
  -- brackets, an EMPTY name frame); the first one was built from blocks. A shot moves it with  Lever.CFrame = Pivot * Angles(rad(deg), 0, 0) * LeverRest
  -- (UpDeg 0, DownDeg -115: the top comes out toward the room); its dust rides on it. WebLever tears when it moves.
  do
    local x, y = 19.3, y0 + 1.95
    local s = G("Sw_Nameless", wl)
    local c = CF(at(x, zw - 0.32, y)) * A(0, 0, rad(2.2))   -- hung a little crooked
    local m2 = gen(s, "OldSwitch", c, 1, C(150, 140, 126))
    for _, d in m2:GetChildren() do d.Parent = s end; m2:Destroy()
    s.lever.Name = "Lever"; s.board.Name = "OldBoard"; s.brackets.Name = "Brackets"; s["name plate frame"].Name = "NameFrame"
    local pivot = c * CF(0, -0.44, -0.12)
    s:SetAttribute("Pivot", pivot); s:SetAttribute("LeverRest", pivot:ToObjectSpace(s.Lever.CFrame)); s:SetAttribute("UpDeg", 0); s:SetAttribute("DownDeg", -115)
    dustShell(s, 0.024)
    -- dust heaped where nobody has wiped for sixty years: along the top of the board, on the handle, on the name frame
    for _, e in { { -0.5, 1.2, 0.1, 0.7, 0.34 }, { 0.12, 1.19, 0.12, 0.8, 0.36 }, { 0.62, 1.2, 0.1, 0.44, 0.3 }, { -0.2, 1.0, -0.2, 0.62, 0.26 }, { 0.3, 0.99, -0.2, 0.44, 0.24 }, { -0.3, -0.45, -0.18, 0.6, 0.2 }, { 0.28, -0.46, -0.18, 0.5, 0.2 } } do
      mound(s, c * CF(e[1], e[2], e[3]), e[4], e[5], 0.09).Name = (e[2] > 0.9 and e[2] < 1.1) and "LeverDust" or "BoardDust" end
    -- cobwebs: a big one in the corner over the board, one strung between the lever's two arms, one from the arm to the board's edge
    web(s, "WebCorner", CF(at(20.42, zw - 0.5, y + 1.22)) * A(0, rad(-28), 0) * CF(0.95, 0.95, 0), 1.9, 1.9)
    web(s, "WebLever", c * CF(0, 0.2, -0.27) * A(0, 0, rad(180)), 0.62, 0.95)
    web(s, "WebSide", c * CF(-0.66, 0.36, -0.2) * A(0, rad(14), rad(90)), 0.9, 0.55)
    s:SetAttribute("PivotX", x); s:SetAttribute("PivotY", y - 0.44)
  end
  -- MR. PIKE'S CORNER by the window: a wing-back armchair with a crocheted blanket, a side table with his mug and lamp-oil
  -- tin, a pot-bellied stove. Real models where a shot comes close (the first corner was blocks and cylinders).
  local pc = G("PikeCorner", m)
  local ax, az, K = -1.6, zf + 2.75, 1.22
  P(pc, "Rug", V(6.4, 0.06, 5.0), CF(at(ax + 1, az + 1.0, y0 + 0.15)), C(110, 60, 50), M.Fabric)
  for _, e in { -1, 1 } do P(pc, "RugBand", V(0.3, 0.064, 5.0), CF(at(ax + 1 + e * 2.7, az + 1.0, y0 + 0.152)), C(222, 178, 84), M.Fabric); P(pc, "RugLine", V(0.12, 0.064, 5.0), CF(at(ax + 1 + e * 2.3, az + 1.0, y0 + 0.152)), C(60, 74, 110), M.Fabric)
    fringe(pc, CF(at(ax + 1, az + 1.0, y0 + 0.2)) * CF(0, 0, e * 2.52) * A(rad(-e * 80), 0, 0), 6.2) end
  local ch = CF(at(ax, az, y0 + 0.12 + 4.42 * K / 2)) * A(0, math.pi, 0)              -- faces the wall of switches
  gen(pc, "Armchair", ch, K, C(108, 112, 104)).Name = "Armchair"
  -- where a shot seats him: SeatY = the cushion top above the floor, ArmY = the arm's top (1.73 and 2.33 at scale 1, measured)
  pc:SetAttribute("SeatY", 1.73 * K); pc:SetAttribute("ArmY", 2.33 * K); pc:SetAttribute("SeatAt", ch.Position)
  local bk = G("Blanket", pc); local top0 = ch * CF(0, 4.42 * K / 2 + 0.03, 1.28 * K)   -- the top edge of the chair back
  crochet(P(bk, "BlanketFront", V(2.3, 1.7, 0.08), top0 * CF(0, -0.8, -0.42) * A(rad(-9), 0, 0), C(44, 38, 50), M.Fabric), Enum.NormalId.Front, 4, 3, 0)
  crochet(P(bk, "BlanketTop", V(2.3, 0.08, 0.62), top0 * CF(0, 0.02, 0), C(44, 38, 50), M.Fabric), Enum.NormalId.Top, 4, 1, 2)
  crochet(P(bk, "BlanketBack", V(2.3, 1.5, 0.08), top0 * CF(0, -0.74, 0.32), C(44, 38, 50), M.Fabric), Enum.NormalId.Back, 4, 3, 1)
  fringe(bk, top0 * CF(0, -1.64, -0.56), 2.3)
  -- side table: a turned stem on three feet
  local tb = CF(at(ax + 3.05, az + 0.35, y0 + 0.12))
  rcyl(pc, "SideTable", 1.5, 0.13, tb * CF(0, 1.98, 0), woodDark, M.Wood, 0.04); cyl(pc, "SideStem", 0.2, 1.7, tb * CF(0, 1.13, 0), woodDark, M.Wood)
  ball(pc, "SideKnop", 0.38, tb * CF(0, 1.2, 0), woodDark, M.Wood); ball(pc, "SideKnop", 0.3, tb * CF(0, 0.5, 0), woodDark, M.Wood)
  for k = 0, 2 do P(pc, "SideFoot", V(0.16, 0.16, 0.78), tb * A(0, rad(k * 120 + 20), 0) * CF(0, 0.24, 0.34) * A(rad(24), 0, 0), woodDark, M.Wood) end
  cyl(pc, "Doily", 1.0, 0.02, tb * CF(0, 2.12, 0), C(232, 224, 204), M.Fabric)
  local mug = gen(pc, "PikeMug", tb * CF(-0.05, 2.13 + 0.3, 0.12) * A(0, rad(150), 0), 1.05); mug.Name = "Mug"
  cyl(mug, "Tea", 0.44, 0.02, mug:GetPivot() * CF(-0.07, 0.17, 0), C(112, 66, 36), M.SmoothPlastic); steam(pc, tb * CF(0, 2.75, 0.12), 0.24)
  -- the stove, its door toward the room, its pipe up to the roof; a scuttle of coal beside it
  local sv = CF(at(x0 + 1.55, wz + 1.5, y0 + 0.12)) * A(0, rad(90), 0)
  P(pc, "StoveSlab", V(3.2, 0.16, 3.2), sv * CF(0, 0.08, 0), C(96, 90, 86), M.Slate)
  gen(pc, "PotStove", sv * CF(0, 0.16 + 1.5 * 1.3, 0), 1.3, C(210, 206, 204)).Name = "PotStove"
  cyl(pc, "StovePipe", 0.62, top - y0 - 3.9, sv * CF(0, 3.5 + (top - y0 - 3.9) / 2, 0), C(44, 44, 48), M.Metal); for _, h in { 3.7, 7.6, 11.5, 15.4 } do cyl(pc, "PipeRing", 0.76, 0.14, sv * CF(0, h, 0), C(58, 58, 62), M.Metal) end
  local eye = P(pc, "StoveEye", V(0.2, 0.2, 0.2), sv * CF(0, 1.2, -1.5), C(255, 120, 50)); eye.Transparency = 1; eye.CastShadow = false; eye.CanQuery = false
  light(eye, C(255, 130, 60), 0.7, 10).Name = "Light"
  local sc = CF(at(x0 + 1.5, wz + 3.9, y0 + 0.12)) * A(0, rad(70), 0)
  rcyl(pc, "Scuttle", 1.1, 0.8, sc, C(74, 78, 86), M.Metal, 0.06); cyl(pc, "ScuttleRim", 1.2, 0.08, sc * CF(0, 0.82, 0), C(110, 114, 122), M.Metal)
  for k = 0, 6 do ell(pc, "Coal", V(0.4, 0.3, 0.36), sc * CF(math.cos(k * 0.9) * (k == 6 and 0 or 0.3), 0.84 + (k == 6 and 0.14 or 0), math.sin(k * 0.9) * (k == 6 and 0 or 0.3)) * A(k, k * 0.7, 0), C(38, 38, 44)) end
  -- the town map with a pin for every lamp, on the left wall; the month's tally sheet beside it
  local mp = P(m.Flat_Left, "TownMap", V(0.1, 4.6, 6), CF(at(x0 + 0.2, wz - 3.2, y0 + 8)), C(158, 146, 116), M.SmoothPlastic)
  local mg = gui(mp, Enum.NormalId.Left, 40)
  for i = 0, 5 do frame(mg, 0.5, 0.12 + i * 0.15, 0.9, 0.02, C(120, 104, 80)) end
  for i = 0, 4 do frame(mg, 0.14 + i * 0.18, 0.5, 0.015, 0.86, C(120, 104, 80)) end
  for i = 1, 46 do frame(mg, 0.08 + ((i * 37) % 84) / 100, 0.08 + ((i * 53) % 84) / 100, 0.022, 0.03, (i == 9 or i == 30) and C(30, 30, 34) or C(230, 170, 60), 1) end
  label(mg, "EVERY LAMP IN TOWN", 0.5, 0.045, 0.6, 0.06, C(60, 50, 40), F)
  local tl = P(m.Flat_Left, "Tally", V(0.08, 3.0, 2.2), CF(at(x0 + 0.2, wz + 5.6, y0 + 7.4)), white, M.SmoothPlastic)
  local tg = gui(tl, Enum.NormalId.Left, 60)
  label(tg, "DARK BY MORNING", 0.5, 0.1, 0.9, 0.12, C(120, 30, 30), F)
  for i = 0, 10 do frame(tg, 0.5, 0.24 + i * 0.065, 0.76, 0.012, C(60, 56, 50)); if i < 9 then frame(tg, 0.2, 0.24 + i * 0.065, 0.05, 0.04, C(30, 30, 34), 0.2) end end
  -- workbench on the right wall: spare lamp heads, glass panes, oil cans, tools, coils of wire
  local wbn = G("Bench", m)
  P(wbn, "Top", V(2.6, 0.3, 9), CF(at(x1 - 1.5, wz - 2.5, y0 + 2.9)), C(96, 72, 50), M.WoodPlanks)
  for _, dz in { -4, 0, 4 } do P(wbn, "Leg", V(2.2, 2.7, 0.35), CF(at(x1 - 1.5, wz - 2.5 + dz, y0 + 1.4)), C(70, 52, 38), M.Wood) end
  P(wbn, "Shelf", V(2.4, 0.2, 8.6), CF(at(x1 - 1.5, wz - 2.5, y0 + 0.9)), C(70, 52, 38), M.Wood)
  for k = 0, 2 do   -- lamp heads waiting for repair
    local b = CF(at(x1 - 1.6, wz - 5.6 + k * 2.6, y0 + 3.1))
    P(wbn, "HeadTray", V(1.3, 0.14, 1.3), b, iron, M.Metal)
    for _, dx in { -0.58, 0.58 } do for _, dz in { -0.58, 0.58 } do P(wbn, "HeadCage", V(0.1, 1.4, 0.1), b * CF(dx, 0.75, dz), iron, M.Metal) end end
    P(wbn, "HeadCap", V(1.6, 0.18, 1.6), b * CF(0, 1.5, 0), iron, M.Metal)
    if k ~= 1 then local g = P(wbn, "HeadGlass", V(1.1, 1.3, 1.1), b * CF(0, 0.75, 0), C(255, 232, 190), M.Glass); g.Transparency = 0.6 end
  end
  for k = 0, 3 do oilcan(wbn, CF(at(x1 - 1.4, wz - 5.6 + k * 1.1, y0 + 1.0)) * A(0, rad(70 + k * 24), 0), ({ C(70, 90, 80), C(150, 50, 46), C(70, 90, 80), C(60, 74, 110) })[k + 1]) end
  for k = 0, 2 do local cc = CF(at(x1 - 1.6 + (k % 2) * 0.12, wz + 0.6, y0 + 1.2 + k * 0.42)); cyl(wbn, "WireCoil", 1.4, 0.4, cc, C(150, 96, 60), M.Metal); cyl(wbn, "WireCoilHole", 0.86, 0.42, cc, C(40, 28, 22), M.SmoothPlastic) end   -- a ring, not a disc
  P(wbn, "Hammer", V(0.2, 0.2, 1.3), CF(at(x1 - 2.2, wz - 1.2, y0 + 3.15)) * A(0, rad(25), 0), woodDark, M.Wood)
  P(wbn, "HammerHead", V(0.7, 0.3, 0.3), CF(at(x1 - 2.45, wz - 0.65, y0 + 3.15)) * A(0, rad(25), 0), C(80, 84, 90), M.Metal)
  -- ladder hooks by the door, EMPTY (the ladder is at the boy's post), with their label
  local lh = P(fb, "LadderLabel", V(2.4, 0.5, 0.06), CF(at(14.2, zf + 0.14, y0 + 9.4)), C(28, 40, 70), M.Metal)
  label(gui(lh, Enum.NormalId.Back, 70), "LADDER", 0.5, 0.5, 0.9, 0.8, C(236, 232, 220), F)
  for _, yy in { 3, 8 } do for _, e in { -0.9, 0.9 } do P(fb, "LadderHook", V(0.16, 0.16, 0.7), CF(at(14.2 + e, zf + 0.45, y0 + yy)), iron, M.Metal) end end
  -- coat and cap on a peg, a ledger on a stand
  coat(fb, CF(at(12.2, zf + 0.16, y0 + 6.6)) * A(0, math.pi, 0), 1.4, 3.8, C(74, 70, 72))
  local ld = G("Ledger", m)
  cyl(ld, "Stand", 0.35, 3.2, CF(at(-2.4, zb - 2.6, y0 + 1.6)), woodDark, M.Wood)
  P(ld, "Desk", V(2.2, 0.2, 1.6), CF(at(-2.4, zb - 2.6, y0 + 3.3)) * A(rad(-20), 0, 0), woodDark, M.Wood)
  P(ld, "Book", V(1.9, 0.25, 1.3), CF(at(-2.4, zb - 2.6, y0 + 3.5)) * A(rad(-20), 0, 0), C(236, 228, 208), M.SmoothPlastic)
  local pg = gui(ld.Book, Enum.NormalId.Top, 60); for e = 0, 1 do for k = 0, 8 do frame(pg, 0.26 + e * 0.48, 0.14 + k * 0.085, 0.34 - ((k * 5 + e) % 4) * 0.05, 0.022, C(70, 60, 80)) end end   -- names and dates, one line a lamp
  P(ld, "BookSpine", V(0.08, 0.27, 1.32), CF(at(-2.4, zb - 2.6, y0 + 3.5)) * A(rad(-20), 0, 0), C(96, 34, 34), M.Fabric)
  -- one hanging bulb in the middle of the hall; the switch bulbs do the rest
  pendant(m, CF(at(8, wz - 1.5, top - 0.2)), 0.95, 34, C(70, 84, 92), 9.42)   -- the flex runs up to the ceiling (it used to end in mid-air 7 studs under it)
  local wash = P(m, "WallGlow", V(0.3, 0.3, 0.3), CF(at(8, zw - 3.2, y0 + 10)), iron); wash.Transparency = 1; wash.CastShadow = false; wash.CanQuery = false
  local wl2 = light(wash, C(255, 190, 120), 0.7, 34); wl2.Name = "Light"
end
return "hall: " .. #H:GetDescendants() .. " instances"
