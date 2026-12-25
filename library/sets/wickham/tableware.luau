-- Wickham tableware and furniture kit, shared by the rooms: run_wick.py props+tableware+interiors, props+tableware+hall.
-- (Moved out of interiors.luau 2026-12-25, when the hall turned out to have the same plain cylinders.)
local white = C(236, 232, 222)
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
local CRUST, CRUMB = C(172, 114, 60), C(242, 226, 188)
local function loaf(p, c)   -- a round crusty loaf on c, three slashes across the top
  ell(p, "Loaf", V(1.5, 0.76, 1.0), c * CF(0, 0.37, 0), CRUST)
  for k = -1, 1 do P(p, "LoafSlash", V(0.06, 0.03, 0.46), c * CF(k * 0.33, 0.735 - math.abs(k) * 0.035, 0) * A(0, rad(30), 0), C(230, 196, 140), M.SmoothPlastic) end
end
local function slice(p, c, name)   -- a slice of bread lying flat on c: round top, flat bottom (toward c's +z). A plain disc read as a cheese.
  name = name or "Slice"
  cyl(p, name .. "Crust", 0.74, 0.1, c * CF(0, 0.05, -0.1), CRUST, M.SmoothPlastic); P(p, name .. "Crust", V(0.74, 0.1, 0.42), c * CF(0, 0.05, 0.11), CRUST, M.SmoothPlastic)
  P(p, name .. "Crumb", V(0.66, 0.11, 0.4), c * CF(0, 0.055, 0.09), CRUMB, M.SmoothPlastic)
  return cyl(p, name, 0.66, 0.11, c * CF(0, 0.055, -0.1), CRUMB, M.SmoothPlastic)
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
  P(p, "Ladle", V(1.15, 0.07, 0.07), c * CF(0.52, 1.14, 0.1) * A(0, rad(-12), rad(18)), C(190, 194, 200), M.Metal)   -- lies low over the rim along the table: standing up it crossed the children's faces from every lens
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
-- ---------- fine dressing (2026-12-25 look round) ----------
-- The rebuilt rooms still measured too plain and too orange against Old Souls (kitchen: sharpness 0.70x, detail 0.77x,
-- 10 small lights a still against 40-70). These add what such rooms have: checks, tiles, lettering, a clock face.
local function gingham(part, face, col, n, m)   -- a woven check: translucent bands of col both ways over a cream ground
  local g = gui(part, face, 80); frame(g, 0.5, 0.5, 1, 1, C(240, 236, 226))
  for i = 0, n - 1, 2 do frame(g, (i + 0.5) / n, 0.5, 1 / n, 1, col).BackgroundTransparency = 0.45 end
  for j = 0, m - 1, 2 do frame(g, 0.5, (j + 0.5) / m, 1, 1 / m, col).BackgroundTransparency = 0.45 end
  return g
end
local function tiles(p, cf, w, h, s, col, grout)   -- a tiled panel flat on a wall: cf at its centre, s = tile size
  P(p, "Tiles", V(w, h, 0.05), cf, col, M.SmoothPlastic)
  for i = 1, math.floor(w / s + 0.5) - 1 do P(p, "Grout", V(0.035, h, 0.056), cf * CF(-w / 2 + i * s, 0, 0), grout, M.SmoothPlastic) end
  for j = 1, math.floor(h / s + 0.5) - 1 do P(p, "Grout", V(w, 0.035, 0.056), cf * CF(0, -h / 2 + j * s, 0), grout, M.SmoothPlastic) end
end
local function canister(p, c, col, word)   -- an enamel tin on c with a lid, a knob and its name lettered on the front (c's -z)
  rcyl(p, "Tin", 0.62, 0.78, c, col, M.Metal, 0.04); rcyl(p, "TinLid", 0.66, 0.12, c * CF(0, 0.78, 0), C(226, 220, 204), M.Metal, 0.03); ball(p, "TinKnob", 0.14, c * CF(0, 0.95, 0), brass, M.Metal)
  local pl = P(p, "TinLabel", V(0.5, 0.26, 0.03), c * CF(0, 0.42, -0.305), col, M.SmoothPlastic)
  label(gui(pl, Enum.NormalId.Front, 160), word, 0.5, 0.5, 0.96, 0.92, C(244, 240, 228), Enum.Font.GothamBold)
end
local function hangpan(p, c, d, col)   -- a pan on a hook: c at the hook, the wall behind c's +z
  P(p, "Hook", V(0.06, 0.16, 0.12), c * CF(0, -0.04, -0.06), brass, M.Metal)
  local f = c * CF(0, -0.6 - d / 2, -0.1) * A(rad(90), 0, 0)
  cyl(p, "HangPan", d, 0.1, f, col, M.Metal); cyl(p, "HangPanIn", d * 0.84, 0.11, f, col:Lerp(C(40, 30, 26), 0.4), M.Metal)
  P(p, "HangPanHandle", V(0.12, 0.62, 0.06), c * CF(0, -0.3, -0.1), C(40, 36, 36), M.Metal)
end
local function clockface(p, c, d, hour, minute)   -- a round clock face: c at its centre, the dial toward c's -z
  local f = c * A(rad(90), 0, 0); local ink = C(30, 26, 26)
  cyl(p, "ClockRim", d, 0.1, f, brass, M.Metal); cyl(p, "ClockFace", d * 0.86, 0.11, f, C(238, 232, 214), M.SmoothPlastic)
  for k = 0, 11 do local a = rad(k * 30); P(p, "ClockTick", V(0.03, (k % 3 == 0) and d * 0.14 or d * 0.08, 0.02), c * CF(math.sin(a) * d * 0.34, math.cos(a) * d * 0.34, -0.06) * A(0, 0, -a), ink, M.SmoothPlastic) end
  local am, ah = rad(minute * 6), rad((hour % 12) * 30 + minute * 0.5)
  P(p, "MinuteHand", V(0.03, d * 0.32, 0.02), c * A(0, 0, -am) * CF(0, d * 0.14, -0.065), ink, M.SmoothPlastic)
  P(p, "HourHand", V(0.045, d * 0.22, 0.02), c * A(0, 0, -ah) * CF(0, d * 0.09, -0.07), ink, M.SmoothPlastic)
  ball(p, "ClockBoss", 0.06, c * CF(0, 0, -0.07), brass, M.Metal)
end
-- THE TIN LUNCHBOX (the boy's): lies flat on c, hinge along c's -z edge, handle and clasps on +z. Black tin with white
-- lines like the catalog one zaiyh saw on the kit stand, but this one OPENS: Lid is a Model pivoted on the hinge, so a
-- shot turns it with  Lid:PivotTo(box:GetAttribute hinge frame * CFrame.Angles(-angle, 0, 0)).  open = degrees (0 shut).
local function lunchbox(p, c, open)
  local m = G("Lunchbox", p); local tin, line, chrome = C(26, 26, 30), C(232, 230, 222), C(196, 200, 206)
  local Wd, D, T, L = 1.5, 1.12, 0.34, 0.2
  local tray = P(m, "Tray", V(Wd, 0.05, D), c * CF(0, 0.025, 0), tin, M.Metal); m.PrimaryPart = tray
  P(m, "TrayLining", V(Wd - 0.1, 0.012, D - 0.1), c * CF(0, 0.056, 0), C(112, 114, 122), M.Metal)
  gingham(P(m, "Napkin", V(Wd - 0.2, 0.02, D - 0.2), c * CF(0, 0.072, 0), C(232, 226, 210), M.Fabric), Enum.NormalId.Top, C(60, 96, 150), 13, 9)   -- a checked napkin: the open box read as a black hole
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
-- ---------- soft things: coats, a satchel, a crocheted blanket ----------
local function xcyl(p, name, d, l, cf, col, mat) return P(p, name, V(l, d, d), cf, col, mat, Enum.PartType.Cylinder) end   -- a cylinder lying along cf's x
local function coat(p, c, w, h, col)   -- a coat on a peg: c at the peg, the wall behind c's +z, its front toward c's -z
  local dark = col:Lerp(C(20, 18, 24), 0.45)
  P(p, "Peg", V(0.14, 0.14, 0.4), c * CF(0, 0.02, -0.16), brass, M.Metal)
  P(p, "CoatBody", V(w, h * 0.6, 0.34), c * CF(0, -h * 0.34, -0.2), col, M.Fabric); P(p, "CoatSkirt", V(w * 1.14, h * 0.42, 0.42), c * CF(0, -h * 0.79, -0.22), col, M.Fabric)
  for _, e in { -1, 1 } do
    P(p, "CoatShoulder", V(w * 0.44, 0.26, 0.36), c * CF(e * w * 0.4, -h * 0.07, -0.2) * A(0, 0, rad(-e * 22)), col, M.Fabric)
    P(p, "CoatSleeve", V(w * 0.27, h * 0.62, 0.3), c * CF(e * w * 0.62, -h * 0.4, -0.22) * A(0, 0, rad(e * 5)), col:Lerp(dark, 0.18), M.Fabric)
    P(p, "CoatCuff", V(w * 0.3, 0.14, 0.33), c * CF(e * w * 0.645, -h * 0.68, -0.22) * A(0, 0, rad(e * 5)), dark, M.Fabric)
    P(p, "CoatLapel", V(w * 0.13, h * 0.26, 0.05), c * CF(e * w * 0.11, -h * 0.17, -0.385) * A(0, 0, rad(-e * 16)), dark, M.Fabric)
    P(p, "CoatPocket", V(w * 0.3, 0.09, 0.05), c * CF(e * w * 0.32, -h * 0.68, -0.435), dark, M.Fabric)
  end
  P(p, "CoatCollar", V(w * 0.52, 0.2, 0.4), c * CF(0, -0.05, -0.2), dark, M.Fabric); P(p, "CoatOpening", V(0.03, h * 0.94, 0.03), c * CF(0, -h * 0.52, -0.425), dark, M.Fabric)
  for k = 0, 2 do ball(p, "CoatButton", 0.09, c * CF(w * 0.1, -h * (0.34 + k * 0.13), -0.385), brass, M.Metal) end
end
local function satchel(p, c, col)   -- a leather school satchel standing on c, its flap toward c's -z
  local dark = col:Lerp(C(30, 20, 14), 0.35)
  P(p, "SatchelBody", V(1.2, 0.95, 0.42), c * CF(0, 0.48, 0), col, M.Leather); P(p, "SatchelFlap", V(1.26, 0.6, 0.06), c * CF(0, 0.7, -0.24), dark, M.Leather); P(p, "SatchelTop", V(1.26, 0.06, 0.5), c * CF(0, 0.98, -0.02), dark, M.Leather)
  for _, e in { -0.36, 0.36 } do P(p, "SatchelStrap", V(0.12, 0.76, 0.04), c * CF(e, 0.58, -0.285), col, M.Leather); P(p, "SatchelBuckle", V(0.18, 0.14, 0.05), c * CF(e, 0.34, -0.3), brass, M.Metal) end
  P(p, "SatchelHandle", V(0.5, 0.08, 0.1), c * CF(0, 1.16, 0), dark, M.Leather); for _, e in { -0.22, 0.22 } do P(p, "SatchelHandle", V(0.08, 0.16, 0.1), c * CF(e, 1.08, 0), dark, M.Leather) end
end
local GRANNY = { C(176, 62, 58), C(222, 178, 84), C(84, 122, 108), C(92, 104, 150), C(196, 122, 90) }
local function crochet(part, face, nx, ny, seed)   -- granny squares: a dark border, two rings of colour, a pale heart
  local g = gui(part, face, 60); frame(g, 0.5, 0.5, 1, 1, C(44, 38, 50))
  for i = 0, nx - 1 do for j = 0, ny - 1 do local x, y = (i + 0.5) / nx, (j + 0.5) / ny; local a, b = GRANNY[(i * 2 + j * 3 + (seed or 0)) % 5 + 1], GRANNY[(i + j * 2 + 2 + (seed or 0)) % 5 + 1]
    frame(g, x, y, 0.86 / nx, 0.86 / ny, a, 0.14); frame(g, x, y, 0.52 / nx, 0.52 / ny, C(232, 224, 204), 0.2); frame(g, x, y, 0.34 / nx, 0.34 / ny, b, 0.3) end end
  return g
end
local function fringe(p, c, w)   -- a row of tassels hanging from c, along c's x
  for i = 0, math.floor(w / 0.16) do P(p, "Fringe", V(0.05, 0.2, 0.05), c * CF(-w / 2 + 0.05 + i * 0.16, -0.1, 0), C(222, 212, 190), M.Fabric) end
end
local function oilcan(p, c, col)   -- a spouted lamp-oil can on c, spout toward c's +x, lettered toward c's -z
  rcyl(p, "OilCan", 0.78, 0.84, c, col, M.Metal, 0.05); cyl(p, "OilCone", 0.58, 0.14, c * CF(0, 0.9, 0), col, M.Metal); cyl(p, "OilCone", 0.36, 0.12, c * CF(0, 1.02, 0), col, M.Metal)
  P(p, "OilSpout", V(0.09, 0.62, 0.09), c * CF(0.24, 1.2, 0) * A(0, 0, rad(-44)), brass, M.Metal); cyl(p, "OilCap", 0.2, 0.12, c * CF(0, 1.13, 0), brass, M.Metal)
  local pl = P(p, "OilLabel", V(0.5, 0.3, 0.03), c * CF(0, 0.44, -0.385), C(226, 214, 184), M.SmoothPlastic); label(gui(pl, Enum.NormalId.Front, 140), "LAMP OIL", 0.5, 0.5, 0.9, 0.8, C(120, 34, 30), Enum.Font.GothamBold)
end
local function skin(part, face, id, tr)   -- a drawn texture on one face
  local d = Instance.new("Decal"); d.Face = face; d.Texture = id; d.Transparency = tr or 0; d.Parent = part; return d
end
-- ---------- the story's own props: real models made with Studio's mesh tool (projects/streetlight/studio/gen_props.py; mesh
-- and texture ids in gen_props.json, collected into ServerStorage.SL_Gen by gen_seat.luau). Front = the frame's -Z. ----------
local function gen(p, name, cf, k, tint)   -- a copy named `name`, its box centred on cf, scaled k, its painted colours multiplied by tint
  local src = game.ServerStorage:FindFirstChild("SL_Gen"); src = src and src:FindFirstChild(name)
  assert(src, "ServerStorage.SL_Gen." .. name .. " is missing: run projects/streetlight/studio/gen_props.py, then gen_seat.luau")
  local m = src:Clone(); m:SetAttribute("Prompt", nil); if k then m:ScaleTo(k) end; m:PivotTo(cf); m.Parent = p
  local mp = {}; for _, d in m:GetDescendants() do if d:IsA("MeshPart") then mp[#mp + 1] = d end end   -- the tool nests every mesh in a Model of its own name: flatten
  for _, d in mp do d.Parent = m end; for _, d in m:GetChildren() do if d:IsA("Model") then d:Destroy() end end
  for _, d in m:GetDescendants() do if d:IsA("MeshPart") then
    if tint then local o = d:FindFirstChildOfClass("SurfaceAppearance"); if o then o:Destroy() end
      local sa = Instance.new("SurfaceAppearance"); sa.ColorMap = d.TextureID; sa.Color = tint; sa.Parent = d end end end
  return m
end
local WEB_TEX = "rbxassetid://111655540175292"   -- projects/streetlight/studio/cobweb.py
local function dustShell(m, grow)   -- a see-through film of dust over every mesh of m (named Dust, so a shot can fade or shake it off)
  local out = {}
  for _, d in m:GetDescendants() do if d:IsA("MeshPart") then out[#out + 1] = d end end
  for _, d in out do local c = d:Clone(); c.Name = "Dust"; c:ClearAllChildren(); c.Size = d.Size + V(1, 1, 1) * (grow or 0.02); c.CFrame = d.CFrame; c.CastShadow = false
    c.TextureID = ""; c.Color = C(150, 144, 132); c.Material = M.Sand; c.Transparency = 0.48; c.Parent = d end   -- plain grey film: a drawn dust texture was cut hard at its alpha and read as peeling paint
end
local function web(p, name, cf, w, h, tr)   -- a corner cobweb on a clear pane; its hub is the pane's bottom right as seen from cf's -Z: turn cf to put the hub in another corner
  local q = P(p, name, V(w, h, 0.01), cf, C(255, 255, 255), M.SmoothPlastic); q.Transparency = 1; q.CastShadow = false; q.CanQuery = false; q.CanCollide = false
  skin(q, Enum.NormalId.Front, WEB_TEX, tr); return q
end
local function mound(p, c, w, d, h) return ell(p, "DustMound", V(w, h, d), c, C(176, 170, 156)) end   -- dust lying on a ledge: a low soft heap, not a slab
local function tinbox(p, c, k)   -- the boy's tin lunchbox, standing open on c, its front (handle) toward c's +z, a checked napkin inside.  A shot shuts it with
  -- Lid.CFrame = Hinge * Angles(rad(deg), 0, 0) * LidRest  (0 = open as built, ShutDeg = shut)
  k = k or 1.1; local m = gen(p, "Lunchbox", c * CF(0, 0.65 * k, 0) * A(0, math.pi, 0), k); m.box.Name = "Box"; m.lid.Name = "Lid"; m.handle.Name = "Handle"
  local f = m:GetPivot(); m.PrimaryPart = m.Box   -- f first: once there is a PrimaryPart the pivot is the tray's, not the box's
  local hinge = f * CF(0, -0.12 * k, 0.34 * k)
  m:SetAttribute("Hinge", hinge); m:SetAttribute("LidRest", hinge:ToObjectSpace(m.Lid.CFrame)); m:SetAttribute("ShutDeg", -100)
  gingham(P(m, "Napkin", V(1.12 * k, 0.03, 0.6 * k), f * CF(0, -0.25 * k, -0.06 * k), C(232, 226, 210), M.Fabric), Enum.NormalId.Top, C(60, 96, 150), 13, 7)
  return m
end
