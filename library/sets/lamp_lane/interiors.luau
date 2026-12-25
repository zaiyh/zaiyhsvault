-- Lamp Lane interiors and hero props (Streetlight, 2026-12-24). Run AFTER build.luau: it adds to workspace.SetLampLane.
-- Kitchen7  : the boy's kitchen inside house 7 (zc 59). The counter where Mum packs his lunch is UNDER the front
--             window, so her hands and their own streetlight (Lamp_7) are in one frame.
-- Dining5   : the neighbours' dining room inside house 5 (zc 45). Two chairs have their backs to the window: the
--             family cannot see their light (Lamp_5) go dark behind them.
-- WorksInside: the lamplighter's hall. The whole back wall is switches, one per house in town, 24 tall. Row "LAMP LANE"
--             is at a child's reach. The nameless switch sits alone in the bottom right corner: older than everything.
-- Props     : Ladder (leaning on Lamp_7), Lunchbox (on the kitchen counter).
-- Lining walls are named Flat_* so shot code can hide the one the lens stands behind.
local O = Vector3.new(52000, 0, 0)
local set = workspace:FindFirstChild("SetLampLane"); assert(set, "run build.luau first")
for _, n in { "Kitchen7", "Dining5", "WorksInside", "Props" } do local o = set:FindFirstChild(n); if o then o:Destroy() end end
local root = set
-- @helpers
local A = CFrame.Angles
local F = Enum.Font.GothamBold
local cream, dado, woodDark, wood, iron, brass = C(226, 214, 188), C(96, 120, 104), C(58, 40, 28), C(132, 96, 62), C(34, 34, 38), C(196, 158, 80)
local white, tile = C(236, 232, 222), C(206, 200, 186)

-- a room lining inside a terraced house on the left side: front wall at x -12, back at x -24.4
local function room(name, zc, wallCol, dadoCol, floorCol, floorMat)
  local m = G(name)
  local z0, z1, y0, h = zc - 6.1, zc + 6.1, 0.7, 10
  local fcf = CF(at(-12.0, zc, y0)) * A(0, rad(-90), 0)        -- local x -> world +z, +z -> into the room (-x)
  local fl = G("Flat_Front", m)
  wall(fl, "Wall", fcf, 12.2, h, 0.2, { { -5.2, -1.8, 0, 7.7 }, { 1.0, 5.6, 2.5, 7.5 } }, wallCol, M.Plaster)
  wall(fl, "Dado", fcf * CF(0, 0, 0.12), 12.2, 3.0, 0.1, { { -5.2, -1.8, 0, 3 }, { 1.0, 5.6, 2.5, 3 } }, dadoCol, M.WoodPlanks)
  P(fl, "DadoRail", V(12.2, 0.2, 0.3), fcf * CF(0, 3.05, 0.2), woodDark, M.Wood)
  local bk = G("Flat_Back", m)
  P(bk, "Wall", V(0.2, h, 12.2), CF(at(-24.4, zc, y0 + h / 2)), wallCol, M.Plaster)
  P(bk, "Dado", V(0.1, 3, 12.2), CF(at(-24.28, zc, y0 + 1.5)), dadoCol, M.WoodPlanks)
  P(bk, "DadoRail", V(0.3, 0.2, 12.2), CF(at(-24.2, zc, y0 + 3.05)), woodDark, M.Wood)
  for _, e in { -1, 1 } do
    local sd = G(e == -1 and "Flat_Low" or "Flat_High", m)     -- Low = the wall at smaller z
    local z = e == -1 and z0 or z1
    P(sd, "Wall", V(12.4, h, 0.2), CF(at(-18.2, z, y0 + h / 2)), wallCol, M.Plaster)
    P(sd, "Dado", V(12.4, 3, 0.1), CF(at(-18.2, z - e * 0.12, y0 + 1.5)), dadoCol, M.WoodPlanks)
    P(sd, "DadoRail", V(12.4, 0.2, 0.3), CF(at(-18.2, z - e * 0.2, y0 + 3.05)), woodDark, M.Wood)
  end
  P(m, "Ceiling", V(12.4, 0.2, 12.2), CF(at(-18.2, zc, y0 + h - 0.05)), C(232, 226, 210), M.Plaster)
  P(m, "FloorBoards", V(12.4, 0.12, 12.2), CF(at(-18.2, zc, y0 + 0.06)), floorCol, floorMat or M.WoodPlanks)
  -- window dressing on the inside: sill and tied-back curtains that leave the glass clear
  P(fl, "InnerSill", V(5.4, 0.25, 0.9), fcf * CF(3.3, 2.45, 0.5), white, M.Wood)
  P(fl, "CurtainRod", V(5.8, 0.15, 0.15), fcf * CF(3.3, 7.9, 0.35), brass, M.Metal)
  return m, fcf, y0
end
local function chair(parent, cf, col)   -- seat top 2.0 above cf, faces cf's -z
  local c = G("Chair", parent)
  P(c, "Seat", V(1.7, 0.25, 1.7), cf * CF(0, 1.9, 0), col, M.Wood)
  P(c, "Back", V(1.7, 2.3, 0.25), cf * CF(0, 3.1, 0.75), col, M.Wood)
  for _, dx in { -0.7, 0.7 } do for _, dz in { -0.7, 0.7 } do P(c, "Leg", V(0.22, 1.8, 0.22), cf * CF(dx, 0.9, dz), col, M.Wood) end end
  return c
end
local function pendant(parent, pos, b, r, shadeCol)
  cyl(parent, "Flex", 0.08, 2.2, CF(pos + V(0, 1.9, 0)), iron, M.Metal)
  P(parent, "Shade", V(2.0, 0.25, 2.0), CF(pos + V(0, 0.7, 0)), shadeCol, M.Fabric)
  P(parent, "Shade2", V(1.5, 0.5, 1.5), CF(pos + V(0, 0.95, 0)), shadeCol, M.Fabric)
  local g = ball(parent, "Bulb", 0.5, CF(pos + V(0, 0.4, 0)), C(255, 222, 160), M.Neon); g.CastShadow = false
  local l = light(g, C(255, 206, 150), b, r, true); l.Name = "Light"
  return g
end
local function picture(parent, cf, w, h, cols, face)   -- a framed drawing: coloured blocks on a SurfaceGui
  local fr = P(parent, "Picture", V(w, h, 0.12), cf, woodDark, M.Wood)
  local g = gui(fr, face or Enum.NormalId.Front, 60)
  frame(g, 0.5, 0.5, 0.88, 0.84, C(240, 236, 224))
  for i, c in cols do frame(g, 0.2 + (i - 1) * 0.6 / math.max(#cols - 1, 1), 0.55 - (i % 2) * 0.12, 0.2, 0.34, c, 0.3) end
  return fr
end

-- ================= KITCHEN (house 7) =================
do
  local zc = 59
  local m, fcf, y0 = room("Kitchen7", zc, C(228, 214, 180), C(96, 124, 108), C(150, 110, 74))
  -- counter under the front window: cupboards, worktop, sink, the lunchbox spot
  local cn = G("Counter", m)
  P(cn, "Cupboards", V(1.7, 2.3, 6.4), CF(at(-13.0, zc + 3.0, y0 + 1.15)), C(108, 136, 120), M.Wood)
  P(cn, "Worktop", V(2.0, 0.22, 6.6), CF(at(-13.1, zc + 3.0, y0 + 2.41)), C(170, 130, 86), M.WoodPlanks)
  for k = 0, 2 do
    P(cn, "CupDoor", V(0.08, 1.9, 1.9), CF(at(-13.88, zc + 0.9 + k * 2.1, y0 + 1.15)), C(120, 148, 132), M.Wood)
    ball(cn, "CupKnob", 0.2, CF(at(-13.95, zc + 1.6 + k * 2.1, y0 + 1.6)), brass, M.Metal)
  end
  P(cn, "Sink", V(1.3, 0.3, 1.8), CF(at(-13.0, zc + 0.9, y0 + 2.45)), white, M.SmoothPlastic)
  P(cn, "SinkBowl", V(1.0, 0.1, 1.5), CF(at(-13.0, zc + 0.9, y0 + 2.58)), C(190, 196, 200), M.Metal)
  cyl(cn, "Tap", 0.14, 0.9, CF(at(-12.5, zc + 0.9, y0 + 3.0)), brass, M.Metal)
  P(cn, "TapSpout", V(0.5, 0.12, 0.12), CF(at(-12.75, zc + 0.9, y0 + 3.4)), brass, M.Metal)
  -- bread board, loaf, knife, apple, butter dish: the lunch being made
  P(cn, "Board", V(1.3, 0.12, 1.7), CF(at(-13.1, zc + 5.0, y0 + 2.58)), C(190, 150, 100), M.Wood)
  P(cn, "Loaf", V(0.8, 0.7, 1.3), CF(at(-13.0, zc + 5.2, y0 + 3.0)), C(176, 122, 68), M.Sand)
  P(cn, "LoafTop", V(0.7, 0.2, 1.2), CF(at(-13.0, zc + 5.2, y0 + 3.4)), C(150, 98, 52), M.Sand)
  P(cn, "Knife", V(0.12, 0.04, 1.1), CF(at(-13.5, zc + 4.6, y0 + 2.66)) * A(0, rad(20), 0), C(200, 204, 210), M.Metal)
  P(cn, "KnifeHandle", V(0.16, 0.1, 0.5), CF(at(-13.25, zc + 3.95, y0 + 2.67)) * A(0, rad(20), 0), woodDark, M.Wood)
  ball(cn, "Apple", 0.5, CF(at(-13.5, zc + 2.3, y0 + 2.78)), C(190, 44, 40), M.SmoothPlastic)
  cyl(cn, "AppleStalk", 0.06, 0.2, CF(at(-13.5, zc + 2.3, y0 + 3.08)), woodDark, M.Wood)
  P(cn, "Sandwich", V(0.9, 0.3, 0.9), CF(at(-12.9, zc + 2.2, y0 + 2.68)), C(214, 190, 140), M.Sand)
  P(cn, "SandwichWrap", V(1.0, 0.1, 1.0), CF(at(-12.9, zc + 2.2, y0 + 2.56)), C(236, 232, 222), M.Fabric)
  -- curtains tied back + a plant on the sill
  for _, e in { -1, 1 } do P(m.Flat_Front, "Curtain", V(0.9, 5.2, 0.15), fcf * CF(3.3 + e * 2.6, 5.1, 0.35), C(196, 84, 70), M.Fabric) end
  cyl(cn, "Pot", 0.6, 0.5, CF(at(-12.45, zc + 5.2, y0 + 2.95)), C(170, 96, 60), M.Slate)
  for k = 1, 4 do ball(cn, "Leaf", 0.4, CF(at(-12.45 + (k % 2) * 0.15, zc + 5.0 + k * 0.1, y0 + 3.3 + k * 0.12)), C(70, 130, 76), M.Fabric) end
  -- stove with a pan (steam) and a kettle on the high-z wall
  local sv = G("Stove", m)
  P(sv, "Body", V(3.2, 2.6, 1.9), CF(at(-19.5, zc + 5.0, y0 + 1.3)), C(40, 42, 46), M.Metal)
  P(sv, "Top", V(3.3, 0.15, 2.0), CF(at(-19.5, zc + 5.0, y0 + 2.68)), C(26, 26, 30), M.Metal)
  P(sv, "OvenDoor", V(2.2, 1.5, 0.1), CF(at(-19.5, zc + 4.02, y0 + 1.2)), C(54, 56, 60), M.Metal)
  P(sv, "OvenGlow", V(1.4, 0.25, 0.12), CF(at(-19.5, zc + 4.0, y0 + 0.55)), C(255, 130, 50), M.Neon)
  cyl(sv, "Flue", 0.5, 7.4, CF(at(-20.5, zc + 5.6, y0 + 6.3)), C(40, 42, 46), M.Metal)
  cyl(sv, "Pan", 1.1, 0.5, CF(at(-18.9, zc + 5.0, y0 + 3.0)), C(60, 62, 68), M.Metal)
  P(sv, "PanHandle", V(1.0, 0.12, 0.16), CF(at(-18.0, zc + 5.0, y0 + 3.1)), woodDark, M.Wood)
  local _, se = smoke(sv, CF(at(-18.9, zc + 5.0, y0 + 3.3)), 0.25, V(0, 0, 0)); se.Rate = 6; se.Lifetime = NumberRange.new(1.4, 2.2)
  se.Color = ColorSequence.new(C(236, 236, 240)); se.Transparency = NS(0.7, 0.8, 1); se.Name = "Steam"
  cyl(sv, "Kettle", 1.0, 0.8, CF(at(-20.3, zc + 4.8, y0 + 3.15)), C(176, 120, 70), M.Metal)
  ball(sv, "KettleLid", 0.5, CF(at(-20.3, zc + 4.8, y0 + 3.6)), C(150, 100, 60), M.Metal)
  P(sv, "KettleSpout", V(0.6, 0.14, 0.14), CF(at(-19.8, zc + 4.8, y0 + 3.3)) * A(0, 0, rad(25)), C(176, 120, 70), M.Metal)
  -- table, cloth, two chairs, his school bag, a mug, his homework
  local tb = G("Table", m)
  P(tb, "Top", V(3.2, 0.25, 4.4), CF(at(-19.4, zc - 2.2, y0 + 2.55)), wood, M.WoodPlanks)
  P(tb, "Cloth", V(3.3, 0.06, 2.4), CF(at(-19.4, zc - 2.2, y0 + 2.71)), C(214, 80, 66), M.Fabric)
  for _, dx in { -1.3, 1.3 } do for _, dz in { -1.9, 1.9 } do P(tb, "Leg", V(0.3, 2.45, 0.3), CF(at(-19.4 + dx, zc - 2.2 + dz, y0 + 1.22)), wood, M.Wood) end end
  chair(m, CF(at(-21.6, zc - 2.2, y0)) * A(0, rad(-90), 0), C(110, 78, 50))
  chair(m, CF(at(-17.2, zc - 2.2, y0)) * A(0, rad(90), 0), C(110, 78, 50))
  cyl(tb, "Mug", 0.45, 0.5, CF(at(-19.0, zc - 3.2, y0 + 2.98)), C(70, 110, 150), M.SmoothPlastic)
  P(tb, "Homework", V(1.0, 0.04, 1.4), CF(at(-19.8, zc - 1.6, y0 + 2.76)) * A(0, rad(14), 0), white, M.SmoothPlastic)
  P(tb, "Pencil", V(0.08, 0.08, 0.9), CF(at(-19.2, zc - 1.2, y0 + 2.78)) * A(0, rad(-30), 0), C(230, 190, 60), M.Wood)
  P(m, "SchoolBag", V(1.3, 1.5, 0.7), CF(at(-21.9, zc - 4.6, y0 + 0.75)) * A(0, rad(15), 0), C(120, 70, 44), M.Fabric)
  P(m, "BagFlap", V(1.35, 0.7, 0.75), CF(at(-21.9, zc - 4.6, y0 + 1.2)) * A(0, rad(15), 0), C(96, 56, 36), M.Fabric)
  -- shelves with plates and jars, the clock with a pendulum, the calendar, his drawing, coat hooks by the door
  for k = 0, 1 do
    P(m.Flat_Back, "Shelf", V(0.8, 0.15, 5), CF(at(-23.9, zc + 2.5, y0 + 5.2 + k * 1.9)), wood, M.Wood)
    for j = 0, 4 do
      if (j + k) % 2 == 0 then cyl(m.Flat_Back, "Jar", 0.55, 0.8, CF(at(-23.9, zc + 0.6 + j * 0.95, y0 + 5.7 + k * 1.9)), ({ C(170, 60, 50), C(214, 170, 80), C(90, 130, 100) })[j % 3 + 1], M.Glass)
      else cyl(m.Flat_Back, "Plate", 0.9, 0.08, CF(at(-24.15, zc + 0.6 + j * 0.95, y0 + 5.8 + k * 1.9)) * A(0, 0, rad(80)), white, M.SmoothPlastic) end
    end
  end
  local ck = G("Clock", m.Flat_Low)
  P(ck, "Case", V(1.2, 2.6, 0.5), CF(at(-17.0, zc - 5.8, y0 + 6.4)), woodDark, M.Wood)
  local cf = cyl(ck, "Face", 0.95, 0.1, CF(at(-17.0, zc - 5.52, y0 + 7.0)) * A(rad(90), 0, 0), white, M.SmoothPlastic)
  P(ck, "Hand", V(0.06, 0.38, 0.04), CF(at(-17.0, zc - 5.45, y0 + 7.15)), iron, M.Metal)
  P(ck, "Hand2", V(0.3, 0.06, 0.04), CF(at(-16.88, zc - 5.45, y0 + 7.0)), iron, M.Metal)
  local pe = P(ck, "Pendulum", V(0.08, 1.2, 0.06), CF(at(-17.0, zc - 5.5, y0 + 5.9)), brass, M.Metal)
  ball(ck, "PendulumBob", 0.3, CF(at(-17.0, zc - 5.5, y0 + 5.3)), brass, M.Metal)
  local cal = P(m.Flat_Low, "Calendar", V(1.4, 1.8, 0.06), CF(at(-14.0, zc - 5.95, y0 + 5.6)), white, M.SmoothPlastic)
  local cg = gui(cal, Enum.NormalId.Back, 60)
  frame(cg, 0.5, 0.14, 1, 0.28, C(170, 50, 46)); label(cg, "NOVEMBER", 0.5, 0.14, 0.9, 0.2, white, F)
  for r = 0, 3 do for c = 0, 5 do frame(cg, 0.14 + c * 0.145, 0.42 + r * 0.15, 0.1, 0.1, (r == 2 and c == 3) and C(170, 50, 46) or C(206, 200, 190), 0.2) end end
  picture(m.Flat_Low, CF(at(-20.6, zc - 5.95, y0 + 6.0)), 1.8, 1.5, { C(230, 190, 60), C(196, 84, 70), C(84, 130, 170) }, Enum.NormalId.Back)
  P(m.Flat_Low, "HookRail", V(2.6, 0.3, 0.15), CF(at(-13.6, zc - 5.92, y0 + 7.4)), woodDark, M.Wood)   -- (above the calendar) coats
  -- by the street door (low-z end of the front wall): coat pegs with his scarf and Mum's coat, boots
  P(m.Flat_Front, "PegRail", V(2.2, 0.3, 0.15), fcf * CF(-0.6, 6.4, 0.28), woodDark, M.Wood)
  P(m.Flat_Front, "MumCoat", V(1.0, 3.2, 0.35), fcf * CF(-1.0, 4.7, 0.42), C(72, 84, 110), M.Fabric)
  P(m.Flat_Front, "Scarf", V(0.35, 2.6, 0.2), fcf * CF(0.0, 5.0, 0.36), C(196, 60, 50), M.Fabric)
  for _, e in { -0.35, 0.35 } do P(m, "Boot", V(0.6, 0.9, 0.45), CF(at(-12.7, zc - 0.5 + e, y0 + 0.5)), C(50, 40, 34), M.Fabric) end
  P(m, "Rug", V(4.4, 0.06, 6), CF(at(-17.6, zc + 0.4, y0 + 0.15)), C(150, 90, 70), M.Fabric)
  P(m, "RugEdge", V(3.8, 0.07, 5.4), CF(at(-17.6, zc + 0.4, y0 + 0.16)), C(196, 160, 110), M.Fabric)
  -- the way to the stairs: an open doorway in the back wall with the dark hall beyond
  P(m.Flat_Back, "HallDoorway", V(0.12, 7.4, 3.4), CF(at(-24.26, zc - 3.6, y0 + 3.7)), C(30, 26, 26), M.SmoothPlastic)
  for _, e in { -1.8, 1.8 } do P(m.Flat_Back, "HallJamb", V(0.3, 7.6, 0.3), CF(at(-24.2, zc - 3.6 + e, y0 + 3.8)), white, M.Wood) end
  P(m.Flat_Back, "HallHead", V(0.3, 0.3, 3.9), CF(at(-24.2, zc - 3.6, y0 + 7.6)), white, M.Wood)
  for k = 0, 3 do P(m.Flat_Back, "Stair", V(0.1, 0.5, 2.8), CF(at(-24.2, zc - 3.6, y0 + 0.4 + k * 0.9)), C(96 - k * 12, 70 - k * 9, 52 - k * 7), M.Wood) end
  pendant(m, at(-18.4, zc + 0.6, y0 + 7.6), 1.1, 17, C(226, 196, 130))
end
task.wait()

-- ================= DINING ROOM (house 5) =================
do
  local zc = 45
  local m, fcf, y0 = room("Dining5", zc, C(206, 150, 110), C(120, 66, 48), C(124, 84, 56))
  for _, e in { -1, 1 } do P(m.Flat_Front, "Curtain", V(1.0, 5.4, 0.15), fcf * CF(3.3 + e * 2.6, 5.1, 0.35), C(170, 120, 60), M.Fabric) end
  local tb = G("Table", m)
  local tx, tz = -17.6, zc + 0.6
  P(tb, "Top", V(3.6, 0.25, 6.4), CF(at(tx, tz, y0 + 2.55)), C(110, 74, 46), M.WoodPlanks)
  P(tb, "Cloth", V(3.7, 0.06, 5.0), CF(at(tx, tz, y0 + 2.71)), C(236, 228, 208), M.Fabric)
  P(tb, "Runner", V(1.0, 0.07, 6.5), CF(at(tx, tz, y0 + 2.72)), C(150, 50, 46), M.Fabric)
  for _, dx in { -1.5, 1.5 } do for _, dz in { -2.9, 2.9 } do P(tb, "Leg", V(0.35, 2.45, 0.35), CF(at(tx + dx, tz + dz, y0 + 1.22)), C(110, 74, 46), M.Wood) end end
  -- seats: two with their BACKS to the window (x -15.2), one at each end
  for i, dz in { -1.55, 1.55 } do local c = chair(m, CF(at(tx + 2.6, tz + dz * 1.5, y0)) * A(0, rad(90), 0), C(96, 62, 40)); c.Name = "Chair_Window" .. i end
  chair(m, CF(at(tx, tz - 4.3, y0)) * A(0, rad(180), 0), C(96, 62, 40)).Name = "Chair_EndLow"
  chair(m, CF(at(tx, tz + 4.3, y0)), C(96, 62, 40)).Name = "Chair_EndHigh"
  -- the dinner: a roast on a platter, a pie, bowls, plates, glasses, a jug, bread
  cyl(tb, "Platter", 1.7, 0.1, CF(at(tx, tz, y0 + 2.8)), white, M.SmoothPlastic)
  P(tb, "Roast", V(1.0, 0.7, 1.3), CF(at(tx, tz, y0 + 3.2)), C(170, 104, 56), M.Sand, Enum.PartType.Ball)
  for _, e in { -1, 1 } do ball(tb, "RoastLeg", 0.4, CF(at(tx + e * 0.5, tz + 0.5, y0 + 3.05)), C(160, 96, 50), M.Sand) end
  for k = 0, 5 do ball(tb, "Potato", 0.3, CF(at(tx + math.cos(k) * 0.72, tz + math.sin(k) * 0.72, y0 + 2.95)), C(220, 190, 110), M.Sand) end
  cyl(tb, "Pie", 1.2, 0.4, CF(at(tx - 0.3, tz + 2.0, y0 + 2.95)), C(200, 150, 80), M.Sand)
  cyl(tb, "PieDish", 1.35, 0.15, CF(at(tx - 0.3, tz + 2.0, y0 + 2.8)), C(190, 196, 200), M.Metal)
  cyl(tb, "Jug", 0.6, 1.0, CF(at(tx + 0.4, tz - 1.9, y0 + 3.25)), C(84, 130, 170), M.SmoothPlastic)
  P(tb, "Bread", V(0.7, 0.5, 1.4), CF(at(tx - 0.6, tz - 1.6, y0 + 3.0)) * A(0, rad(30), 0), C(176, 122, 68), M.Sand)
  local seats = { { tx + 1.3, tz - 2.3 }, { tx + 1.3, tz + 2.3 }, { tx, tz - 2.85 }, { tx, tz + 2.85 } }
  for i, sxy in seats do
    cyl(tb, "Plate", 1.0, 0.08, CF(at(sxy[1], sxy[2], y0 + 2.79)), white, M.SmoothPlastic)
    cyl(tb, "Glass", 0.3, 0.55, CF(at(sxy[1] - 0.5, sxy[2] + 0.55, y0 + 3.02)), C(200, 220, 235), M.Glass)
    P(tb, "Fork", V(0.06, 0.03, 0.6), CF(at(sxy[1] + 0.2, sxy[2] - 0.65, y0 + 2.78)), C(200, 204, 210), M.Metal)
  end
  -- the fire on the low-z wall, mantel, clock, family photos, a birthday card and paper chain
  local fp = G("Fireplace", m.Flat_Low)
  P(fp, "Breast", V(5.4, 10, 0.9), CF(at(-18.4, zc - 5.6, y0 + 5)), C(190, 136, 100), M.Plaster)
  P(fp, "Opening", V(2.8, 2.8, 0.5), CF(at(-18.4, zc - 5.25, y0 + 1.4)), C(22, 20, 20), M.SmoothPlastic)
  P(fp, "Surround", V(4.2, 0.5, 0.7), CF(at(-18.4, zc - 5.2, y0 + 3.1)), C(60, 62, 66), M.Slate)
  for _, e in { -1.75, 1.75 } do P(fp, "Jamb", V(0.7, 2.9, 0.7), CF(at(-18.4 + e, zc - 5.2, y0 + 1.45)), C(60, 62, 66), M.Slate) end
  P(fp, "Mantel", V(5.0, 0.3, 1.1), CF(at(-18.4, zc - 5.1, y0 + 3.5)), woodDark, M.Wood)
  P(fp, "Hearth", V(4.4, 0.2, 1.6), CF(at(-18.4, zc - 4.7, y0 + 0.2)), C(60, 62, 66), M.Slate)
  for k = -1, 1 do P(fp, "Log", V(1.6, 0.4, 0.4), CF(at(-18.4, zc - 5.2 + k * 0.05, y0 + 0.5 + math.abs(k) * 0.3)) * A(0, rad(k * 25), 0), C(60, 42, 30), M.Wood) end
  local fa = fire(fp, CF(at(-18.4, zc - 5.15, y0 + 0.7)), 0.55, 1.4)
  light(fa, C(255, 150, 70), 0.9, 12).Name = "FireLight"
  P(fp, "MantelClock", V(0.9, 1.0, 0.4), CF(at(-18.4, zc - 5.2, y0 + 4.15)), woodDark, M.Wood)
  cyl(fp, "MantelFace", 0.6, 0.06, CF(at(-18.4, zc - 4.98, y0 + 4.25)) * A(rad(90), 0, 0), white, M.SmoothPlastic)
  for i, e in { -1.7, -1.0, 1.1, 1.8 } do picture(fp, CF(at(-18.4 + e, zc - 5.05, y0 + 4.1)) * A(rad(-8), 0, 0), 0.6, 0.8, { C(214, 170, 130), C(96, 62, 40) }, Enum.NormalId.Back) end
  local card = P(fp, "BirthdayCard", V(0.7, 0.9, 0.05), CF(at(-17.9, zc - 4.9, y0 + 4.1)) * A(rad(-10), rad(12), 0), C(230, 190, 60), M.SmoothPlastic)
  label(gui(card, Enum.NormalId.Back, 80), "8", 0.5, 0.5, 0.8, 0.8, C(196, 60, 50), F)
  for k = 0, 11 do   -- paper chain across the room
    local t = k / 11
    P(m, "PaperChain", V(0.12, 0.5, 0.5), CF(at(-13.0 - t * 10.6, zc - 3 + t * 6, y0 + 9.0 - math.sin(t * math.pi) * 1.3)) * A(rad(k * 40), 0, 0), ({ C(196, 60, 50), C(230, 190, 60), C(84, 130, 170), C(90, 150, 100) })[k % 4 + 1], M.Fabric)
  end
  -- sideboard with a lamp and a radio on the back wall, family portrait above
  P(m.Flat_Back, "Sideboard", V(1.6, 2.7, 5.2), CF(at(-23.5, zc + 2.4, y0 + 1.35)), C(96, 62, 40), M.Wood)
  P(m.Flat_Back, "SideboardTop", V(1.8, 0.15, 5.4), CF(at(-23.5, zc + 2.4, y0 + 2.78)), C(80, 50, 32), M.Wood)
  P(m.Flat_Back, "Radio", V(0.8, 1.0, 1.6), CF(at(-23.6, zc + 3.6, y0 + 3.35)), C(120, 84, 56), M.Wood)
  P(m.Flat_Back, "RadioGrill", V(0.05, 0.6, 0.9), CF(at(-23.18, zc + 3.4, y0 + 3.4)), C(190, 160, 110), M.Fabric)
  cyl(m.Flat_Back, "LampBase", 0.4, 0.9, CF(at(-23.5, zc + 0.9, y0 + 3.3)), brass, M.Metal)
  local sh = P(m.Flat_Back, "LampShade", V(1.0, 0.8, 1.0), CF(at(-23.5, zc + 0.9, y0 + 4.1)), C(236, 196, 130), M.Neon); sh.CastShadow = false
  light(sh, C(255, 196, 130), 0.5, 9).Name = "Light"
  picture(m.Flat_Back, CF(at(-24.24, zc + 2.4, y0 + 6.2)) * A(0, rad(90), 0), 3.0, 2.2, { C(96, 62, 40), C(214, 170, 130), C(150, 60, 50), C(214, 170, 130) }, Enum.NormalId.Back)
  P(m, "Rug", V(6.4, 0.06, 9), CF(at(tx, tz, y0 + 0.15)), C(120, 50, 46), M.Fabric)
  P(m, "RugEdge", V(5.6, 0.07, 8.2), CF(at(tx, tz, y0 + 0.16)), C(170, 120, 80), M.Fabric)
  pendant(m, at(tx, tz, y0 + 7.4), 1.4, 18, C(214, 110, 70))
end
task.wait()

-- ================= THE LAMPLIGHTER'S HALL =================
local SW = {}
do
  local wz = 168
  local m = G("WorksInside")
  local x0, x1, zf, zb, y0, top = -4.6, 20.6, 159.8, 176.2, 0.6, 24
  -- inner skin: dark boards low, sooty plaster above
  local fb = G("Flat_Front", m)
  wall(fb, "Wall", CF(at(8, zf, y0)) * A(0, rad(180), 0), 25.2, top - y0, 0.2, { { -3.0, 3.0, 0, 9.9 }, { 6.5, 11, 3.4, 8.9 } }, C(120, 106, 92), M.Plaster)
  for _, e in { -1, 1 } do
    local sd = G(e == -1 and "Flat_Left" or "Flat_Right", m)
    P(sd, "Wall", V(0.2, top - y0, 16.4), CF(at(e == -1 and x0 or x1, wz, (top + y0) / 2)), C(120, 106, 92), M.Plaster)
    P(sd, "Boards", V(0.12, 5, 16.4), CF(at((e == -1 and x0 or x1) - e * 0.14, wz, y0 + 2.5)), C(70, 54, 42), M.WoodPlanks)
  end
  P(m, "Ceiling", V(25.2, 0.2, 16.4), CF(at(8, wz, top - 0.1)), C(70, 64, 60), M.Plaster)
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
  local mg = gui(mp, Enum.NormalId.Right, 40)
  for i = 0, 5 do frame(mg, 0.5, 0.12 + i * 0.15, 0.9, 0.02, C(120, 104, 80)) end
  for i = 0, 4 do frame(mg, 0.14 + i * 0.18, 0.5, 0.015, 0.86, C(120, 104, 80)) end
  for i = 1, 46 do frame(mg, 0.08 + ((i * 37) % 84) / 100, 0.08 + ((i * 53) % 84) / 100, 0.022, 0.03, (i == 9 or i == 30) and C(30, 30, 34) or C(230, 170, 60), 1) end
  label(mg, "EVERY LAMP IN TOWN", 0.5, 0.045, 0.6, 0.06, C(60, 50, 40), F)
  local tl = P(m.Flat_Left, "Tally", V(0.08, 3.0, 2.2), CF(at(x0 + 0.2, wz + 5.6, y0 + 7.4)), white, M.SmoothPlastic)
  local tg = gui(tl, Enum.NormalId.Right, 60)
  label(tg, "DARK BY MORNING", 0.5, 0.1, 0.9, 0.12, C(120, 30, 30), F)
  for i = 0, 10 do frame(tg, 0.5, 0.24 + i * 0.065, 0.76, 0.012, C(60, 56, 50)); if i < 9 then frame(tg, 0.2, 0.24 + i * 0.065, 0.05, 0.04, C(30, 30, 34), 0.2) end end
  -- workbench on the right wall: spare lamp heads, glass panes, oil cans, tools, coils of wire
  local wb = G("Bench", m)
  P(wb, "Top", V(2.6, 0.3, 9), CF(at(x1 - 1.5, wz - 2.5, y0 + 2.9)), C(96, 72, 50), M.WoodPlanks)
  for _, dz in { -4, 0, 4 } do P(wb, "Leg", V(2.2, 2.7, 0.35), CF(at(x1 - 1.5, wz - 2.5 + dz, y0 + 1.4)), C(70, 52, 38), M.Wood) end
  P(wb, "Shelf", V(2.4, 0.2, 8.6), CF(at(x1 - 1.5, wz - 2.5, y0 + 0.9)), C(70, 52, 38), M.Wood)
  for k = 0, 2 do   -- lamp heads waiting for repair
    local b = CF(at(x1 - 1.6, wz - 5.6 + k * 2.6, y0 + 3.1))
    P(wb, "HeadTray", V(1.3, 0.14, 1.3), b, iron, M.Metal)
    for _, dx in { -0.58, 0.58 } do for _, dz in { -0.58, 0.58 } do P(wb, "HeadCage", V(0.1, 1.4, 0.1), b * CF(dx, 0.75, dz), iron, M.Metal) end end
    P(wb, "HeadCap", V(1.6, 0.18, 1.6), b * CF(0, 1.5, 0), iron, M.Metal)
    if k ~= 1 then local g = P(wb, "HeadGlass", V(1.1, 1.3, 1.1), b * CF(0, 0.75, 0), C(255, 232, 190), M.Glass); g.Transparency = 0.6 end
  end
  for k = 0, 3 do cyl(wb, "OilCan", 0.8, 1.2, CF(at(x1 - 1.3, wz - 5.6 + k * 1.1, y0 + 1.6)), C(70, 90, 80), M.Metal) end
  for k = 0, 2 do cyl(wb, "WireCoil", 1.4, 0.4, CF(at(x1 - 1.6, wz + 0.4 + k * 0.5, y0 + 1.2 + k * 0.42)), C(150, 96, 60), M.Metal) end
  P(wb, "Hammer", V(0.2, 0.2, 1.3), CF(at(x1 - 2.2, wz - 1.2, y0 + 3.15)) * A(0, rad(25), 0), woodDark, M.Wood)
  P(wb, "HammerHead", V(0.7, 0.3, 0.3), CF(at(x1 - 2.45, wz - 0.65, y0 + 3.15)) * A(0, rad(25), 0), C(80, 84, 90), M.Metal)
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
  local hb = pendant(m, at(8, wz - 1.5, top - 9), 0.9, 26, C(60, 62, 70))
  local wash = P(m, "WallGlow", V(0.3, 0.3, 0.3), CF(at(8, zw - 3.2, y0 + 10)), iron); wash.Transparency = 1; wash.CastShadow = false; wash.CanQuery = false
  local wl2 = light(wash, C(255, 190, 120), 0.6, 26); wl2.Name = "Light"
end
task.wait()

-- ================= PROPS =================
do
  local pr = G("Props")
  -- the ladder: two worn rails, rungs, one mended with wire, paint splashes, a rag tied to the top. Leans on Lamp_7.
  local ld = G("Ladder", pr)
  local lamp = set.Lamps.Lamp_7
  local bar = lamp.LadderBar.Position
  local foot = V(bar.X + 2.6, O.Y + 0.9, bar.Z)                 -- on the pavement, 2.6 studs out from the post
  local top = V(bar.X + 0.2, bar.Y + 0.9, bar.Z)
  local len = (top - foot).Magnitude
  local mid = CFrame.lookAt((foot + top) / 2, top) * A(rad(-90), 0, 0)   -- local +y runs up the ladder
  local rails = {}
  for _, e in { -0.8, 0.8 } do
    local r = P(ld, "Rail", V(0.26, len, 0.34), mid * CF(0, 0, e), C(150, 112, 70), M.Wood); table.insert(rails, r)
  end
  local nr = math.floor(len / 1.05)
  for k = 1, nr do
    local y = -len / 2 + k * (len / (nr + 1))
    P(ld, "Rung", V(0.2, 0.2, 1.6), mid * CF(0, y, 0), C(132, 96, 60), M.Wood)
    if k == 4 then for j = -1, 1 do P(ld, "WireMend", V(0.26, 0.05, 0.1), mid * CF(0, y, 0.3 + j * 0.12), C(160, 164, 170), M.Metal) end end
  end
  for i, sp in { { 0.3, C(226, 220, 204) }, { -0.2, C(84, 110, 150) }, { 0.12, C(150, 60, 50) } } do
    P(ld, "PaintSplash", V(0.28, 0.5 + i * 0.1, 0.36), mid * CF(0, sp[1] * len, (i % 2 == 0) and 0.8 or -0.8), sp[2], M.SmoothPlastic)
  end
  P(ld, "Rag", V(0.1, 0.9, 0.5), mid * CF(-0.2, len / 2 - 0.5, 0.8) * A(0, 0, rad(12)), C(170, 60, 50), M.Fabric)
  for _, e in { -0.8, 0.8 } do P(ld, "Foot", V(0.36, 0.2, 0.44), mid * CF(0, -len / 2, e), C(40, 40, 44), M.Metal) end
  ld.PrimaryPart = rails[1]
  -- the lunchbox on the kitchen counter: dented tin, hinged lid standing open, clasp, handle, his name on tape
  local lb = G("Lunchbox", pr)
  local b = CF(at(-13.2, 59 + 3.6, 0.7 + 2.52))
  local tin, tinDark = C(84, 128, 150), C(62, 98, 118)
  P(lb, "Base", V(1.2, 0.12, 1.7), b, tinDark, M.Metal)
  for _, e in { -1, 1 } do P(lb, "SideLong", V(0.1, 0.6, 1.7), b * CF(e * 0.55, 0.3, 0), tin, M.Metal) end
  for _, e in { -1, 1 } do P(lb, "SideShort", V(1.2, 0.6, 0.1), b * CF(0, 0.3, e * 0.8), tin, M.Metal) end
  for _, e in { { -0.55, -0.8 }, { 0.55, -0.8 }, { -0.55, 0.8 }, { 0.55, 0.8 } } do cyl(lb, "Corner", 0.16, 0.6, b * CF(e[1], 0.3, e[2]), tinDark, M.Metal) end
  local lid = G("Lid", lb)
  local hinge = b * CF(0.6, 0.62, 0) * A(0, 0, rad(-78))          -- open, leaning back toward the window
  local lp = P(lid, "Panel", V(1.25, 0.1, 1.75), hinge * CF(-0.62, 0, 0), tin, M.Metal)
  P(lid, "Dent", V(0.5, 0.04, 0.6), hinge * CF(-0.7, 0.06, 0.3), tinDark, M.Metal)
  P(lid, "HandleL", V(0.08, 0.3, 0.08), hinge * CF(-0.62, 0.2, -0.4), C(200, 204, 210), M.Metal)
  P(lid, "HandleR", V(0.08, 0.3, 0.08), hinge * CF(-0.62, 0.2, 0.4), C(200, 204, 210), M.Metal)
  P(lid, "HandleBar", V(0.1, 0.1, 0.9), hinge * CF(-0.62, 0.36, 0), C(196, 60, 50), M.SmoothPlastic)
  local tape = P(lid, "NameTape", V(0.36, 0.02, 1.0), hinge * CF(-0.95, -0.06, 0), C(236, 228, 208), M.SmoothPlastic)
  label(gui(tape, Enum.NormalId.Bottom, 160), "NED", 0.5, 0.5, 0.9, 0.9, C(30, 30, 34), F)
  P(lb, "Clasp", V(0.06, 0.26, 0.34), b * CF(-0.62, 0.4, 0), C(200, 204, 210), M.Metal)
  P(lb, "Napkin", V(0.9, 0.06, 1.3), b * CF(0, 0.1, 0), C(214, 80, 66), M.Fabric)
  lid.PrimaryPart = lp; lb.PrimaryPart = lb.Base
  lb:SetAttribute("HingeNote", "Lid pivots about the Base edge at local x +0.6, y +0.62")
end

local n = 0; for _, r in { set.Kitchen7, set.Dining5, set.WorksInside, set.Props } do n += #r:GetDescendants() end
return "interiors built: " .. n .. " instances; switches " .. (#set.WorksInside.SwitchWall:GetChildren())
