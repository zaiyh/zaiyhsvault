-- Wickham interiors, part 1: the two rooms you can see into from the lane. Run: run_wick.py props+interiors.
-- Kitchen7 : the boy's kitchen inside H7_Boy. The counter where Mum packs his lunch is UNDER the front window, so her
--            hands and their own streetlight (Lamp_7) are in one frame.
-- Dining5  : next door's dining room inside H5_Family. Two chairs have their backs to the window: the family cannot
--            see their light (Lamp_5) go dark behind them.
-- Lining walls are Models named Flat_* so shot code can hide the one the lens stands behind.
-- STILL TO BUILD (after the town is approved): the lamplighter's hall and its wall of switches inside Works.
local I = reset("Interiors")
local white = C(236, 232, 222)
local function room(b, name, y0, y1, x0, x1, wallCol, dadoCol, holes)   -- lines the inside of a hollow building between local x0..x1
  local m = G(name, I)
  local zf, zb = -b.d / 2 + 0.86, b.d / 2 - 0.86
  local hs = {}; for _, o in holes or {} do table.insert(hs, { o[1] - (x0 + x1) / 2, o[2] - (x0 + x1) / 2, o[3] - y0, o[4] - y0 }) end
  wall(G("Flat_Front", m), "Wall", b.cf * CF((x0 + x1) / 2, y0, zf), x1 - x0, y1 - y0, 0.12, hs, wallCol, M.Plaster)
  P(G("Flat_Back", m), "Wall", V(x1 - x0, y1 - y0, 0.12), b.cf * CF((x0 + x1) / 2, (y0 + y1) / 2, zb), wallCol, M.Plaster)
  P(G("Flat_Left", m), "Wall", V(0.12, y1 - y0, zb - zf), b.cf * CF(x0, (y0 + y1) / 2, 0), wallCol, M.Plaster)
  P(G("Flat_Right", m), "Wall", V(0.12, y1 - y0, zb - zf), b.cf * CF(x1, (y0 + y1) / 2, 0), wallCol, M.Plaster)
  if dadoCol then
    P(m.Flat_Back, "Dado", V(x1 - x0, 2.6, 0.16), b.cf * CF((x0 + x1) / 2, y0 + 1.3, zb - 0.04), dadoCol, M.WoodPlanks)
    P(m.Flat_Left, "Dado", V(0.16, 2.6, zb - zf), b.cf * CF(x0 + 0.04, y0 + 1.3, 0), dadoCol, M.WoodPlanks)
    P(m.Flat_Right, "Dado", V(0.16, 2.6, zb - zf), b.cf * CF(x1 - 0.04, y0 + 1.3, 0), dadoCol, M.WoodPlanks)
  end
  return m, zf, zb
end
-- ---------- furniture and tableware (2026-12-25) ----------
-- The first rooms were dressed with plain cylinders, box lampshades and neon balls for flames. Every prop here has a
-- silhouette (handle, spout, rim, lid), a second colour or material and stepped ends; fire and steam are particles
-- (stage 3; lessons 2026-12-24 "bland models"). Each takes a CFrame ON the surface it stands on.
local function chair(p, c, col, cushion)   -- c on the floor; the sitter faces c's -z. Ladder back, seat top at 2.11
  P(p, "Seat", V(1.7, 0.22, 1.7), c * CF(0, 2.0, 0), col, M.Wood)
  if cushion then P(p, "Cushion", V(1.46, 0.12, 1.46), c * CF(0, 2.15, 0), cushion, M.Fabric) end
  for _, e in { -0.72, 0.72 } do P(p, "Leg", V(0.2, 1.9, 0.2), c * CF(e, 0.95, -0.72), col, M.Wood); P(p, "BackPost", V(0.2, 4.6, 0.2), c * CF(e, 2.3, 0.74), col, M.Wood) end
  for k = 0, 2 do P(p, "Slat", V(1.3, 0.3, 0.12), c * CF(0, 2.95 + k * 0.62, 0.74), col, M.Wood) end
  P(p, "Rail", V(1.3, 0.12, 0.12), c * CF(0, 0.8, -0.72), col, M.Wood)
end
local function rcyl(p, name, d, h, c, col, mat, e)   -- upright cylinder standing on c, both ends stepped in by e
  e = e or math.min(0.06, h * 0.2)
  local q = cyl(p, name, d, h - 2 * e, c * CF(0, h / 2, 0), col, mat)
  cyl(p, name .. "Edge", d - 2.2 * e, e, c * CF(0, e / 2, 0), col, mat); cyl(p, name .. "Edge", d - 2.2 * e, e, c * CF(0, h - e / 2, 0), col, mat)
  return q
end
local function ell(p, name, size, cf, col)   -- an ellipsoid, flat colour
  local q = P(p, name, size, cf, col, M.SmoothPlastic); local sm = Instance.new("SpecialMesh"); sm.MeshType = Enum.MeshType.Sphere; sm.Parent = q
  return q
end
local function grip(p, name, c, r, h, t, col, mat)   -- a squared handle on c's +x side; c at the body's base centre, r its radius, h its height
  P(p, name, V(0.2, t, t), c * CF(r + 0.07, h * 0.76, 0), col, mat); P(p, name, V(0.2, t, t), c * CF(r + 0.07, h * 0.3, 0), col, mat)
  P(p, name, V(t, h * 0.46 + t, t), c * CF(r + 0.17, h * 0.53, 0), col, mat)
end
local function steam(p, cf, s)   -- pale steam: particles, small and slow
  local a, e = smoke(p, cf, s, V(0, 0, 0)); a.Name = "Steam"; e.Name = "Steam"
  e.Rate = 8; e.Lifetime = NumberRange.new(1.4, 2.4); e.Speed = NumberRange.new(1.6 * s, 2.6 * s)
  e.Size = NS(0.4 * s, 1.1 * s, 2 * s); e.Transparency = NS(0.55, 0.72, 1); e.Color = ColorSequence.new(C(236, 236, 240)); e.LightInfluence = 0.5; e.LightEmission = 0.15
  return e
end
local function pendant(p, c, b, r, shade, drop)   -- c at the ceiling: rose, flex, a stepped enamel shade, a small warm bulb tucked under it
  drop = drop or 1.0
  cyl(p, "Rose", 0.5, 0.14, c * CF(0, -0.07, 0), brass, M.Metal); P(p, "Flex", V(0.07, drop, 0.07), c * CF(0, -drop / 2, 0), C(30, 30, 34), M.Metal)
  local t = c * CF(0, -drop, 0)
  cyl(p, "ShadeCap", 0.42, 0.3, t * CF(0, -0.15, 0), brass, M.Metal); cyl(p, "ShadeNeck", 0.9, 0.2, t * CF(0, -0.4, 0), shade, M.Metal)
  cyl(p, "Shade", 1.5, 0.2, t * CF(0, -0.6, 0), shade, M.Metal); cyl(p, "ShadeRim", 2.0, 0.14, t * CF(0, -0.77, 0), shade, M.Metal)
  cyl(p, "ShadeInside", 1.84, 0.03, t * CF(0, -0.845, 0), C(150, 130, 96), M.SmoothPlastic).CastShadow = false   -- NOT white: the bulb sits a hand away (stage 3: no strong light near white)
  local bulb = ball(p, "Bulb", 0.4, t * CF(0, -0.98, 0), C(255, 206, 140), M.Neon); bulb.CastShadow = false
  local l = light(bulb, C(255, 196, 130), b, r); l.Name = "RoomLight"; l.Shadows = true
  return bulb
end
local function plate(p, c, col, band)
  col = col or white
  cyl(p, "Plate", 1.12, 0.06, c * CF(0, 0.03, 0), col, M.SmoothPlastic)
  if band then cyl(p, "PlateBand", 0.98, 0.066, c * CF(0, 0.033, 0), band, M.SmoothPlastic) end
  cyl(p, "PlateWell", 0.8, 0.072, c * CF(0, 0.036, 0), col:Lerp(C(150, 140, 126), 0.16), M.SmoothPlastic)
end
local function mug(p, c, col, tea)   -- handle on c's +x
  col = col or white
  rcyl(p, "Mug", 0.46, 0.5, c, col, M.SmoothPlastic, 0.05); cyl(p, "MugTea", 0.33, 0.03, c * CF(0, 0.49, 0), tea or C(104, 66, 38), M.SmoothPlastic)
  grip(p, "MugHandle", c, 0.23, 0.5, 0.07, col, M.SmoothPlastic)
end
local function setting(p, c, col, band)   -- plate, knife, fork and a cup; the sitter is on c's +z side
  local steel = C(190, 194, 200)
  plate(p, c, col, band); mug(p, c * CF(0.66, 0, -0.6) * A(0, rad(-40), 0), col)
  P(p, "Knife", V(0.09, 0.03, 0.78), c * CF(0.74, 0.015, 0.1), steel, M.Metal)
  P(p, "Fork", V(0.07, 0.03, 0.5), c * CF(-0.74, 0.015, 0.2), steel, M.Metal); P(p, "ForkHead", V(0.14, 0.03, 0.26), c * CF(-0.74, 0.015, -0.18), steel, M.Metal)
end
local function kettle(p, c, col)   -- a copper kettle on c, spout toward c's -z, steaming
  col = col or C(178, 104, 60); local dark = C(34, 30, 30)
  cyl(p, "KettleFoot", 0.9, 0.1, c * CF(0, 0.05, 0), col:Lerp(C(0, 0, 0), 0.4), M.Metal)
  ell(p, "KettleBody", V(1.36, 1.0, 1.36), c * CF(0, 0.58, 0), col)
  cyl(p, "KettleLid", 0.64, 0.1, c * CF(0, 1.08, 0), col:Lerp(C(255, 240, 200), 0.18), M.Metal); ball(p, "KettleKnob", 0.2, c * CF(0, 1.21, 0), dark, M.SmoothPlastic)
  for _, e in { -1, 1 } do P(p, "KettleArm", V(0.1, 0.6, 0.12), c * CF(e * 0.47, 1.26, 0) * A(0, 0, rad(e * 10)), dark, M.SmoothPlastic) end
  P(p, "KettleGrip", V(0.96, 0.13, 0.18), c * CF(0, 1.58, 0), dark, M.SmoothPlastic)
  cyl(p, "KettleSpout", 0.3, 0.52, c * CF(0, 0.72, -0.72) * A(rad(-50), 0, 0), col, M.Metal)
  cyl(p, "KettleSpout", 0.2, 0.4, c * CF(0, 0.99, -1.03) * A(rad(-38), 0, 0), col, M.Metal)
  return steam(p, c * CF(0, 1.2, -1.16), 0.28)
end
local function pan(p, c)   -- an iron pan on c, handle toward c's +x
  local ic = C(40, 40, 44)
  rcyl(p, "Pan", 1.3, 0.34, c, ic, M.Metal, 0.05); cyl(p, "PanFood", 1.06, 0.03, c * CF(0, 0.335, 0), C(150, 98, 52), M.SmoothPlastic)
  P(p, "PanHandle", V(1.0, 0.1, 0.17), c * CF(1.1, 0.25, 0), ic, M.Metal)
end
local CRUST, CRUMB = C(172, 114, 60), C(236, 214, 170)
local function loaf(p, c)   -- a round crusty loaf on c, three slashes across the top
  ell(p, "Loaf", V(1.5, 0.76, 1.0), c * CF(0, 0.37, 0), CRUST)
  for k = -1, 1 do P(p, "LoafSlash", V(0.06, 0.03, 0.46), c * CF(k * 0.33, 0.735 - math.abs(k) * 0.035, 0) * A(0, rad(30), 0), C(230, 196, 140), M.SmoothPlastic) end
end
local function slice(p, c, name)   -- a slice of that loaf lying flat on c
  cyl(p, (name or "Slice") .. "Crust", 0.74, 0.1, c * CF(0, 0.05, 0), CRUST, M.SmoothPlastic); return cyl(p, name or "Slice", 0.62, 0.11, c * CF(0, 0.055, 0), CRUMB, M.SmoothPlastic)
end
local function apple(p, c, col)
  local q = ball(p, "Apple", 0.5, c * CF(0, 0.25, 0), col or C(178, 46, 40), M.SmoothPlastic)
  P(p, "AppleStem", V(0.04, 0.16, 0.04), c * CF(0.02, 0.53, 0) * A(0, 0, rad(-14)), C(84, 56, 34), M.Wood)
  P(p, "AppleLeaf", V(0.2, 0.02, 0.11), c * CF(0.13, 0.56, 0.02) * A(0, rad(20), rad(16)), C(92, 144, 64), M.SmoothPlastic)
  return q
end
local function jar(p, c, jam)   -- a jam jar on c, label toward c's +z
  rcyl(p, "Jar", 0.5, 0.56, c, jam or C(150, 36, 46), M.SmoothPlastic, 0.05)
  cyl(p, "JarLid", 0.54, 0.1, c * CF(0, 0.61, 0), C(204, 172, 92), M.Metal); P(p, "JarLabel", V(0.3, 0.26, 0.03), c * CF(0, 0.29, 0.245), C(236, 228, 204), M.SmoothPlastic)
end
local function candle(p, c)   -- a brass candlestick on c, lit: the flame is particles round a small core (particles vanish behind glass, the core does not)
  rcyl(p, "CandleBase", 0.56, 0.1, c, brass, M.Metal, 0.03); cyl(p, "CandleStem", 0.13, 0.64, c * CF(0, 0.42, 0), brass, M.Metal)
  ball(p, "CandleKnop", 0.24, c * CF(0, 0.4, 0), brass, M.Metal); cyl(p, "CandlePan", 0.42, 0.05, c * CF(0, 0.75, 0), brass, M.Metal)
  cyl(p, "CandleWax", 0.16, 0.6, c * CF(0, 1.07, 0), C(232, 222, 196), M.SmoothPlastic); P(p, "CandleWick", V(0.025, 0.07, 0.025), c * CF(0, 1.4, 0), C(30, 26, 24))
  ball(p, "FlameCore", 0.09, c * CF(0, 1.47, 0), C(255, 214, 130), M.Neon).CastShadow = false
  local a, e = fire(p, c * CF(0, 1.44, 0), 0.17, 0.04); e.Rate = 30; e.Speed = NumberRange.new(0.25, 0.42); e.Lifetime = NumberRange.new(0.45, 0.75); e.SpreadAngle = Vector2.new(3, 3)
  light(a, C(255, 196, 120), 0.3, 6).Name = "CandleLight"
end
local function tureen(p, c, col, band)   -- an open soup tureen on c with a ladle, steaming
  col = col or C(228, 222, 206); band = band or C(84, 120, 170)
  cyl(p, "TureenFoot", 0.9, 0.14, c * CF(0, 0.07, 0), col, M.SmoothPlastic); rcyl(p, "Tureen", 1.7, 0.82, c * CF(0, 0.12, 0), col, M.SmoothPlastic, 0.14)
  cyl(p, "TureenBand", 1.73, 0.12, c * CF(0, 0.56, 0), band, M.SmoothPlastic); cyl(p, "TureenRim", 1.84, 0.08, c * CF(0, 0.96, 0), col, M.SmoothPlastic)
  cyl(p, "Soup", 1.56, 0.03, c * CF(0, 0.995, 0), C(196, 120, 52), M.SmoothPlastic)
  for _, e in { -1, 1 } do P(p, "TureenEar", V(0.26, 0.1, 0.44), c * CF(e * 0.94, 0.74, 0), col, M.SmoothPlastic) end
  P(p, "Ladle", V(0.07, 0.07, 1.3), c * CF(0.3, 1.24, -0.5) * A(rad(38), rad(24), 0), C(190, 194, 200), M.Metal)
  return steam(p, c * CF(0, 1.06, 0), 0.5)
end
local function jug(p, c, col, band)   -- a milk jug on c: handle on c's +x, lip on -x
  col = col or C(120, 150, 190)
  cyl(p, "JugFoot", 0.52, 0.08, c * CF(0, 0.04, 0), col, M.SmoothPlastic); ell(p, "Jug", V(0.9, 1.0, 0.9), c * CF(0, 0.55, 0), col)
  rcyl(p, "JugNeck", 0.54, 0.44, c * CF(0, 0.92, 0), col, M.SmoothPlastic, 0.04); cyl(p, "JugMilk", 0.4, 0.02, c * CF(0, 1.355, 0), C(240, 236, 224), M.SmoothPlastic)
  P(p, "JugLip", V(0.22, 0.1, 0.24), c * CF(-0.3, 1.3, 0) * A(0, 0, rad(-22)), col, M.SmoothPlastic)
  grip(p, "JugHandle", c * CF(0, 0.34, 0), 0.3, 0.9, 0.09, col, M.SmoothPlastic)
  if band then cyl(p, "JugBand", 0.92, 0.08, c * CF(0, 0.55, 0), band, M.SmoothPlastic) end
end
local function roast(p, c)   -- a roast bird on an oval platter with potatoes; long way along c's x
  ell(p, "Platter", V(2.0, 0.12, 1.4), c * CF(0, 0.05, 0), C(226, 230, 240)); ell(p, "PlatterWell", V(1.6, 0.1, 1.05), c * CF(0, 0.075, 0), C(204, 210, 226))
  local skin = C(176, 108, 48)
  ell(p, "Roast", V(1.15, 0.7, 0.86), c * CF(0, 0.44, 0), skin)
  for _, e in { -1, 1 } do ell(p, "RoastLeg", V(0.5, 0.3, 0.3), c * CF(0.5, 0.34, e * 0.36) * A(0, rad(e * 25), rad(20)), skin:Lerp(C(120, 70, 30), 0.25)) end
  for k = 0, 2 do ball(p, "Potato", 0.28, c * CF(-0.66 + k * 0.08, 0.22, (k - 1) * 0.42), C(214, 176, 96), M.SmoothPlastic) end
end
local function basket(p, c, d)   -- a bread basket on c: wicker, a cloth, three rolls
  local wk = C(170, 130, 80); d = d or 1.4
  rcyl(p, "Basket", d, 0.46, c, wk, M.Fabric, 0.08); cyl(p, "BasketBand", d + 0.03, 0.08, c * CF(0, 0.3, 0), wk:Lerp(C(90, 60, 30), 0.4), M.Fabric)
  cyl(p, "BasketCloth", d - 0.18, 0.03, c * CF(0, 0.465, 0), C(226, 216, 196), M.Fabric)
  for k = 0, 2 do ell(p, "Roll", V(0.5, 0.38, 0.44), c * CF(math.cos(k * 2.1) * d * 0.2, 0.6, math.sin(k * 2.1) * d * 0.2) * A(0, k, 0), C(196, 142, 78)) end
end
-- THE TIN LUNCHBOX (the boy's): lies flat on c, hinge along c's -z edge, handle and clasps on +z. Black tin with white
-- lines like the catalog one zaiyh saw on the kit stand, but this one OPENS: Lid is a Model pivoted on the hinge, so a
-- shot turns it with  Lid:PivotTo(box:GetAttribute hinge frame * CFrame.Angles(-angle, 0, 0)).  open = degrees (0 shut).
local function lunchbox(p, c, open)
  local m = G("Lunchbox", p); local tin, line, chrome = C(26, 26, 30), C(232, 230, 222), C(196, 200, 206)
  local Wd, D, T, L = 1.5, 1.12, 0.34, 0.2
  local tray = P(m, "Tray", V(Wd, 0.05, D), c * CF(0, 0.025, 0), tin, M.Metal); m.PrimaryPart = tray
  P(m, "TrayLining", V(Wd - 0.1, 0.012, D - 0.1), c * CF(0, 0.056, 0), C(112, 114, 122), M.Metal)
  for _, e in { -1, 1 } do
    P(m, "TrayWall", V(Wd, T, 0.05), c * CF(0, T / 2, e * (D / 2 - 0.025)), tin, M.Metal); P(m, "TrayWall", V(0.05, T, D), c * CF(e * (Wd / 2 - 0.025), T / 2, 0), tin, M.Metal)
    P(m, "TrayLine", V(Wd + 0.01, 0.05, 0.012), c * CF(0, T - 0.09, e * (D / 2 + 0.003)), line); P(m, "TrayLine", V(0.012, 0.05, D + 0.01), c * CF(e * (Wd / 2 + 0.003), T - 0.09, 0), line)
  end
  P(m, "HandleMount", V(0.1, 0.1, 0.1), c * CF(-0.3, T - 0.02, D / 2 + 0.05), chrome, M.Metal); P(m, "HandleMount", V(0.1, 0.1, 0.1), c * CF(0.3, T - 0.02, D / 2 + 0.05), chrome, M.Metal)
  P(m, "Handle", V(0.74, 0.09, 0.1), c * CF(0, T - 0.02, D / 2 + 0.15), C(40, 38, 40), M.SmoothPlastic)
  local H = c * CF(0, T, -D / 2)                                    -- the hinge line
  m:SetAttribute("HingeY", T); m:SetAttribute("HingeZ", -D / 2)
  local lid = G("Lid", m); local Ho = H * A(rad(-(open or 0)), 0, 0)
  P(lid, "LidTop", V(Wd, 0.05, D), Ho * CF(0, L - 0.025, D / 2), tin, M.Metal); P(lid, "LidLining", V(Wd - 0.1, 0.012, D - 0.1), Ho * CF(0, L - 0.056, D / 2), C(112, 114, 122), M.Metal)
  for _, e in { -1, 1 } do
    P(lid, "LidWall", V(Wd, L, 0.05), Ho * CF(0, L / 2, D / 2 + e * (D / 2 - 0.025)), tin, M.Metal); P(lid, "LidWall", V(0.05, L, D), Ho * CF(e * (Wd / 2 - 0.025), L / 2, D / 2), tin, M.Metal)
    P(lid, "LidLine", V(Wd + 0.01, 0.045, 0.012), Ho * CF(0, 0.07, D / 2 + e * (D / 2 + 0.003)), line); P(lid, "LidLine", V(0.012, 0.045, D + 0.01), Ho * CF(e * (Wd / 2 + 0.003), 0.07, D / 2), line)
  end
  for _, e in { -0.5, 0.5 } do P(lid, "Clasp", V(0.16, 0.2, 0.04), Ho * CF(e, 0.06, D + 0.03), chrome, M.Metal) end
  lid.WorldPivot = Ho
  return m
end
-- ================= KITCHEN (number 7) =================
do
  local b = B("H7_Boy")
  local fy, cy = 1.4, 9.0                                       -- floor top, ceiling under the bedroom floor
  local m, zf, zb = room(b, "Kitchen7", fy, cy, -5.64, 5.64, C(214, 200, 170), C(96, 120, 100), { { -4.9, -1.7, 0.4, 7.9 }, { 0.5, 5.1, 3.6, 8.4 } })
  local function at2(lx, ly, lz, yaw) return b.cf * CF(lx, fy + ly, lz) * A(0, rad(yaw or 0), 0) end
  P(m, "Lino", V(11.2, 0.06, 11.4), at2(0, 0.03, 0), C(150, 130, 100), M.SmoothPlastic)
  for k = 0, 3 do P(m, "LinoCheck", V(2.8, 0.07, 11.4), at2(-4.2 + k * 2.8 + ((k % 2 == 0) and 0 or 0), 0.035, 0), (k % 2 == 0) and C(150, 130, 100) or C(170, 152, 120), M.SmoothPlastic) end
  -- THE COUNTER under the window: worn top, bread board, the lunch things laid out
  local ct = G("Counter", m)
  P(ct, "Body", V(6.4, 2.0, 1.9), at2(2.4, 1.0, zf + 1.05), C(96, 120, 100), M.WoodPlanks); P(ct, "Top", V(6.7, 0.2, 2.1), at2(2.4, 2.1, zf + 1.1), C(176, 150, 110), M.Wood)
  for k = 0, 2 do P(ct, "Drawer", V(1.8, 0.6, 0.06), at2(0.3 + k * 2.1, 1.55, zf + 2.02), C(84, 106, 88), M.Wood); ball(ct, "DrawerKnob", 0.2, at2(0.3 + k * 2.1, 1.55, zf + 2.1), brass, M.Metal) end
  -- She stands at x 2.4, facing the window. Straight in front of her the cloth with two slices on it (she wraps the
  -- bread there); to her left the open lunchbox, turned so its lid stands on the far side from her and from a lens at
  -- the window end of the counter (R6 arms are a stud wide: from either side of her an arm hides the box), and the
  -- apple; further left her tea going cold and two washed plates; to her right the board with the loaf, knife and jam.
  local top = 2.2
  local tw = at2(2.4, top + 0.015, zf + 1.45, -6)
  P(ct, "TeaTowel", V(1.25, 0.03, 0.95), tw, C(232, 226, 210), M.Fabric); for _, e in { -0.4, 0.4 } do P(ct, "TowelStripe", V(0.1, 0.032, 0.95), tw * CF(e, 0, 0), C(170, 60, 56), M.Fabric) end
  slice(ct, at2(2.3, top + 0.03, zf + 1.45), "Slice1"); slice(ct, at2(2.44, top + 0.14, zf + 1.5, 24), "Slice2")
  lunchbox(ct, at2(0.85, top, zf + 1.1, 90), 104); apple(ct, at2(1.72, top, zf + 1.72))
  mug(ct, at2(-0.5, top, zf + 1.5, 150), C(96, 120, 100)); plate(ct, at2(-0.42, top, zf + 0.66), white, C(96, 120, 100)); plate(ct, at2(-0.42, top + 0.075, zf + 0.66), white, C(96, 120, 100))
  P(ct, "BreadBoard", V(1.7, 0.1, 1.15), at2(4.9, top + 0.05, zf + 1.35, 6), C(190, 150, 100), M.Wood); loaf(ct, at2(5.0, top + 0.1, zf + 1.3, 6))
  local kn = at2(4.3, top + 0.115, zf + 1.5, 20)
  P(ct, "BreadKnife", V(0.07, 0.03, 0.85), kn, C(196, 200, 206), M.Metal); P(ct, "KnifeHandle", V(0.1, 0.07, 0.42), kn * CF(0, 0.01, 0.62), C(84, 56, 34), M.Wood)
  jar(ct, at2(5.35, top, zf + 0.42))
  ct:SetAttribute("Top", fy + 2.2)
  -- the range on the back wall, kettle on, the one warm thing in the house
  local rg = G("Range", m)
  P(rg, "Body", V(4, 3, 1.8), at2(2.6, 1.5, zb - 1.0), C(30, 30, 34), M.Metal); P(rg, "Hood", V(4.4, 0.4, 2.2), at2(2.6, 5.4, zb - 1.1), C(40, 40, 44), M.Metal); P(rg, "Flue", V(0.9, 3, 0.9), at2(2.6, 6.6, zb - 0.6), C(40, 40, 44), M.Metal)
  P(rg, "Hob", V(4.2, 0.14, 2.0), at2(2.6, 3.07, zb - 1.0), C(46, 46, 50), M.Metal)
  for _, e in { -0.95, 0.95 } do cyl(rg, "HotPlate", 1.25, 0.04, at2(2.6 + e, 3.15, zb - 1.0), C(22, 22, 24), M.Metal) end
  P(rg, "OvenDoor", V(1.8, 1.7, 0.08), at2(3.5, 1.5, zb - 1.93), C(46, 46, 52), M.Metal); P(rg, "OvenHandle", V(1.3, 0.1, 0.12), at2(3.5, 2.15, zb - 2.02), brass, M.Metal)
  P(rg, "Rail", V(3.9, 0.07, 0.07), at2(2.6, 2.8, zb - 2.0), brass, M.Metal)
  local fg = P(rg, "FireDoor", V(1.2, 0.9, 0.1), at2(1.5, 1.4, zb - 1.92), C(255, 120, 50), M.Neon); fg.CastShadow = false; light(fg, C(255, 130, 60), 0.6, 9).Name = "RangeGlow"
  for k = -1, 1 do P(rg, "FireBar", V(0.1, 0.9, 0.06), at2(1.5 + k * 0.36, 1.4, zb - 1.99), C(22, 22, 24), M.Metal) end
  kettle(rg, at2(3.55, 3.17, zb - 1.0)); pan(rg, at2(1.65, 3.17, zb - 1.0, 160))
  -- table for two, set for one breakfast; his chair pushed out
  local tb = G("Table", m)
  P(tb, "Top", V(4.2, 0.25, 3), at2(-2.2, 2.6, 1.6), C(150, 112, 70), M.Wood); for _, e in { -1.8, 1.8 } do for _, f in { -1.2, 1.2 } do P(tb, "Leg", V(0.3, 2.5, 0.3), at2(-2.2 + e, 1.25, 1.6 + f), C(132, 96, 60), M.Wood) end end
  P(tb, "Cloth", V(1.8, 0.04, 2.6), at2(-2.2, 2.74, 1.6), C(196, 70, 80), M.Fabric); setting(tb, at2(-2.2, 2.762, 0.75, 180), white, C(96, 120, 100))
  chair(m, at2(-2.2, 0, -0.9, 180), C(132, 96, 60)); chair(m, at2(-2.2, 0, 4.0, 14), C(132, 96, 60))
  -- shelf with their few plates, two mugs on hooks, a calendar, the boy's drawing pinned up
  P(m, "Shelf", V(4.4, 0.2, 0.9), at2(-5.1, 5.2, 1.6, 90), C(132, 96, 60), M.Wood)
  for k = 0, 3 do plate(m, at2(-5.38, 5.86, 0.1 + k * 0.9) * A(0, 0, rad(-80)), white, C(96, 120, 100)) end
  mug(m, at2(-5.1, 5.3, 3.25, 90), C(96, 120, 100)); mug(m, at2(-5.05, 5.3, 3.72, 60), C(196, 70, 80))
  local dr = P(m, "Drawing", V(0.06, 1.4, 1.8), at2(5.52, 4.6, -1.2), white, M.SmoothPlastic)
  local dg = gui(dr, Enum.NormalId.Left, 60); frame(dg, 0.5, 0.74, 0.9, 0.2, C(90, 150, 80)); frame(dg, 0.3, 0.5, 0.26, 0.3, C(170, 80, 60)); frame(dg, 0.7, 0.36, 0.05, 0.56, C(30, 30, 34)); frame(dg, 0.7, 0.12, 0.16, 0.12, C(250, 210, 90), 0.5)   -- their house and its lamp
  for k = 0, 1 do P(m, "CoatPeg", V(0.4, 0.15, 0.15), at2(-5.5, 5.6, -3.4 - k * 1.2), brass, M.Metal) end
  P(m, "BigCoat", V(0.4, 3.4, 1.3), at2(-5.36, 3.9, -3.4), C(84, 70, 100), M.Fabric); P(m, "SmallCoat", V(0.4, 2.2, 1.0), at2(-5.36, 4.5, -4.6), C(60, 110, 150), M.Fabric)
  P(m, "SchoolBag", V(1.1, 1.2, 0.5), at2(-4.9, 0.6, -2.2, 14), C(120, 84, 50), M.Fabric)
  P(m, "Rug", V(3.4, 0.05, 2.2), at2(2.4, 0.06, zf + 3.4), C(150, 60, 50), M.Fabric)
  pendant(m, at2(0, cy - fy - 0.05, 0.4), 1.1, 16, C(84, 110, 96), 1.0)
  local nl = ball(m, "WindowFill", 0.2, at2(2.8, 5.6, zf + 2.6), C(255, 200, 140), M.SmoothPlastic); nl.Transparency = 1; nl.CanCollide = false; light(nl, C(255, 196, 130), 0.5, 10).Name = "CounterLight"
end
-- ================= DINING ROOM (number 5) =================
do
  local b = B("H5_Family")
  local fy, cy = 1.4, 9.15
  local m, zf, zb = room(b, "Dining5", fy, cy, -2.6, 9.14, C(150, 60, 56), C(84, 56, 40), { { 0.6, 6.6, 3.4, 8.4 } })
  local function at2(lx, ly, lz, yaw) return b.cf * CF(lx, fy + ly, lz) * A(0, rad(yaw or 0), 0) end
  P(m, "Carpet", V(9.6, 0.06, 9), at2(3.4, 0.03, -1.4), C(70, 90, 110), M.Fabric); P(m, "CarpetEdge", V(10.2, 0.05, 9.6), at2(3.4, 0.025, -1.4), C(196, 170, 110), M.Fabric)
  local tb = G("Table", m)
  P(tb, "Top", V(8.4, 0.3, 3.8), at2(3.6, 2.7, -1.6), C(96, 60, 40), M.Wood); P(tb, "Cloth", V(8.0, 0.05, 3.2), at2(3.6, 2.88, -1.6), C(224, 214, 192), M.Fabric); P(tb, "Runner", V(8.0, 0.012, 1.1), at2(3.6, 2.911, -1.6), C(150, 50, 46), M.Fabric)
  for _, e in { -3.7, 3.7 } do for _, f in { -1.5, 1.5 } do P(tb, "Leg", V(0.4, 2.6, 0.4), at2(3.6 + e, 1.3, -1.6 + f), C(84, 52, 36), M.Wood) end end
  tb:SetAttribute("Top", fy + 2.9)
  -- five places: two with their BACKS TO THE WINDOW, one each end, the youngest in a high chair
  local blue = C(84, 120, 170)
  for i, q in { { 1.8, -4.4, 180 }, { 5.4, -4.4, 180 }, { -1.4, -1.6, -90 }, { 8.4, -1.6, 90 }, { 3.6, 1.2, 0 } } do
    local c = at2(q[1], 0, q[2], q[3]); chair(m, c, C(84, 52, 36), i < 5 and C(110, 40, 44) or nil)
    if i < 5 then setting(tb, at2(q[1] + (q[3] == -90 and 1.6 or q[3] == 90 and -1.6 or 0), 2.906, q[2] + (q[3] == 180 and 1.6 or q[3] == 0 and -1.6 or 0), q[3]), white, blue) end
  end
  -- the youngest: a high chair tray, a bib, a small bowl and spoon
  P(m, "HighChairTray", V(1.6, 0.15, 1.0), at2(3.6, 2.9, 0.4), C(120, 84, 56), M.Wood); P(m, "Bib", V(0.7, 0.06, 0.5), at2(3.25, 3.0, 0.5, 12), C(160, 190, 230), M.Fabric)
  rcyl(m, "BabyBowl", 0.5, 0.2, at2(3.85, 2.975, 0.38), blue, M.SmoothPlastic, 0.04); P(m, "BabySpoon", V(0.07, 0.03, 0.4), at2(3.85, 3.19, 0.3, 30) * A(rad(20), 0, 0), C(190, 194, 200), M.Metal)
  -- down the middle, from Dad's end: the roast he carves, a candle, the soup, a candle; the bread by Mum, the milk by the baby
  local ty = 2.917
  roast(tb, at2(1.62, ty, -1.6, 90)); P(tb, "CarvingKnife", V(0.08, 0.03, 0.9), at2(0.95, ty + 0.015, -0.72, 70), C(196, 200, 206), M.Metal); P(tb, "CarvingFork", V(0.06, 0.03, 0.7), at2(0.95, ty + 0.015, -2.5, 110), C(196, 200, 206), M.Metal)
  candle(tb, at2(2.72, ty, -1.6)); tureen(tb, at2(3.9, ty, -1.6)); candle(tb, at2(5.12, ty, -1.6))
  basket(tb, at2(5.78, ty, -0.58), 1.2); jug(tb, at2(3.3, ty, -2.95, 200), C(228, 222, 206), blue)   -- on the window side: on the room side it stood in front of every lens
  -- the dresser on the back wall with the good plates, the fire in the side wall, family pictures
  local dz = zb - 0.9
  P(m, "DresserBase", V(6, 3, 1.6), at2(3.6, 1.5, dz), C(84, 52, 36), M.Wood); P(m, "DresserTop", V(6, 3.6, 0.8), at2(3.6, 5.0, dz + 0.4), C(84, 52, 36), M.Wood)
  for k = 0, 4 do plate(m, at2(1.4 + k * 1.1, 4.2 + (k % 2) * 1.4, dz - 0.05) * A(rad(-84), 0, 0), (k % 2 == 0) and C(226, 230, 240) or C(150, 176, 214), blue) end
  -- the hearth: a brick surround with a real opening, logs and a particle fire (it was a flat neon panel)
  local hb = C(110, 100, 96)
  for _, e in { -1, 1 } do P(m, "HearthJamb", V(0.9, 2.6, 0.9), at2(8.7, 1.3, 3.4 + e * 1.75), hb, M.Brick) end
  P(m, "HearthLintel", V(0.9, 1.4, 4.4), at2(8.7, 3.3, 3.4), hb, M.Brick); P(m, "HearthBack", V(0.14, 2.6, 2.6), at2(9.05, 1.3, 3.4), C(26, 22, 22), M.Brick)
  P(m, "HearthStone", V(1.7, 0.16, 3.6), at2(8.1, 0.08, 3.4), C(96, 92, 88), M.Slate); P(m, "Mantel", V(1.3, 0.3, 5), at2(8.6, 4.2, 3.4), C(84, 52, 36), M.Wood)
  for k = -1, 1 do P(m, "Log", V(1.7, 0.34, 0.34), at2(8.65, 0.3 + (k == 0 and 0.28 or 0), 3.4 + k * 0.22, 90 + k * 14), C(70, 46, 30), M.Wood, Enum.PartType.Cylinder) end
  local fa = fire(m, at2(8.62, 0.5, 3.4), 0.5, 1.2); light(fa, C(255, 130, 60), 0.9, 12).Name = "FireGlow"
  P(m, "MantelClock", V(0.6, 1.2, 1.0), at2(8.6, 4.95, 3.4), C(60, 40, 30), M.Wood)
  for k = 0, 2 do local pc = P(m, "Picture", V(0.08, 1.4 + (k % 2) * 0.4, 1.2), at2(-2.5, 5 + (k % 2) * 0.5, -3.4 + k * 2.6), C(60, 40, 30), M.Wood)
    local pg = gui(pc, Enum.NormalId.Right, 50); frame(pg, 0.5, 0.5, 0.8, 0.8, C(214, 200, 170)); frame(pg, 0.5, 0.42, 0.26, 0.3, C(120, 90, 80), 0.5); frame(pg, 0.5, 0.74, 0.44, 0.3, ({ C(60, 80, 110), C(110, 60, 60), C(70, 100, 80) })[k + 1]) end
  P(m, "ToyTrain", V(0.6, 0.6, 1.6), at2(7.4, 0.36, -4.6, 30), C(196, 70, 60), M.Wood)
  for _, e in { -1, 1 } do local cu = P(m, "Curtain", V(1.3, 5.6, 0.15), at2(3.6 + e * 3.5, 4.7, zf + 0.25), C(110, 40, 44), M.Fabric) end
  P(m, "CurtainPole", V(8.4, 0.2, 0.2), at2(3.6, 7.6, zf + 0.3), brass, M.Metal)
  pendant(m, at2(3.6, cy - fy - 0.05, -1.6), 1.4, 20, C(150, 60, 50), 1.5)
  -- the hall beyond the partition: stairs foot, coats for five
  for k = 0, 4 do P(m, "HallCoat", V(0.9, 2.2 + (k % 3) * 0.6, 0.35), b.cf * CF(-9.2 + k * 0.02, fy + 4.4 - (k % 3) * 0.3, -3 + k * 1.1), ({ C(84, 70, 100), C(60, 110, 150), C(150, 60, 50), C(230, 190, 90), C(84, 110, 96) })[k + 1], M.Fabric) end
  local hl = ball(m, "HallLamp", 0.5, b.cf * CF(-6, fy + 6.6, 0), C(255, 214, 150), M.Neon); hl.CastShadow = false; light(hl, C(255, 196, 130), 0.7, 12).Name = "HallLight"
end
return "interiors: " .. #I:GetDescendants() .. " instances"
