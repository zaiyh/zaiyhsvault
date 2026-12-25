-- Wickham common kit (Streetlight, 2026-12-24): shared by every stage file; run through run_wick.py.
-- Plan coordinates everywhere: x east, z north (projects/streetlight/town-plan.md). Roblox X = -x.
-- Everything is seated on the terrain by raycast (run terrain.luau first, in its own call).
local O = Vector3.new(52000, 0, 0)
local root = workspace:FindFirstChild("Wickham")
if not root then root = Instance.new("Model"); root.Name = "Wickham"; root.Parent = workspace end
-- @helpers
local A = CFrame.Angles
local F = Enum.Font.GothamBold
local function reset(name) local o = root:FindFirstChild(name); if o then o:Destroy() end; return G(name) end
local function W(x, z, y) return O + V(-x, y or 0, z) end
local _rp = RaycastParams.new(); _rp.FilterType = Enum.RaycastFilterType.Include; _rp.FilterDescendantsInstances = { workspace.Terrain }
local function gy(x, z)
  local r = workspace:Raycast(W(x, z, 600), V(0, -900, 0), _rp)
  return r and r.Position.Y or 0, r and r.Material
end
-- a frame standing on the ground at plan (x, z), its FRONT (-Z) turned toward plan point (fx, fz)
local function base(x, z, fx, fz, y)
  local p = W(x, z, y or gy(x, z))
  return CFrame.lookAt(p, W(fx, fz, p.Y))
end
local function wedge(parent, name, size, cf, col, mat)
  local w = Instance.new("WedgePart"); w.Name = name; w.Size = size; w.CFrame = cf; w.Color = col; w.Material = mat or M.Slate
  w.Anchored = true; w.TopSurface = Enum.SurfaceType.Smooth; w.BottomSurface = Enum.SurfaceType.Smooth; w.Parent = parent
  return w
end
local stone, stoneDark, slate, iron = C(150, 144, 132), C(96, 92, 88), C(52, 56, 66), C(30, 30, 34)
local cream, woodDark, wood, warmPane, dimPane = C(214, 204, 182), C(58, 40, 28), C(132, 96, 62), C(214, 132, 52), C(150, 104, 58)
local brass = C(196, 158, 80)

-- ===== a streetlight: Model "Lamp_<n>" under root.Lamps, parts Glow (neon + PointLight "Light"), Pool (SpotLight
-- "Light"), Moths. dead = true builds it already out (dark glass, no lights, no moths). =====
local function lamp(n, x, z, dead)
  local lamps = root:FindFirstChild("Lamps") or G("Lamps")
  local old = lamps:FindFirstChild("Lamp_" .. n); if old then old:Destroy() end
  local m = G("Lamp_" .. n, lamps)
  local b = CF(W(x, z, gy(x, z) - 0.15))
  cyl(m, "Base", 1.5, 0.5, b * CF(0, 0.25, 0), iron, M.Metal)
  cyl(m, "Foot", 1.0, 1.6, b * CF(0, 1.3, 0), iron, M.Metal)
  cyl(m, "Ring", 0.9, 0.3, b * CF(0, 2.3, 0), C(60, 56, 50), M.Metal)
  cyl(m, "Shaft", 0.42, 9.4, b * CF(0, 7.0, 0), iron, M.Metal)
  cyl(m, "Collar", 0.8, 0.35, b * CF(0, 10.2, 0), C(60, 56, 50), M.Metal)
  P(m, "LadderBar", V(0.25, 0.25, 3.0), b * CF(0, 10.6, 0), iron, M.Metal)        -- the lamplighter's ladder rests here
  for _, e in { -1.5, 1.5 } do ball(m, "BarKnob", 0.45, b * CF(0, 10.6, e), iron, M.Metal) end
  cyl(m, "Neck", 0.3, 1.2, b * CF(0, 11.4, 0), iron, M.Metal)
  P(m, "Tray", V(1.7, 0.2, 1.7), b * CF(0, 12.05, 0), iron, M.Metal)
  for _, dx in { -0.78, 0.78 } do for _, dz in { -0.78, 0.78 } do
    P(m, "Cage", V(0.14, 2.0, 0.14), b * CF(dx, 13.1, dz) * A(0, 0, rad(-dx * 9)), iron, M.Metal)
  end end
  for k = 0, 3 do
    local g = P(m, "Glass", V(1.5, 1.9, 0.06), b * A(0, rad(k * 90), 0) * CF(0, 13.1, 0.82), C(255, 232, 190), M.Glass)
    g.Transparency = 0.55; g.CastShadow = false
  end
  P(m, "Cap", V(2.2, 0.25, 2.2), b * CF(0, 14.2, 0), iron, M.Metal)
  P(m, "Cap2", V(1.5, 0.4, 1.5), b * CF(0, 14.5, 0), iron, M.Metal)
  P(m, "Cap3", V(0.8, 0.4, 0.8), b * CF(0, 14.9, 0), iron, M.Metal)
  ball(m, "Finial", 0.45, b * CF(0, 15.3, 0), C(60, 56, 50), M.Metal)
  local glow = ball(m, "Glow", 0.95, b * CF(0, 13.0, 0), C(255, 196, 110), M.Neon); glow.CastShadow = false
  local pl = light(glow, C(255, 190, 112), 1.3, 30, true); pl.Name = "Light"
  local pool = P(m, "Pool", V(0.3, 0.3, 0.3), b * CF(0, 11.8, 0), iron); pool.Transparency = 1; pool.CastShadow = false; pool.CanQuery = false
  local sp = Instance.new("SpotLight"); sp.Name = "Light"; sp.Face = Enum.NormalId.Bottom; sp.Angle = 124; sp.Range = 32
  sp.Brightness = 2.45; sp.Color = C(255, 184, 104); sp.Shadows = true; sp.Parent = pool   -- 2026-12-24: the place had these at 1.8 / 3.4 (an older build); at that strength the lit walls and cobbles sat as bright as the lamp glass and no grade passed contrast (0.28 against Old Souls' 0.21-0.26). 1.3 / 2.45 is what Studio holds now (out/streetlight/q23.luau scaled all 50 lights by 0.72)
  local mo = emitter(m, "Moths", b * CF(0, 13.2, 0), V(1.6, 1.6, 1.6))
  local e = Instance.new("ParticleEmitter"); e.Name = "Moth"; e.Texture = "rbxasset://textures/particles/sparkles_main.dds"
  e.Rate = 5; e.Lifetime = NumberRange.new(1.4, 2.6); e.Speed = NumberRange.new(0.8, 2.2); e.SpreadAngle = Vector2.new(180, 180)
  e.Size = NS(0.16, 0.2, 0.12); e.Transparency = NS(0.3, 0.1, 1); e.Color = ColorSequence.new(C(250, 236, 200))
  e.Acceleration = V(0, 0.3, 0); e.Drag = 1.2; e.RotSpeed = NumberRange.new(-200, 200); e.LightEmission = 0.6; e.Parent = mo
  m:SetAttribute("House", n)
  for _, d in m:GetChildren() do   -- the lantern itself must read lit or dead from far off (brief 7), and its own tray must not shadow its pool
    if d.Name == "Tray" or d.Name == "Cage" or d.Name == "Cap" then d.CastShadow = false end
    if d.Name == "Glass" then d.Material = dead and M.Glass or M.Neon; d.Color = dead and C(30, 34, 44) or C(255, 204, 132); d.Transparency = dead and 0.2 or 0.35 end
  end
  if dead then
    m.Glow.Material = M.Glass; m.Glow.Color = C(30, 30, 34); m.Glow.Light.Enabled = false; m.Pool.Light.Enabled = false; m.Moths.Moth.Enabled = false
    for _, g in m:GetChildren() do if g.Name == "Glass" then g.Color = C(60, 64, 70) end end
    m:SetAttribute("Dead", true)
  end
  return m
end

-- ===== a building =====
-- bld(name, x, z, fx, fz, s) -> b. s: w (front width), d, h (eaves), col, mat, roof = { kind = "gable" (ridge along
-- the front) | "front" (gable end faces the street) | "lean", rise, col, over }, plinth, hollow = { holes = {...} }.
-- b.face(f) gives a frame on face "F" "B" "L" "R" (x along the face, y up from the ground, -z outward).
-- Solid buildings are one body part with windows applied; hollow ones are real walls and floors for interiors.
local Blds = root:FindFirstChild("Buildings") or G("Buildings")
local function bobj(m)
  local cf, w, d, h = m:GetPivot(), m:GetAttribute("W"), m:GetAttribute("D"), m:GetAttribute("H")
  local b = { m = m, cf = cf, w = w, d = d, h = h }
  function b.face(f)
    if f == "F" then return cf * CF(0, 0, -d / 2), w end
    if f == "B" then return cf * CF(0, 0, d / 2) * A(0, math.pi, 0), w end
    if f == "L" then return cf * CF(-w / 2, 0, 0) * A(0, math.pi / 2, 0), d end
    return cf * CF(w / 2, 0, 0) * A(0, -math.pi / 2, 0), d
  end
  -- a window: frame, glazing bars, pane (lit 1 warm, 2 dim, 0 dark, 3 clear glass), sill, lintel; o.shut = shutter colour, o.box = flower box
  function b.win(f, lx, ly, ww, hh, lit, o)
    o = o or {}
    local fc = b.face(f) * CF(lx, ly, 0)
    local col = o.frame or cream
    P(m, "Lintel", V(ww + 0.9, 0.6, 0.5), fc * CF(0, hh / 2 + 0.3, -0.15), o.stone or stone, M.Slate)
    P(m, "Sill", V(ww + 0.9, 0.35, 0.9), fc * CF(0, -hh / 2 - 0.18, -0.3), o.stone or stone, M.Slate)
    for _, e in { -1, 1 } do P(m, "FrameV", V(0.28, hh, 0.3), fc * CF(e * (ww / 2 - 0.14), 0, -0.1), col, M.Wood) end
    P(m, "FrameMid", V(0.2, hh, 0.22), fc * CF(0, 0, -0.12), col, M.Wood)
    for _, yy in { -hh / 2 + 0.14, 0, hh / 2 - 0.14 } do local up = yy > 0 and 0.06 or 0; P(m, "FrameH", V(ww, 0.24 + up, 0.24), fc * CF(0, yy + up / 2, -0.12), col, M.Wood) end   -- the top bar runs up into the stone: 0.02 short of it, every window in the town showed a twinkling line
    local pn
    if lit == 3 then pn = P(m, "PaneGlass", V(ww - 0.3, hh - 0.3, 0.08), fc * CF(0, 0, -0.03), C(200, 220, 235), M.Glass); pn.Transparency = 0.82; pn.CastShadow = false
    elseif lit == 1 or lit == 2 then
      pn = litPane(m, V(ww - 0.3, hh - 0.3, 0.1), fc * CF(0, 0, -0.03), lit == 2 and dimPane or (o.pane or warmPane)); pn.Name = "Pane"
      if o.curtain then for _, e in { -1, 1 } do P(m, "Curtain", V(ww * 0.24, hh - 0.2, 0.1), fc * CF(e * (ww / 2 - ww * 0.14), 0, -0.09), o.curtain, M.Fabric) end end
    else pn = P(m, "PaneDark", V(ww - 0.3, hh - 0.3, 0.1), fc * CF(0, 0, -0.03), C(24, 30, 44), M.Glass); pn.Reflectance = 0.15 end
    if o.shut then for _, e in { -1, 1 } do P(m, "Shutter", V(ww * 0.5, hh, 0.16), fc * CF(e * (ww * 0.75 + 0.1), 0, -0.14) * A(0, 0, rad(o.hang and e == 1 and 9 or 0)), o.shut, M.WoodPlanks) end end
    if o.box then
      P(m, "Box", V(ww, 0.6, 0.8), fc * CF(0, -hh / 2 - 0.7, -0.75), woodDark, M.Wood)
      for k = 1, 5 do ball(m, "Bloom", 0.5, fc * CF(-ww / 2 + k * ww / 6, -hh / 2 - 0.25, -0.75), o.box[k % #o.box + 1], M.Fabric) end
    end
    if o.board then for k = -1, 1 do P(m, "Board", V(ww + 0.8, 0.7, 0.15), fc * CF(0, k * hh * 0.3, -0.3) * A(0, 0, rad(k * 7 + 3)), C(110, 90, 66), M.WoodPlanks) end end
    return pn
  end
  function b.door(f, lx, ww, hh, col, o)
    o = o or {}
    local fc = b.face(f) * CF(lx, 0, 0)
    P(m, "DoorHead", V(ww + 1.1, 0.7, 0.6), fc * CF(0, hh + 0.75, -0.2), o.stone or stone, M.Slate)
    for _, e in { -1, 1 } do P(m, "DoorJamb", V(0.45, hh + 0.4, 0.6), fc * CF(e * (ww / 2 + 0.3), hh / 2 + 0.2, -0.2), o.stone or stone, M.Slate) end
    if not o.open then
      local d = P(m, "Door", V(ww, hh, 0.3), fc * CF(0, hh / 2 + 0.4, 0.05), col, M.Wood)
      for _, yy in { 0.3, 0.68 } do for _, e in { -1, 1 } do P(m, "Panel", V(ww * 0.33, hh * 0.3, 0.1), fc * CF(e * ww * 0.23, hh * yy + 0.4, -0.12), col:Lerp(C(0, 0, 0), 0.25), M.Wood) end end
      ball(m, "Knob", 0.34, fc * CF(ww / 2 - 0.5, hh * 0.5 + 0.4, -0.28), brass, M.Metal)
    end
    P(m, "Step", V(ww + 1.4, 0.9, 1.8), fc * CF(0, 0.0, -1.0), o.stone or stone, M.Slate)
    return fc
  end
  function b.chim(lx, lz, hh, pots, col)
    local c = cf * CF(lx, h + hh / 2 + 1, lz)
    P(m, "Chimney", V(2.4, hh, 2.0), c, col or C(92, 60, 50), M.Brick)
    P(m, "ChimCap", V(2.9, 0.4, 2.5), c * CF(0, hh / 2 + 0.2, 0), stoneDark, M.Slate)
    for k = 1, pots or 1 do cyl(m, "Pot", 0.8, 1.2, c * CF((k - (pots or 1) / 2 - 0.5) * 1.0, hh / 2 + 1.0, 0), C(150, 84, 56), M.Slate) end
    return c * CF(0, hh / 2 + 1.8, 0)
  end
  -- a wing or lean-to against a face: its own little building (returns its bobj)
  function b.at(lx, ly, lz) return cf * CF(lx, ly, lz) end
  return b
end
local function roofOn(m, cf, w, d, h, r)
  r = r or {}
  local rise, over, col = r.rise or 6, r.over or 0.9, r.col or slate
  if r.kind == "lean" then     -- one slope, high at the back
    local ang = math.atan2(rise, d)
    P(m, "Roof", V(w + over * 2, 0.5, d / math.cos(ang) + over * 2), cf * CF(0, h + rise / 2 + 0.25, 0) * A(-ang, 0, 0), col, r.mat or M.Slate)
    for _, e in { -1, 1 } do wedge(m, "Gable", V(0.6, rise, d), cf * CF(e * (w / 2 - 0.3), h + rise / 2, 0), r.wall or stone, r.wmat or M.Brick) end
    return
  end
  if r.kind == "front" then cf = cf * A(0, math.pi / 2, 0); w, d = d, w end
  local ang = math.atan2(rise, d / 2)
  local len = (d / 2) / math.cos(ang) + over
  for _, e in { -1, 1 } do
    P(m, "Roof", V(w + over * 2, 0.5, len), cf * CF(0, h + rise / 2 + 0.3, e * (d / 4 + over * 0.42)) * A(e * ang, 0, 0) * CF(0, 0, 0), col, r.mat or M.Slate)
    wedge(m, "Gable", V(0.7, rise, d / 2), cf * CF(e * (w / 2 - 0.35), h + rise / 2, -d / 4), r.wall or stone, r.wmat or M.Brick)
    wedge(m, "Gable", V(0.7, rise, d / 2), cf * CF(e * (w / 2 - 0.35), h + rise / 2, d / 4) * A(0, math.pi, 0), r.wall or stone, r.wmat or M.Brick)
  end
  P(m, "Ridge", V(w + over * 2, 0.5, 0.8), cf * CF(0, h + rise + 0.35, 0), col:Lerp(C(0, 0, 0), 0.25), M.Slate)
end
local function bld(name, x, z, fx, fz, s)
  local old = Blds:FindFirstChild(name); if old then old:Destroy() end
  local m = G(name, Blds)
  local cf = base(x, z, fx, fz, s.y)
  local w, d, h = s.w, s.d, s.h
  local col, mat = s.col, s.mat or M.Brick
  P(m, "Plinth", V(w + 0.7, 5.96, d + 0.7), cf * CF(0, -1.62, 0), s.plinth or stoneDark, M.Slate)     -- runs 4.6 into the ground: sits in the slope
  if s.hollow then
    wall(m, "Front", cf * CF(0, 0, -d / 2 + 0.4), w, h, 0.8, s.hollow.holes or {}, col, mat)
    wall(m, "Back", cf * CF(0, 0, d / 2 - 0.4) * A(0, math.pi, 0), w, h, 0.8, s.hollow.back or {}, col, mat)
    for _, e in { -1, 1 } do P(m, "Side", V(0.8, h, d - 1.6), cf * CF(e * (w / 2 - 0.4), h / 2, 0), col, mat) end   -- between the front and back walls: a side wall through the corner shares its brick face with both and flickers
    P(m, "Floor0", V(w - 1.4, 0.7, d - 1.4), cf * CF(0, 1.05, 0), C(112, 84, 58), M.WoodPlanks)
    if s.hollow.upper then P(m, "Floor1", V(w - 1.4, 0.5, d - 1.4), cf * CF(0, s.hollow.upper, 0), C(96, 72, 50), M.WoodPlanks) end
    P(m, "Ceil", V(w - 1.4, 0.4, d - 1.4), cf * CF(0, h - 0.2, 0), C(96, 72, 50), M.WoodPlanks)
  else
    P(m, "Body", V(w, h, d), cf * CF(0, h / 2, 0), col, mat)
  end
  if s.band then   -- the trim course round the OUTSIDE: four strips. As one slab it was a stone ceiling through every room behind it (it cut the lamplighter's hall in half; found 2026-12-25)
    local bw, bd, bt = w + 0.3, d + 0.3, 0.45
    for _, e in { -1, 1 } do
      P(m, "Band", V(bw, 0.5, bt), cf * CF(0, s.band, e * (bd - bt) / 2), s.bandCol or stone, M.Slate); P(m, "Band", V(bt, 0.5, bd - 2 * bt), cf * CF(e * (bw - bt) / 2, s.band, 0), s.bandCol or stone, M.Slate)
    end
  end
  if s.lower then P(m, "Lower", V(w + 0.25, s.lower[1], d + 0.25), cf * CF(0, s.lower[1] / 2, 0), s.lower[2], s.lower[3] or M.Cobblestone) end
  local r = s.roof or {}; r.wall = r.wall or col; r.wmat = r.wmat or mat
  roofOn(m, cf, w, d, h, r)
  m:PivotTo(m:GetPivot()); m.WorldPivot = cf
  m:SetAttribute("W", w); m:SetAttribute("D", d); m:SetAttribute("H", h)
  return bobj(m)
end
local function B(name) return bobj(Blds[name]) end
