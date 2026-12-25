-- Wickham: the lamplighter's hall inside Works, with the wall of switches (one for every house in town, the baby's
-- bootee on no. 9, and the old unnamed knife switch in the corner). Ported from the rejected Lamp Lane set's hall.
-- Run: run_wick.py props+hall. Lining walls are Models named Flat_* so a shot can hide the one the lens stands behind.
local H = reset("Hall")
local white = C(236, 232, 222)
local wb = B("Works")
local FY = 0.75                                                  -- floor top above the building's base
-- old hall coordinates (x -4.6..20.6, z 159.8..176.2, floor y 0.6) mapped into the works; x is mirrored so Mr. Pike's
-- chair sits by HIS window (works local x +8.75) and the nameless switch is at the viewer's right
local function at(x, z, y) return (wb.cf * CF(-(x - 8) * 0.96, (y or 0) - 0.6 + FY, z - 168)).Position end
local function pendant(parent, pos, b, r, shadeCol)
  cyl(parent, "Flex", 0.08, 2.2, CF(pos + V(0, 1.9, 0)), iron, M.Metal)
  P(parent, "Shade", V(2.0, 0.25, 2.0), CF(pos + V(0, 0.7, 0)), shadeCol, M.Fabric)
  P(parent, "Shade2", V(1.5, 0.5, 1.5), CF(pos + V(0, 0.95, 0)), shadeCol, M.Fabric)
  local g = ball(parent, "Bulb", 0.5, CF(pos + V(0, 0.4, 0)), C(255, 222, 160), M.Neon); g.CastShadow = false
  local l = light(g, C(255, 206, 150), b, r, true); l.Name = "Light"
  return g
end
do
  local wz = 168
  local m = G("WorksInside", H)
  local x0, x1, zf, zb, y0, top = -4.6, 20.6, 159.8, 176.2, 0.6, 24
  -- inner skin: dark boards low, sooty plaster above
  local fb = G("Flat_Front", m)
  wall(fb, "Wall", wb.cf * CF(0, FY, -8.2), 24.4, top - y0, 0.2, { { -3.0, 3.0, 0, 10.2 }, { 6.5, 11, 3.6, 9.1 } }, C(120, 106, 92), M.Plaster)
  for _, e in { -1, 1 } do
    local sd = G(e == -1 and "Flat_Left" or "Flat_Right", m)
    P(sd, "Wall", V(0.2, top - y0, 16.4), CF(at(e == -1 and x0 or x1, wz, (top + y0) / 2)), C(120, 106, 92), M.Plaster)
    P(sd, "Boards", V(0.12, 5, 16.4), CF(at((e == -1 and x0 or x1) - e * 0.14, wz, y0 + 2.5)), C(70, 54, 42), M.WoodPlanks)
  end
  P(m, "Ceiling", V(25.2, 0.2, 16.4), CF(at(8, wz, top - 0.1)), C(64, 50, 40), M.WoodPlanks)   -- plaster this size read as rock
  for k = 0, 3 do P(m, "Beam", V(25.2, 0.9, 0.7), CF(at(8, zf + 2 + k * 4.2, top - 0.6)), woodDark, M.Wood) end
  P(m, "FloorBoards", V(25.2, 0.12, 16.4), CF(at(8, wz, y0 + 0.06)), C(84, 66, 50), M.WoodPlanks)
  -- THE WALL: boards, a switch for every house in town
  local wl = G("SwitchWall", m)
  local zw = zb - 0.25
  P(wl, "Backing", V(25.2, top - y0, 0.3), CF(at(8, zb - 0.1, (top + y0) / 2)), C(46, 36, 30), M.WoodPlanks)
  local streets = { "QUAY STREET", "LAMP LANE", "MILL ROW", "CHURCH HILL", "TANNERS YARD", "BELL COURT", "FERRY ROAD", "COOPERS END", "HIGH CROSS",
    "ROPE WALK", "SALT LANE", "ORCHARD ROW", "KILN STREET", "MARKET GATE", "ABBEY STEPS", "NORTH BANK" }
  local cols, rows = 20, 16
  local function sw(x, y, name, up, big)
    local s = G(name, wl)
    local k = big and 1.5 or 1
    P(s, "Plate", V(0.62 * k, 0.92 * k, 0.08), CF(at(x, zw - 0.06, y)), big and C(92, 70, 48) or C(40, 40, 44), big and M.Wood or M.Metal)
    P(s, "Hinge", V(0.3 * k, 0.12 * k, 0.16), CF(at(x, zw - 0.16, y - 0.08 * k)), brass, M.Metal)
    local pivot = CF(at(x, zw - 0.18, y - 0.08 * k))
    local lv = P(s, "Lever", V(0.12 * k, 0.5 * k, 0.12 * k), pivot * A(rad(up and 40 or 140), 0, 0) * CF(0, 0.25 * k, 0), brass, M.Metal)
    ball(s, "Knob", 0.2 * k, pivot * A(rad(up and 40 or 140), 0, 0) * CF(0, 0.52 * k, 0), C(30, 30, 34), M.SmoothPlastic)
    P(s, "Tag", V(0.56 * k, 0.2 * k, 0.04), CF(at(x, zw - 0.08, y - 0.4 * k)), brass, M.Metal)
    local b = ball(s, "Bulb", 0.14 * k, CF(at(x + 0.2 * k, zw - 0.12, y + 0.34 * k)), up and C(255, 200, 110) or C(50, 40, 34), up and M.Neon or M.Glass); b.CastShadow = false
    s:SetAttribute("Up", up); s:SetAttribute("PivotX", x); s:SetAttribute("PivotY", y - 0.08 * k); s:SetAttribute("K", k)
    return s
  end
  for r = 0, rows - 1 do
    local y = y0 + 2.6 + r * 1.3
    P(wl, "Board", V(21.4, 1.14, 0.14), CF(at(6.6, zw + 0.02, y - 0.02)), C(62, 46, 36), M.WoodPlanks)
    local np = P(wl, "StreetPlate", V(2.5, 0.5, 0.06), CF(at(-3.2, zw - 0.05, y)), C(28, 40, 70), M.Metal)
    label(gui(np, Enum.NormalId.Back, 70), streets[r + 1], 0.5, 0.5, 0.94, 0.8, C(236, 232, 220), F)
    for c = 0, cols - 1 do
      local x = -1.5 + c * 0.86
      local name, up = "Sw_" .. r .. "_" .. c, true
      if r == 1 and c >= 2 and c <= 17 then
        local n = c - 1                           -- Lamp Lane: houses 1..16
        name = "Sw_" .. n; up = n ~= 7
        local s = sw(x, y, name, up)
        label(gui(s.Tag, Enum.NormalId.Back, 220), tostring(n), 0.5, 0.5, 0.9, 0.95, C(24, 24, 28), F)
        s:SetAttribute("House", n)
      else
        sw(x, y, name, up)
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
  -- conduits climbing from the boards into a trunk under the ceiling
  for c = 0, cols - 1, 2 do cyl(wl, "Conduit", 0.1, 1.6, CF(at(-1.5 + c * 0.86, zw - 0.12, top - 1.7)), C(60, 56, 50), M.Metal) end
  P(wl, "Trunk", V(22, 0.5, 0.5), CF(at(6.6, zw - 0.25, top - 0.9)), C(50, 46, 44), M.Metal)
  local hd = P(wl, "Header", V(9, 1.1, 0.12), CF(at(6.6, zw - 0.1, y0 + 1.25)), C(34, 34, 38), M.Metal)
  label(gui(hd, Enum.NormalId.Back, 60), "ONE LIGHT FOR EVERY HOUSE", 0.5, 0.5, 0.94, 0.7, C(214, 178, 96), Enum.Font.Antique)
  -- THE NAMELESS SWITCH: alone in the bottom right corner, older than everything else in the hall
  do
    local x, y = 19.3, y0 + 1.9
    local s = G("Sw_Nameless", wl)
    P(s, "OldBoard", V(1.7, 2.3, 0.3), CF(at(x, zw - 0.1, y)) * A(0, 0, rad(2.5)), C(74, 58, 44), M.Wood)
    P(s, "Crack", V(0.05, 1.9, 0.32), CF(at(x - 0.45, zw - 0.11, y + 0.1)) * A(0, 0, rad(9)), C(26, 20, 16), M.SmoothPlastic)
    P(s, "Plate", V(0.95, 1.4, 0.1), CF(at(x, zw - 0.3, y + 0.15)), C(86, 104, 84), M.CorrodedMetal)
    for _, e in { { -0.38, 0.75 }, { 0.38, 0.75 }, { -0.38, -0.45 }, { 0.38, -0.45 } } do ball(s, "Rivet", 0.12, CF(at(x + e[1], zw - 0.36, y + e[2])), C(60, 70, 58), M.CorrodedMetal) end
    for _, e in { -0.2, 0.2 } do P(s, "Jaw", V(0.08, 0.3, 0.2), CF(at(x + e, zw - 0.42, y + 0.55)), C(110, 126, 100), M.CorrodedMetal) end
    local pivot = CF(at(x, zw - 0.42, y - 0.15))
    P(s, "Hinge", V(0.5, 0.2, 0.24), pivot, C(110, 126, 100), M.CorrodedMetal)
    P(s, "Lever", V(0.16, 0.9, 0.12), pivot * A(rad(12), 0, 0) * CF(0, 0.45, 0), C(120, 134, 104), M.CorrodedMetal)   -- a knife switch, closed (up)
    P(s, "Handle", V(0.2, 0.5, 0.2), pivot * A(rad(12), 0, 0) * CF(0, 1.0, 0), C(40, 28, 22), M.Wood)
    P(s, "TagHolder", V(0.8, 0.3, 0.05), CF(at(x, zw - 0.3, y - 0.8)), C(86, 104, 84), M.CorrodedMetal)
    P(s, "TagEmpty", V(0.66, 0.18, 0.06), CF(at(x, zw - 0.31, y - 0.8)), C(40, 34, 30), M.SmoothPlastic)   -- nothing was ever written here
    -- dust lying on every ledge, cobweb threads to the wall and floor
    P(s, "Dust", V(1.0, 0.06, 0.16), CF(at(x, zw - 0.34, y + 0.88)), C(170, 164, 150), M.Sand)
    P(s, "Dust", V(0.26, 0.05, 0.24), CF(at(x, zw - 0.44, y + 1.12)), C(170, 164, 150), M.Sand)
    P(s, "Dust", V(1.75, 0.07, 0.34), CF(at(x, zw - 0.1, y + 1.18)), C(170, 164, 150), M.Sand)
    for i, w in { { 0.9, 1.4, 34 }, { -0.8, 1.2, -40 }, { 0.7, -0.9, -28 }, { 1.0, 0.2, 80 }, { -0.3, 1.5, 8 } } do
      local web = P(s, "Web", V(0.02, 1.5, 0.02), CF(at(x + w[1] * 0.5, zw - 0.4, y + w[2] * 0.5)) * A(0, 0, rad(w[3])), C(226, 226, 220), M.SmoothPlastic)
      web.Transparency = 0.45; web.CastShadow = false
    end
    local sheet = P(s, "WebSheet", V(1.3, 1.1, 0.02), CF(at(x + 0.55, zw - 0.3, y + 0.8)) * A(0, rad(-30), rad(20)), C(226, 226, 220), M.Fabric)
    sheet.Transparency = 0.82; sheet.CastShadow = false
    s:SetAttribute("PivotX", x); s:SetAttribute("PivotY", y - 0.15)
  end
  -- Mr. Pike's corner by the window: armchair with a blanket, a side table, his chipped mug, a small stove
  local pc = G("PikeCorner", m)
  local ax, az = -1.6, zf + 3.0
  P(pc, "ChairSeat", V(2.6, 1.1, 2.4), CF(at(ax, az, y0 + 1.2)), C(104, 64, 52), M.Fabric)
  P(pc, "ChairBack", V(2.6, 3.4, 0.7), CF(at(ax, az - 1.15, y0 + 2.9)) * A(rad(-8), 0, 0), C(104, 64, 52), M.Fabric)
  for _, e in { -1, 1 } do P(pc, "ChairArm", V(0.6, 1.9, 2.5), CF(at(ax + e * 1.35, az, y0 + 1.6)), C(92, 56, 46), M.Fabric) end
  P(pc, "Blanket", V(2.7, 0.2, 1.2), CF(at(ax, az - 1.0, y0 + 4.5)), C(84, 110, 96), M.Fabric)
  P(pc, "BlanketFall", V(2.7, 1.6, 0.2), CF(at(ax, az - 1.55, y0 + 3.8)), C(84, 110, 96), M.Fabric)
  cyl(pc, "SideTable", 1.5, 0.15, CF(at(ax + 2.6, az - 0.2, y0 + 2.1)), woodDark, M.Wood)
  cyl(pc, "SideLeg", 0.25, 2.0, CF(at(ax + 2.6, az - 0.2, y0 + 1.0)), woodDark, M.Wood)
  local mug = G("Mug", pc)
  cyl(mug, "Body", 0.5, 0.55, CF(at(ax + 2.5, az - 0.1, y0 + 2.46)), C(232, 230, 224), M.SmoothPlastic)
  P(mug, "Rim", V(0.54, 0.08, 0.54), CF(at(ax + 2.5, az - 0.1, y0 + 2.72)), C(40, 60, 110), M.SmoothPlastic)
  P(mug, "Chip", V(0.14, 0.12, 0.06), CF(at(ax + 2.5, az - 0.36, y0 + 2.62)), C(40, 40, 44), M.SmoothPlastic)
  P(mug, "Handle", V(0.1, 0.34, 0.24), CF(at(ax + 2.84, az - 0.1, y0 + 2.46)), C(232, 230, 224), M.SmoothPlastic)
  local _, st = smoke(pc, CF(at(ax + 2.5, az - 0.1, y0 + 2.8)), 0.12, V(0, 0, 0)); st.Rate = 4; st.Lifetime = NumberRange.new(1, 1.6)
  st.Color = ColorSequence.new(C(236, 236, 240)); st.Transparency = NS(0.75, 0.85, 1); st.Name = "Steam"
  P(pc, "Rug", V(6, 0.06, 4.6), CF(at(ax + 1, az + 0.6, y0 + 0.15)), C(110, 60, 50), M.Fabric)
  -- pot-bellied stove on the left wall with a red eye, coal scuttle
  cyl(pc, "PotStove", 2.0, 2.6, CF(at(x0 + 1.5, wz + 1.5, y0 + 1.5)), C(34, 34, 38), M.Metal)
  cyl(pc, "StoveTop", 2.2, 0.2, CF(at(x0 + 1.5, wz + 1.5, y0 + 2.9)), C(26, 26, 30), M.Metal)
  cyl(pc, "StovePipe", 0.5, top - 3.6, CF(at(x0 + 1.5, wz + 1.5, (top + y0 + 3) / 2)), C(34, 34, 38), M.Metal)
  local eye = P(pc, "StoveEye", V(0.1, 0.5, 0.9), CF(at(x0 + 2.52, wz + 1.5, y0 + 1.4)), C(255, 120, 50), M.Neon); eye.CastShadow = false
  light(eye, C(255, 130, 60), 0.7, 10).Name = "Light"
  cyl(pc, "Scuttle", 1.0, 1.0, CF(at(x0 + 1.4, wz + 3.6, y0 + 0.6)), C(60, 62, 68), M.Metal)
  -- the town map with a pin for every lamp, on the left wall; the month's tally sheet beside it
  local mp = P(m.Flat_Left, "TownMap", V(0.1, 4.6, 6), CF(at(x0 + 0.2, wz - 3.2, y0 + 8)), C(214, 200, 164), M.SmoothPlastic)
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
  for k = 0, 3 do cyl(wbn, "OilCan", 0.8, 1.2, CF(at(x1 - 1.3, wz - 5.6 + k * 1.1, y0 + 1.6)), C(70, 90, 80), M.Metal) end
  for k = 0, 2 do cyl(wbn, "WireCoil", 1.4, 0.4, CF(at(x1 - 1.6, wz + 0.4 + k * 0.5, y0 + 1.2 + k * 0.42)), C(150, 96, 60), M.Metal) end
  P(wbn, "Hammer", V(0.2, 0.2, 1.3), CF(at(x1 - 2.2, wz - 1.2, y0 + 3.15)) * A(0, rad(25), 0), woodDark, M.Wood)
  P(wbn, "HammerHead", V(0.7, 0.3, 0.3), CF(at(x1 - 2.45, wz - 0.65, y0 + 3.15)) * A(0, rad(25), 0), C(80, 84, 90), M.Metal)
  -- ladder hooks by the door, EMPTY (the ladder is at the boy's post), with their label
  local lh = P(fb, "LadderLabel", V(2.4, 0.5, 0.06), CF(at(14.2, zf + 0.14, y0 + 9.4)), C(28, 40, 70), M.Metal)
  label(gui(lh, Enum.NormalId.Front, 70), "LADDER", 0.5, 0.5, 0.9, 0.8, C(236, 232, 220), F)
  for _, yy in { 3, 8 } do for _, e in { -0.9, 0.9 } do P(fb, "LadderHook", V(0.16, 0.16, 0.7), CF(at(14.2 + e, zf + 0.45, y0 + yy)), iron, M.Metal) end end
  -- coat and cap on a peg, a ledger on a stand
  P(fb, "Peg", V(0.14, 0.14, 0.5), CF(at(12.2, zf + 0.35, y0 + 6.6)), iron, M.Metal)
  P(fb, "OldCoat", V(1.4, 4.0, 0.45), CF(at(12.2, zf + 0.5, y0 + 4.5)), C(60, 58, 60), M.Fabric)
  local ld = G("Ledger", m)
  cyl(ld, "Stand", 0.35, 3.2, CF(at(-2.4, zb - 2.6, y0 + 1.6)), woodDark, M.Wood)
  P(ld, "Desk", V(2.2, 0.2, 1.6), CF(at(-2.4, zb - 2.6, y0 + 3.3)) * A(rad(-20), 0, 0), woodDark, M.Wood)
  P(ld, "Book", V(1.9, 0.25, 1.3), CF(at(-2.4, zb - 2.6, y0 + 3.5)) * A(rad(-20), 0, 0), C(236, 228, 208), M.SmoothPlastic)
  P(ld, "BookSpine", V(0.08, 0.27, 1.32), CF(at(-2.4, zb - 2.6, y0 + 3.5)) * A(rad(-20), 0, 0), C(96, 34, 34), M.Fabric)
  -- one hanging bulb in the middle of the hall; the switch bulbs do the rest
  local hb = pendant(m, at(8, wz - 1.5, top - 11), 1.7, 34, C(60, 62, 70))
  local wash = P(m, "WallGlow", V(0.3, 0.3, 0.3), CF(at(8, zw - 3.2, y0 + 10)), iron); wash.Transparency = 1; wash.CastShadow = false; wash.CanQuery = false
  local wl2 = light(wash, C(255, 190, 120), 1.5, 34); wl2.Name = "Light"
end
return "hall: " .. #H:GetDescendants() .. " instances"
