---------------------------------------------------------------- V1: shots s1-s3 (projects/one-more-second/shots.md, plan_yes 2026-12-22), 30 fps
-- Cuts = each row's first word in words.json: s1 0 ("My"), s2 1.95 ("I"), s3 2.90 ("to"), end 3.77 ("Three" = s4).
-- The street, dusk. Marks (set attributes): Mia stops at (-6, 4) in the lane; the car comes down the lane z = 4 from -X
-- (FRAME RIGHT in every shot: every lens looks toward -X/+Z from the +X or road side); Eli comes off the pavement on the
-- line EliPavement -> EliGrab. Time is stretched from s2 on ("I had one second"): the car creeps, Eli hangs in his leap.
local FPS = 30
local CUTS = { 0, 1.95, 2.90, 3.77 }
local END = CUTS[#CUTS]
local O = V(48000, 0, 0)
local SET = workspace.SetMapleRow
local ROAD = 0.36
local P = workspace:FindFirstChild("ShotProps") or Instance.new("Folder"); P.Name = "ShotProps"; P.Parent = workspace
local function clamp(x) return math.clamp(x, 0, 1) end
local function ease(x) x = clamp(x); return x * x * (3 - 2 * x) end
local function lerp(a, b, k) return a + (b - a) * k end
local function park(m) m:PivotTo(CFrame.new(0, -900, 0)) end
local AFTER = {}   -- run after the rigs are solved: held props go on the solved hands
local function after(f) AFTER[#AFTER + 1] = f end

-- faces: a missing key puts the drawn face back
local function face(r, who, emo)
  local a = r:FindFirstChild(FACEACC[who] or ""); local h = a and a:FindFirstChild("Handle")
  if not (h and h:IsA("MeshPart")) then return end
  local base = h:GetAttribute("Tex0"); if not base then base = h.TextureID; h:SetAttribute("Tex0", base) end
  h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base
end
local function pose(r, Pz, walking) Act.apply(r, Pz, walking) end   -- R6Actions channels: RA/LA = { up, out }, BF, BT, HU, HT, HOP

---------------------------------------------------------------- shot props (ShotProps: the lens may touch them). Bump OMS_V when they change.
local OMS_V = 13
local BAG_S, DEV_S = 0.7, 0.65   -- the kit's bag and device are built big for their close-ups; scaled to the kids here
local function relStore(model)   -- each moving part's pivot in the prop's own frame, taken once at rest
  local pv = model:GetPivot()
  for _, c in model:GetChildren() do if c:IsA("Model") then c:SetAttribute("Rel", pv:ToObjectSpace(c:GetPivot())) end end
end
local function ensureProps()
  if P:GetAttribute("OMS_V") == OMS_V then return end
  for _, n in { "Car", "Device", "Bag", "Ball", "Flash" } do local x = P:FindFirstChild(n); if x then x:Destroy() end end
  local car = workspace.OMS_Props.OMS_Car:Clone(); car.Name = "Car"; relStore(car)
  local pv = car:GetPivot()
  local lamps = Instance.new("Model"); lamps.Name = "Lamps"
  for _, sx in { -2.66, 2.66 } do
    local l = Instance.new("Part"); l.Name = "Lamp"; l.Shape = Enum.PartType.Cylinder; l.Size = V(0.12, 0.62, 0.62); l.Material = Enum.Material.Neon
    l.Color = Color3.fromRGB(255, 246, 220); l.Anchored = true; l.CanCollide = false; l.CanQuery = false; l.CastShadow = false
    l.CFrame = pv * CFrame.new(sx, 2.06, -7.56) * CFrame.Angles(0, rad(90), 0); l.Parent = lamps
    local e = Instance.new("Part"); e.Name = "Emit"; e.Size = V(0.2, 0.2, 0.2); e.Transparency = 1; e.Anchored = true; e.CanCollide = false; e.CanQuery = false
    e.CFrame = pv * CFrame.new(sx, 2.06, -7.8); e.Parent = lamps
    local bb = Instance.new("BillboardGui"); bb.Name = "Glow"; bb.Size = UDim2.fromScale(2.4, 2.4); bb.LightInfluence = 0; bb.Brightness = 1.6; bb.Parent = e
    for k = 0, 47 do   -- 48 thin discs, 3.5% each: at 16 layers (6% steps) the graded picture showed rings
      local f = Instance.new("Frame"); f.AnchorPoint = Vector2.new(0.5, 0.5); f.Position = UDim2.fromScale(0.5, 0.5); f.Size = UDim2.fromScale(1 - k * 0.02, 1 - k * 0.02)
      f.BackgroundColor3 = Color3.fromRGB(255, 244, 214); f.BackgroundTransparency = 0.974; f.BorderSizePixel = 0; f.Parent = bb
      local c = Instance.new("UICorner"); c.CornerRadius = UDim.new(0.5, 0); c.Parent = f
    end
    local core = Instance.new("ImageLabel"); core.AnchorPoint = Vector2.new(0.5, 0.5); core.Position = UDim2.fromScale(0.5, 0.5); core.Size = UDim2.fromScale(1, 1)
    core.BackgroundTransparency = 1; core.Image = "rbxasset://textures/particles/sparkles_main.dds"; core.ImageColor3 = Color3.fromRGB(255, 250, 235); core.ImageTransparency = 0.1; core.Parent = bb
    local s = Instance.new("SpotLight"); s.Face = Enum.NormalId.Front; s.Angle = 42; s.Range = 60; s.Brightness = 7; s.Color = Color3.fromRGB(255, 240, 206); s.Shadows = true; s.Parent = e
    local g = Instance.new("PointLight"); g.Range = 9; g.Brightness = 1.2; g.Color = Color3.fromRGB(255, 240, 206); g.Shadows = false; g.Parent = e
  end
  lamps.Parent = car; lamps:SetAttribute("Rel", CFrame.identity); lamps.WorldPivot = pv
  car.Parent = P
  local dev = workspace.OMS_Props.OMS_Button:Clone(); dev.Name = "Device"; dev:ScaleTo(DEV_S); relStore(dev); dev.Parent = P
  local bag = SS.OMS_Kit.MiaBag:Clone(); bag.Name = "Bag"; bag:ScaleTo(BAG_S); bag.Parent = P
  local ball = SS.OMS_Kit.Ball:Clone(); ball.Name = "Ball"; ball.Parent = P
  for _, m in { car, dev, bag, ball } do for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.Anchored = true; p.CanCollide = false end end end
  local pl = Instance.new("PointLight"); pl.Name = "Pulse"; pl.Color = Color3.fromRGB(235, 242, 255); pl.Brightness = 0; pl.Range = 6; pl.Shadows = false
  pl.Parent = dev:FindFirstChild("button"):FindFirstChildWhichIsA("BasePart", true)
  P:SetAttribute("OMS_V", OMS_V)
end

---------------------------------------------------------------- the living street: loose leaves, moths, candles (pure functions of T)
local LEAVES, MOTHS, CANDLES
local function world(T)
  if not LEAVES then
    LEAVES, MOTHS, CANDLES = {}, {}, {}
    for _, d in SET:GetDescendants() do
      if d.Name == "FallLeaf" then if not d:GetAttribute("Home") then d:SetAttribute("Home", d.Position) end; LEAVES[#LEAVES + 1] = d
      elseif d.Name == "Moth" then if not d:GetAttribute("Home") then d:SetAttribute("Home", d.Position) end; MOTHS[#MOTHS + 1] = d
      elseif d.Name == "Candle" and d:IsA("PointLight") then if not d:GetAttribute("B0") then d:SetAttribute("B0", d.Brightness) end; CANDLES[#CANDLES + 1] = d end
    end
  end
  for i, d in LEAVES do
    local ph = (i * 0.618) % 1; local tt = (T + ph * 5) % 5
    d.CFrame = CFrame.new(d:GetAttribute("Home") + V(1.7 * tt, -0.55 * tt + 0.25 * math.sin(tt * 4 + i), 0.5 * math.sin(tt * 2.3 + i))) * CFrame.Angles(tt * 3 + i, tt * 2.2, i)
  end
  for i, d in MOTHS do
    local a = T * (2.2 + (i % 3) * 0.5) + i
    d.CFrame = CFrame.new(d:GetAttribute("Home") + V(0.9 * math.cos(a), 0.35 * math.sin(a * 1.7), 0.9 * math.sin(a))) * CFrame.Angles(0, -a, 0)
  end
  for i, c in CANDLES do c.Brightness = c:GetAttribute("B0") * (0.82 + 0.18 * math.noise(T * 6, i * 3.1)) end
end

---------------------------------------------------------------- the car: nose x along the lane (z = 4), driver, lamps, wheels
local T_BRAKE = 0.9
local LANE = 3.2
local eliAt, s2car
-- the car's nose (x) and lane (z). s2 and s3 are the stretched second seen from new angles: the car is placed for each
-- lens (s2: 2.5 studs nearer the kerb so the near lamp sits behind his shoulder; s3: just behind the lens)
local function noseX(T)
  if T < T_BRAKE then return -51.4 + 31 * T, LANE end                                         -- still far up the road
  if T < CUTS[2] then local k = (T - T_BRAKE) / (CUTS[2] - T_BRAKE); return -23.5 + 16.3 * (1 - (1 - k) ^ 2), LANE end   -- tyres locked: 31 studs/s to a stop 1.2 studs short of her; the nose is in frame on 'car' (1.45 s)
  if T < CUTS[3] then return s2car(T) end
  return -14.3 + 0.5 * (T - CUTS[3]) / (END - CUTS[3]), LANE
end
local function car(T)
  local c = P.Car; used[c] = true
  local nx, lz = noseX(T); local brake = clamp((T - T_BRAKE) / 0.12)
  local dive = rad(2.8) * brake
  local cf = CFrame.lookAt(O + V(nx - 7.82, ROAD, lz), O + V(nx + 10, ROAD, lz)) * CFrame.new(0, 0, 4.35) * CFrame.Angles(-dive, 0, 0) * CFrame.new(0, 0, -4.35)
  c:PivotTo(cf)
  local glow = T < CUTS[2] and 2.2 or (T < CUTS[3] and lerp(1.5, 2.3, (T - CUTS[2]) / (CUTS[3] - CUTS[2])) or 2.6)   -- a billboard taller than the picture is not drawn at all (2026-12-23)
    -- s2: the lamp grows behind his shoulder
  for _, q in c.Lamps:GetDescendants() do
    if q:IsA("BillboardGui") then q.Size = UDim2.fromScale(glow, glow) end
    if q:IsA("SpotLight") then q.Brightness = (T >= CUTS[2] and T < CUTS[3]) and lerp(7, 13, (T - CUTS[2]) / (CUTS[3] - CUTS[2])) or 7 end
  end
  local roll = ((noseX(math.min(T, T_BRAKE))) + 50) / 1.08   -- wheels turn until they lock
  for _, w in c:GetChildren() do
    local rel = w:GetAttribute("Rel")
    if rel and w.Name:find("wheel") then w:PivotTo(cf * rel * CFrame.Angles(0, 0, -roll)) end
    if w.Name == "brake" then for _, p in w:GetDescendants() do if p:IsA("BasePart") then p.Material = brake > 0 and Enum.Material.Neon or Enum.Material.SmoothPlastic; p.Color = brake > 0 and Color3.fromRGB(255, 40, 30) or Color3.fromRGB(120, 16, 14) end end end
  end
  -- the driver throws his weight on the wheel
  if not A:FindFirstChild("Driver") then local r = CAST.Driver:Clone(); r:ScaleTo(0.8); r.Name = "Driver"; r.Parent = A end
  local d = actor("Driver"); d:PivotTo(cf * CFrame.new(-1.4, 2.95, -0.35)); clip(d, "breathing_idle", T); hips(d, 90)
  pose(d, { RA = { 78, -6 }, LA = { 78, -6 }, RL = 90, LL = 90, BF = 4 + 20 * brake, HU = 6 + 10 * brake })
  return c, d, cf
end

---------------------------------------------------------------- Mia, her bag, the ball
local MIA = V(-6, 0, 3.6)
local T_STOP, T_SEE = 1.25, 1.41
local M_RUN, M_END = V(0.28, 0, -0.96).Unit, V(0.99, 0, 0.09).Unit   -- she runs at the road, then swings down the lane after the ball: her back to the car
local M_BT = 25                                                        -- her shoulders twist left as she looks back
local function miaAt(T)   -- her feet on the road plan (x, z)
  if T >= T_STOP then return MIA.X, MIA.Z end
  local k = T / T_STOP; local kk = 1 - (1 - k) ^ 1.5
  return lerp(-8.4, MIA.X, kk), lerp(12.4, MIA.Z, kk)
end
local function miaDir(T) return M_RUN:Lerp(M_END, ease((T - (T_STOP - 0.45)) / 0.5)).Unit end
local function mia(T)
  local m = actor("Mia"); local s = m:GetScale()
  local x, z = miaAt(T); local f = miaDir(T)
  put(m, O.X + x, 3, z, O.X + x + f.X * 10, z + f.Z * 10)
  if T < T_STOP then
    gait(m, "run", T, { ph = 0.15, k = 1 - 0.6 * ease((T - (T_STOP - 0.22)) / 0.22) })   -- chasing her ball; she slows into the stop
    face(m, "Mia", "")
  else
    face(m, "Mia", T >= T_SEE and "scared" or "")
    clip(m, "breathing_idle", 0.3)
    -- the lamps hit her: head and shoulders snap round over her left shoulder (toward the lens side and the car), arms up
    local k = ease((T - T_SEE) / 0.13); local settle = ease((T - T_STOP) / 0.16)
    local shake = k * 1.5 * math.sin(T * 31)
    pose(m, { RA = { 18 + 126 * k + shake, 22 * k }, LA = { 18 + 22 * k - shake, 34 * k },   -- the arm on the lens side stays low: her face over her shoulder
      HT = 85 * k, HU = 4 * k, BT = M_BT * k, BF = 12 * (1 - settle) - 8 * k })
  end
  local ball = P.Ball; used[ball] = true
  local b0, b1, b2 = V(-7.6, 0.55 + 0.63, 10.4), V(-5.0, ROAD + 0.55, 3.4), V(-0.6, ROAD + 0.55, 3.0)
  local bp = T < 0.9 and b0:Lerp(b1, T / 0.9) or b1:Lerp(b2, 1 - (1 - clamp((T - 0.9) / 2.6)) ^ 2)
  if T < 0.9 then bp = V(bp.X, math.max(bp.Y, ROAD + 0.55) + 0.5 * math.abs(math.sin(T * 9)) * (1 - T / 0.9), bp.Z) end
  ball:PivotTo(CFrame.new(O + bp) * CFrame.Angles(-T * 7, 0, T * 2))
  local bag = P.Bag; used[bag] = true
  after(function()
    local sw = 0
    if T > T_STOP then local tt = T - T_STOP; sw = rad(34) * math.exp(-tt * 1.3) * math.sin(tt * 7.5) end          -- she stops, the bag swings on
    local away = rad(38) * ease((T - (CUTS[3] + 0.38)) / 0.2)                                                       -- s3: the loop swings out of his reach
    bag:PivotTo(m.Torso.CFrame * CFrame.new(0, -0.2 * s, 0.5 * s + 0.44 * BAG_S) * CFrame.new(0, 1.2 * BAG_S, 0) * CFrame.Angles(-sw, away, 0) * CFrame.new(0, -1.2 * BAG_S, 0))
  end)
  return m
end
local function loopPos() local bag = P.Bag; return (bag:GetPivot() * CFrame.new(0, 1.64 * BAG_S, -0.1 * BAG_S)).Position end

---------------------------------------------------------------- Eli: runs the pavement, leaps the curb, hangs, lands and reaches
local TAU = (CFrame.Angles(0, rad(M_BT), 0) * M_END).Unit                    -- where her shoulders face once she has looked back
local LOOP0 = MIA - TAU * 0.78                                               -- where the loop hangs behind her neck (plan)
local E0, E1 = V(-18.6, 0, 15.6), V(-10.8, 0, 12.0)                         -- run start, take-off at the curb (1.1 s)
local REACH, SHOULDER = 1.3, 0.48                                             -- root to loop along his run, and his right shoulder's offset (M.gap tunes them)
local E3 do local f = (LOOP0 - E1).Unit; E3 = LOOP0 - f * REACH - V(-f.Z, 0, f.X) * SHOULDER end   -- the reach mark
local T_LEAP, T_LAND = 1.1, CUTS[3] - 0.02
local T_REACH = CUTS[3] + 0.33          -- 'reach'
function eliAt(T)   -- x, z, height over the ground
  if T < T_LEAP then local p = E0:Lerp(E1, T / T_LEAP); return p.X, p.Z, 0 end
  local k = clamp((T - T_LEAP) / (T_REACH - T_LEAP))
  local kk   -- fast off the curb in s1, the stretched second in s2, and in s3 only the last settle, slowing to a stop (a body sliding at full speed through the tight insert and stopping dead read as a pop)
  if T < CUTS[2] then kk = k * 1.5
  elseif T < CUTS[3] then kk = lerp(0.62, 0.965, (T - CUTS[2]) / (CUTS[3] - CUTS[2]))
  else local u = clamp((T - CUTS[3]) / (T_REACH - CUTS[3])); kk = 0.965 + 0.035 * u * (2 - u) end
  local p = E1:Lerp(E3, clamp(kk))
  local up = ease((T - T_LEAP) / 0.3) * 1.25
  local down = ease((T - (CUTS[3] - 0.25)) / (T_LAND - CUTS[3] + 0.25))
  local hang = 1 - 0.25 * clamp((T - 1.41) / (CUTS[3] - 1.41))
  return p.X, p.Z, up * hang * (1 - down)
end
local FACE_DIR = (E3 - E1).Unit
local function eli(T)
  local e = actor("Eli"); local s = e:GetScale()
  local x, z, h = eliAt(T)
  local g = ground(O.X + x, z, 3)
  local base = (h > 0.02) and ROAD or g
  local tx, tz = x + FACE_DIR.X * 20, z + FACE_DIR.Z * 20
  put(e, O.X + x, 3, z, O.X + tx, tz, { y = base + h })
  local s3 = T - CUTS[3]
  if T < T_LEAP then
    gait(e, "run", T, { ph = 0.05, lean = 4 })
    face(e, "Eli", "alarm")
  elseif T < T_LAND then
    -- the leap: one stride held, legs split in the air, the body thrown forward (a bare BF tips these rigs BACK, so the lean is negative)
    local arm = ease((T - 1.6) / 0.33)                              -- s1 1.6-1.95: his arm comes out for her
    local s2 = T - CUTS[2]
    local drive = ease((s2 - 0.7) / 0.22)                           -- right shoulder drives into the reach
    local kick = 4 * math.sin(T * 5)                                -- the legs keep working in the air
    Act.apply(e, { RL = 66 + kick, LL = -38 - kick, BF = -(14 + 6 * drive), BT = 10 * drive, HU = 46, HT = -12, RA = { 12 + 26 * arm + 14 * drive, 6 }, LA = { -32, 12 } }, false)
    face(e, "Eli", (T >= CUTS[2] + 0.57) and "alarm" or "strain")
  else
    clip(e, "breathing_idle", 0.2)
    local reach = ease((T - (CUTS[3] - 0.3)) / (T_REACH - CUTS[3] + 0.3))   -- long ease: a fast reach popped in the tight insert (video_check)
    local miss = ease((s3 - 0.42) / 0.18)                           -- shuts on nothing, the arm drops a little
    local look = ease((s3 - 0.46) / 0.32)                           -- eyes drop to the left hand
    local lift = ease((s3 - 0.1) / 0.42)                            -- the device comes up in the left hand
    local sq = ease((s3 - 0.6) / 0.06)
    pose(e, { BF = 22 * reach - 8 * miss, BT = 14 * reach - 8 * look, HU = 10 - 30 * look, HT = -16 * look,
      RA = { 84 * reach - 26 * miss, -4 }, LA = { -20 + 48 * lift + 5 * sq, 10 * lift }, RL = -24 * reach * (1 - miss), LL = 30 * reach })
    face(e, "Eli", (s3 >= 0.43) and "alarm" or "strain")
  end
  local dev = P.Device; used[dev] = true
  after(function()
    local la = e["Left Arm"]
    -- gripped in the left fist: the device's up runs along the arm's front, its face turns back toward his eyes
    local cf = la.CFrame * CFrame.new(0, -0.98 * s, -0.12) * CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, -1), V(0, -1, 0)) * CFrame.new(0, -0.55 * DEV_S, 0)
    dev:PivotTo(cf)
    local sq = ease((s3 - 0.6) / 0.06); local snap = ease((s3 - 0.63) / 0.08)
    for _, c in dev:GetChildren() do
      local rel = c:GetAttribute("Rel")
      if rel then
        if c.Name == "button" then c:PivotTo(cf * rel * CFrame.new(0, 0, 0.1 * DEV_S * sq))
        elseif c.Name:find("ring") then c:PivotTo(cf * rel * CFrame.Angles(0, 0, rad(120) * snap * (c.Name == "ring2" and -1 or 1)))
        else c:PivotTo(cf * rel) end
      end
    end
  end)
  return e, s
end

---------------------------------------------------------------- the neighbours: nobody stands idle
local function street(T)
  local list = {}
  local w = actor("PumpkinWoman"); put(w, O.X - 43.2, 5, 23.6, O.X - 43.2, 0)        -- on her porch, watering; then hands to her mouth
  clip(w, "breathing_idle", T)
  local k = ease((T - 1.0) / 0.2)
  pose(w, { RA = { 58 + 6 * math.sin(T * 5) + 92 * k, 4 - 24 * k }, LA = { 14 + 136 * k, -24 * k }, BF = 8 - 12 * k, HT = 20 * k })
  list[#list + 1] = w
  local n2 = actor("Neighbour2")                                                       -- walks the pavement behind her, stops dead and turns
  local nx = -0.6 - 3.4 * math.min(T, 1.05)
  put(n2, O.X + nx, 3, 15.0, O.X + nx - 20, 15.0)
  if T < 1.05 then gait(n2, "walk", T) else clip(n2, "surprised", T - 1.05); pose(n2, { HT = 55 * ease((T - 1.05) / 0.2) }) end
  list[#list + 1] = n2
  local n1 = actor("Neighbour1"); local x1 = -52 - 3.2 * T                               -- far side pavement, walking away, looks back
  put(n1, O.X + x1, 3, -20, O.X + x1 - 20, -20); gait(n1, "walk", T); pose(n1, { HT = -50 * ease((T - 1.2) / 0.25) }, true)
  list[#list + 1] = n1
  return list
end

---------------------------------------------------------------- cameras: recipe numbers from the cookbook (shots.md), paths fixed by hand in the open road
local function shotCam(p0, p1, l0, l1, u, T, amp)
  local k = OSCam.ease(u)
  return OSCam.handheld(CFrame.lookAt(p0:Lerp(p1, k), l0:Lerp(l1, k)), T, amp)
end

---------------------------------------------------------------- shots
local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, fn = fn } end
local function scene(T)
  world(T)
  local c, drv, ccf = car(T)
  local m = mia(T)
  local e, es = eli(T)
  local ns = street(T)
  return m, e, c, ccf, ns
end

-- s1 "My sister ran in front of a car." FULL, recipe 2 (fov 38, lens at chest 3.6, push 12%), from the far side of the
-- road looking at the houses: Mia runs at the lens off the curb, the lamps sweep onto her and the car's nose slides in
-- at FRAME RIGHT, Eli leaves the curb behind her
shot(1, "s1 she runs out", function(t, u, d, T)
  scene(T)
  local p0 = O + V(-7.6, ROAD + 3.6, -10.2)
  local l0 = O + V(-7.0, ROAD + 3.0, 6)
  local l1 = O + V(-7.8, ROAD + 2.9, 5)
  local p1 = p0 + (l1 - p0) * 0.12
  return shotCam(p0, p1, l0, l1, u, T), 38
end)
-- s2 "I had one second" CLOSE, recipe 6 (fov 32, dist 5, push 10%): Eli in the air, 3/4 from his right and a little
-- above, the near headlamp behind his shoulder growing
local S2DIR = (FACE_DIR * math.cos(rad(30)) + V(-FACE_DIR.Z, 0, FACE_DIR.X) * math.sin(rad(30))).Unit
function s2car(T)   -- the kerb-side lamp sits behind his right... frame-right shoulder and comes on
  local x, z = eliAt(T); local k = (T - CUTS[2]) / (CUTS[3] - CUTS[2])
  local camRight = V(S2DIR.Z, 0, -S2DIR.X)
  local lamp = V(x, 0, z) + FACE_DIR * 0.9 - S2DIR * lerp(8.6, 6.4, k) + camRight * lerp(1.0, 0.75, k)
  return lamp.X + 0.26, lamp.Z - 2.66
end
shot(2, "s2 one second", function(t, u, d, T)
  local m, e = scene(T)
  solve(e)
  local headP = e.Head.Position
  local dist = 5 * (1 - 0.10 * OSCam.ease(u))
  local p = headP + S2DIR * dist + V(0, 1.9, 0)
  return OSCam.handheld(CFrame.lookAt(p, headP + V(0.0, -0.3, 0) + V(S2DIR.Z, 0, -S2DIR.X) * 0.35), T, 0.3), 32
end)
-- s3 "to reach her." INSERT, recipe 5 (fov 36, push 9%), high over Eli's left side from where the car is coming:
-- the bag and its orange loop at the top, the open right hand comes in from frame right and shuts on air; at the bottom
-- of the frame the left hand squeezes the device; white on the cut
shot(3, "s3 the reach", function(t, u, d, T)
  local m, e = scene(T)
  local right = V(-FACE_DIR.Z, 0, FACE_DIR.X)
  local aim = O + LOOP0 + V(0, ROAD + 3.1, 0) - FACE_DIR * 0.4 - right * 1.0
  local p0 = aim + (-right * 0.9 - FACE_DIR * 0.42).Unit * 4.9 + V(0, 5.6, 0)
  local l1 = aim + V(0, -0.45, 0) - right * 0.55 - FACE_DIR * 0.25      -- drifts to the device in the left hand
  local p1 = p0 + (l1 - p0) * 0.06
  return shotCam(p0, p1, aim, l1, u, T, 0.3), 36
end)

---------------------------------------------------------------- driver (the recorder: count / frame / finish; overlap_check: ACTORS/PROPS)
local M = {}
function M.count() return math.floor(END * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor(s.t0 * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  for _, p in P:GetChildren() do park(p) end
  local cf, vf, focus = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf, focus
end
function M.frame(i)
  ensureProps()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  Moods.apply("mapledusk")
  if not loaded then
    preFaces(); loaded = true
  end
  local T = i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  local cf, vf = run(s, t, u, T)
  -- the squeeze: the device throws a white pulse of light (s3 0.62 -> end); the fade to full white on the cut is the
  -- edit's (v1_clip.py): a flat white frame reads as a covered window to the recorder
  local pl = P.Device:FindFirstChild("Pulse", true); local a = clamp((T - (CUTS[3] + 0.5)) / 0.37); a = a * a   -- eased in: a linear start popped
  if pl then pl.Brightness = 7 * a; pl.Range = 8 + 8 * a end
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=mapledusk", i, s.name:match("^%S+"))   -- set= picks the REC_SETGRADE entry
end
-- where each posed head lands in the 9:16 frame (% from the top, % from the left)
function M.faces(i)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, r in A:GetChildren() do
    local h = used[r] and r:FindFirstChild("Head")
    if h then
      local p = cf:PointToObjectSpace(h.Position)
      if p.Z < 0 then
        local y, x = 0.5 - p.Y / -p.Z / (2 * tv), 0.5 + p.X / -p.Z / (2 * tv * 9 / 16)
        if x > 0 and x < 1 and y > 0 and y < 1 then o[#o + 1] = string.format("%s %.0f %.0f", r.Name, y * 100, x * 100) end
      end
    end
  end
  return table.concat(o, ", ")
end
-- debug: how far the right hand is from the loop at frame i
function M.proj(i)   -- debug: where the lamps land in the 9:16 frame (% from the top, % from the left, depth)
  M.frame(i)
  local cf, tv = M.view.cf, math.tan(rad(M.view.vfov) / 2); local o = {}
  for _, q in P.Car.Lamps:GetChildren() do if q.Name == "Lamp" then
    local p = cf:PointToObjectSpace(q.Position)
    o[#o + 1] = string.format("lamp y %.0f x %.0f depth %.1f", (0.5 - p.Y / -p.Z / (2 * tv)) * 100, (0.5 + p.X / -p.Z / (2 * tv * 9 / 16)) * 100, -p.Z)
  end end
  return table.concat(o, "; ")
end
function M.gap(i)
  M.frame(i)
  local e = A:FindFirstChild("Eli"); local s = e:GetScale()
  local tip = (e["Right Arm"].CFrame * CFrame.new(0, -1.0 * s, 0)).Position
  local d = e.HumanoidRootPart.CFrame:VectorToObjectSpace(loopPos() - tip)
  return string.format("hand-loop %.2f (right %.2f up %.2f ahead %.2f)", d.Magnitude, d.X, d.Y, -d.Z)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() cam.CameraType = Enum.CameraType.Fixed end
return M
