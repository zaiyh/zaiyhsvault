---------------------------------------------------------------- V2: shots s8-s65 (shots.md, v1_yes 2026-12-25). build_v2.py puts this between
-- v1_body's seven shots and its driver, so s1-s7 stay as zaiyh approved them. PLAN coordinates everywhere (x east, z north).
-- Floors: kitchen 9.49, dining 9.48, hall 15.42, bakery path 2.0 / step 2.45, road at no. 7 about 9, works yard 14.8.
-- Body signs (measured): BF NEGATIVE = lean forward; HU + = eyes up; HT + = head to its left; arm "out" NEGATIVE = across the body.
do
local HALL, KIT = WK.Hall.WorksInside, WK.Interiors.Kitchen7
local WALL, PC, CT = HALL.SwitchWall, HALL.PikeCorner, KIT.Counter
local FH, FK, FD = 15.42, 9.49, 9.48
local function c(k) return CUTS[k] end
local function up(t, a, len) return ease((t - a) / len) end                    -- 0 -> 1 from a over len seconds
local function pulse(t, a, on, b, off) return up(t, a, on) * (1 - up(t, b, off)) end
local function nz(T, f, s) return math.noise(T * f, s) * 2 end                 -- about -1..1

---------------------------------------------------------------- world state: every frame sets all of it from T alone
local function stamp(d, k, v) local o = d:GetAttribute(k); if o == nil then o = v; d:SetAttribute(k, v) end; return o end
local function lampSet(name, f)
  for _, d in WK.Lamps[name]:GetDescendants() do
    if d:IsA("Light") then d.Brightness = stamp(d, "B0", d.Brightness) * f * 1.25; d.Enabled = f > 0.02
    elseif d:IsA("BasePart") and (d.Name == "Glass" or d.Name == "Glow") then
      local c0 = stamp(d, "C0", d.Color); stamp(d, "M0", d.Material.Name)
      d.Color = Color3.fromRGB(26, 26, 30):Lerp(c0, math.min(f, 1)); d.Material = f > 0.12 and Enum.Material[d:GetAttribute("M0")] or Enum.Material.Glass
    elseif d:IsA("ParticleEmitter") then d.Enabled = f > 0.3 end
  end
end
local function die(T, t0) if T < t0 then return 1 elseif T < t0 + 0.06 then return 1.8 elseif T < t0 + 0.2 then return 1.8 * (1 - (T - t0 - 0.06) / 0.14) ^ 1.6 end return 0 end   -- flash, then out like a filament
local function wake(T, t0) if T < t0 then return 0 elseif T < t0 + 0.2 then return 0.35 + 0.35 * nz(T, 31, 3.1) end return 1 end                                         -- two stutters, then on
local T7ON, T7OFF, T7STAY = c(25) + 0.4, c(28) + 0.2, c(45) + 0.2
local T5OFF, T5ON, TPIKE, T8OFF = c(27) + 0.3, c(28) + 0.45, c(49) + 0.3, c(61) + 0.62
local function lever(s, deg, lit)
  local pv, k = s:GetAttribute("Pivot"), s:GetAttribute("K")
  s.Lever.CFrame = pv * CFrame.Angles(rad(deg), 0, 0) * CFrame.new(0, 0.25 * k, 0); s.Knob.CFrame = pv * CFrame.Angles(rad(deg), 0, 0) * CFrame.new(0, 0.52 * k, 0)
  s.Bulb.Color = lit and Color3.fromRGB(255, 200, 110) or Color3.fromRGB(50, 40, 34); s.Bulb.Material = lit and Enum.Material.Neon or Enum.Material.Glass
end
local OLD = WALL.Sw_Nameless
local SWE = WALL.Sw_0_19   -- the last switch of the bottom row: a lens laid along the wall has nothing between it and this handle, and no plate faces it
local oldParts = {}
for _, d in OLD:GetChildren() do if d.Name == "LeverDust" or d.Name == "WebLever" then oldParts[#oldParts + 1] = { d, OLD:GetAttribute("Pivot"):ToObjectSpace(stamp(d, "Rest", d.CFrame)) } end end
local function oldSwitch(deg)
  local pv = OLD:GetAttribute("Pivot"); OLD.Lever.CFrame = pv * CFrame.Angles(rad(deg), 0, 0) * OLD:GetAttribute("LeverRest"); OLD.Lever.Dust.CFrame = OLD.Lever.CFrame; OLD.Lever.Dust.Transparency = deg < -20 and 0.8 or 0.48
  for _, q in oldParts do
    q[1].CFrame = pv * CFrame.Angles(rad(q[1].Name == "LeverDust" and deg or 0), 0, 0) * q[2]
    if q[1].Name == "LeverDust" then q[1].Transparency = deg < -20 and 1 or 0 else for _, t in q[1]:GetChildren() do if t:IsA("Decal") or t:IsA("Texture") then t.Transparency = deg < -20 and 1 or stamp(t, "Tr0", t.Transparency) end end end
  end
end
-- lunchbox on the counter: lid 0 open .. 1 shut; the apple k 0 on the counter .. 1 in the box
local LB = CT.Lunchbox; local LBHOME = stamp(LB, "Home", LB:GetPivot())
local APPLE = {}; for _, d in CT:GetChildren() do if d.Name:sub(1, 5) == "Apple" then APPLE[#APPLE + 1] = { d, stamp(d, "Rest", d.CFrame) } end end
local function lunch(lid, app, gone)
  LB:PivotTo(gone and CFrame.new(0, -900, 0) or LBHOME)
  if not gone then LB.Lid.CFrame = LB:GetAttribute("Hinge") * CFrame.Angles(rad(LB:GetAttribute("ShutDeg") * lid), 0, 0) * LB:GetAttribute("LidRest") end
  local d = (Wp(-18.0, 148.95, 11.72) - Wp(-18.58, 148.28, 11.87)) * app + V(0, 0.9 * math.sin(math.pi * app), 0)
  for _, a in APPLE do a[1].CFrame = (gone or (lid > 0.55 and app > 0.9)) and CFrame.new(0, -900, 0) or a[2] + d end
end
local MUG = PC.Mug; local MUGHOME = stamp(MUG, "Home", MUG:GetPivot())
local STEAM = PC.Steam; local STEAMFX = STEAM:FindFirstChildOfClass("ParticleEmitter"); local STEAMOFF = MUGHOME:ToObjectSpace(stamp(STEAM, "Home", STEAM.CFrame))
local function mugTo(cf) MUG:PivotTo(cf); STEAM.CFrame = cf * STEAMOFF end      -- the steam rises from the mug wherever it stands
-- the hall's three lamps, each as a share of its own brightness; glowR = how far the wall's glow reaches (studs)
local ROOML, GLOWL, STOVEL = HALL.Bulb.RoomLight, HALL.WallGlow.Light, PC.StoveEye.Light
for _, l in { ROOML, GLOWL, STOVEL } do stamp(l, "B0", l.Brightness); stamp(l, "R0", l.Range) end
local function hallLights(room, glow, glowR, stove)
  ROOML.Brightness = ROOML:GetAttribute("B0") * room; ROOML.Enabled = room > 0.02
  GLOWL.Brightness = GLOWL:GetAttribute("B0") * glow; GLOWL.Range = glowR or GLOWL:GetAttribute("R0"); STOVEL.Brightness = STOVEL:GetAttribute("B0") * stove
end
local LIT = game:GetService("Lighting")
local DARKA = Color3.fromRGB(36, 35, 48)   -- the ambient for the shots where the old man's corner must stay unread
local function darkHall(k, st, amb)   -- k 1 = the unlit half of the hall: the wall's own glow, the stove's eye (st = its share) and what a key picks out (the driver sets the mood again every frame)
  LIT.Ambient = Color3.fromRGB(176, 170, 166):Lerp(amb or Color3.fromRGB(62, 60, 72), k); hallLights(1 - 0.86 * k, 1 + 0.6 * k, lerp(34, 15, k), st or (1 + 1.4 * k))
end
local CHAIR = { PC.Armchair, PC.Blanket }; for _, m in CHAIR do stamp(m, "Home", m:GetPivot()) end
local SEAT = PC:GetAttribute("SeatAt"); local SX, SZ = 52000 - SEAT.X, SEAT.Z
local ARMTOP = CFrame.new(Wp(SX + 1.72, SZ + 0.6, SEAT.Y - 2.70 + PC:GetAttribute("ArmY") + 0.3)) * CFrame.Angles(0, rad(150), 0)
local function chairShift(dz) for _, m in CHAIR do m:PivotTo(m:GetAttribute("Home") + V(0, 0, dz)) end end
-- the bakery's front door (hinged on its north jamb) and the works' two door leaves (house 7's own door, stretched)
local BDOOR = {}
for _, d in WK.Buildings.H2_Bakery:GetDescendants() do if d:IsA("BasePart") and (d:GetAttribute("Rest") or ((d.Name == "Door" or d.Name == "Panel" or d.Name == "Knob" or d.Name == "ClosedCard")
  and 52000 - d.Position.X > 15.4 and 52000 - d.Position.X < 16.6 and d.Position.Z > 10.6 and d.Position.Z < 14.6)) then stamp(d, "Rest", d.CFrame); BDOOR[#BDOOR + 1] = d end end
local function bakeryDoor(k)
  local h = Wp(16.1, 14.4, 0); local turn = CFrame.new(h) * CFrame.Angles(0, rad(84) * k, 0) * CFrame.new(-h)
  for _, d in BDOOR do d.CFrame = turn * d:GetAttribute("Rest") end
end
local LEAVES = {}
local function worksDoors(kw, ke)   -- how far the west and east leaves stand open, 0..1
  local mid = CFrame.new(Wp(-16.05, 153.3, 11.97))
  for i, e in { -1, 1 } do
    local n = "WorksLeaf" .. i; local m = P:FindFirstChild(n)
    if not m then m = Instance.new("Model"); m.Name = n
      for _, d in DOORPARTS do local q = d:Clone(); q.Anchored = true; local r = mid:ToObjectSpace(d:GetAttribute("Rest") or d.CFrame)
        local sy = q.Name == "Knob" and 1 or 1.45; q.Size = V(q.Size.X, q.Size.Y * sy, q.Size.Z); q.CFrame = CFrame.new(r.X, r.Y * 1.45, r.Z) * r.Rotation; q.Parent = m end
      m.WorldPivot = CFrame.new(); m.Parent = P end
    LEAVES[i] = m
    local h = CFrame.new(Wp(-1 + e * 3.02, 240.35, FH + 5.2)); local a = rad(-e * 86) * (i == 1 and kw or ke)
    m:PivotTo(h * CFrame.Angles(0, a, 0) * CFrame.new(e * 1.5, 0, 0) * CFrame.Angles(0, rad(-90), 0))   -- e east = world -X: the leaf's centre lies toward the middle of the opening
  end
end
-- the ladder: three sections against their dead lamp; one section is what Mr. Pike hands over
local KITS = SS.SL_Kit
local function prop(n, build) local q = P:FindFirstChild(n); if not q then q = build(); q.Name = n
  for _, d in q:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false; d.CanQuery = true end end; q.Parent = P end; used[q] = true; return q end
local function ladder3() return prop("Ladder3", function() local m = KITS.Ladder:Clone(); m.Seg3:Destroy(); m.PrimaryPart = nil; m.WorldPivot = CFrame.new(0, 0, 0); m:ScaleTo(0.92); return m end) end
local function ladder1() return prop("Ladder1", function() local m = KITS.Ladder:Clone(); for _, k in { "Seg2", "Seg3" } do m[k]:Destroy() end; m.PrimaryPart = nil; m.WorldPivot = CFrame.new(0, m.Seg0.Size.Y, 0); m:ScaleTo(0.85); return m end) end   -- two sections, 6.6 tall and 2.2 wide: taller than the boy; its pivot is its middle
local function genProp(n, src, k) return prop(n, function() local m = SS.SL_Gen[src]:Clone(); if k then m:ScaleTo(k) end; return m end) end
local PROPS_ALL = { "Ladder3", "Ladder1", "Broom", "Flowers", "ShutBox", "CapB", "LapRug", "Crate" }
for _, n in PROPS_ALL do local q = P:FindFirstChild(n); if q then q:Destroy() end end   -- an old build of a prop must not survive a new push
local function onPost(sway)   -- its foot on the verge, its rails on the lamp's ladder bar
  local d = V(3.45, 9.8, 0).Unit; local cf = CFrame.fromMatrix(Wp(-6.6, 147.2, 8.95), V(0, 0, 1), d, V(0, 0, 1):Cross(d))
  ladder3():PivotTo(cf * CFrame.Angles(rad(sway or 0) * 0.4, 0, rad(sway or 0)))
end
-- puffs: soft grey balls for smoke and dust, reused from v1's Smoke parts and four more
local function puffs(tt, at, col, n, sp, rise, sz)
  for i = 1, 8 do local nme = "Puff" .. i; local q = P:FindFirstChild(nme)
    if not q then q = Instance.new("Part"); q.Name = nme; q.Shape = Enum.PartType.Ball; q.Material = Enum.Material.SmoothPlastic; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CastShadow = false; q.Parent = P end
    if tt > 0 and i <= n and tt < 1.1 then
      local a = i * 2.4; q.Color = col; q.Size = V(1, 1, 1) * sz * (0.5 + 0.5 * hash("p" .. i)) * (0.6 + 1.2 * tt); q.Transparency = math.min(0.96, (sz < 0.3 and 0.1 or 0.5) + 0.45 * tt)
      q.Position = at + V(math.cos(a) * sp * tt, rise * tt + 0.15 * (i % 3) - 0.6 * tt * tt * (rise < 1 and 1 or 0), math.sin(a) * sp * 0.6 * tt)
    else q.Position = V(0, -900, 0) end
  end
end
local GREY, DUST = Color3.fromRGB(150, 150, 156), Color3.fromRGB(176, 170, 156)
-- the old man's cap sits just over his hair (his hair's spikes came through it)
for _, p in { CAST.Pike, workspace:FindFirstChild("SLActors") and workspace.SLActors:FindFirstChild("Pike") } do if p and not p:GetAttribute("CapFit") then p:SetAttribute("CapFit", true)
  local cap, hair = p["Accessory (default)"].Handle, p.BoyMessyHair.Handle; hair.Size = hair.Size * 0.95; cap.Size = cap.Size * V(1.06, 1.06, 1.04)
  local w = cap:FindFirstChild("AccessoryWeld"); if w.Part0 == cap then w.C0 = CFrame.new(0, -0.05, 0) * w.C0 else w.C1 = CFrame.new(0, -0.05, 0) * w.C1 end end
  if p and not p:GetAttribute("CapFit2") then p:SetAttribute("CapFit2", true)   -- loose locks showed inside the brim: the cap down over them, the hair a little flatter
    local cap, hair = p["Accessory (default)"].Handle, p.BoyMessyHair.Handle; hair.Size = hair.Size * V(1, 0.93, 1)
    local w = cap:FindFirstChild("AccessoryWeld"); if w.Part0 == cap then w.C0 = CFrame.new(0, 0.09, 0) * w.C0 else w.C1 = CFrame.new(0, 0.09, 0) * w.C1 end end end
local STRON = nil   -- the string lights over the street: out at sunrise only (the state is kept, so the parts are touched only when it changes)
local function strings(on) if on == STRON then return end; STRON = on
  for _, d in WK.Strings:GetDescendants() do if d:IsA("Light") then d.Enabled = on elseif d:IsA("BasePart") and d.Material == Enum.Material.Neon then d.Transparency = on and stamp(d, "T0", d.Transparency) or (stamp(d, "T0", d.Transparency) and 1) end end end
local B8, B8ON = nil, true   -- the bulbs that hang in front of lamp 8's head: out in s62 only
local function leafKnobs(on) for i = 1, 2 do local m = P:FindFirstChild("WorksLeaf" .. i); if m then for _, d in m:GetChildren() do if d.Name == "Knob" then d.Transparency = on and 0 or 1 end end end end end   -- s56: the brass knob sat on top of his head like a pompom
local function bulbs8(on) if on == B8ON then return end; B8ON = on
  if not B8 then B8 = {}; for _, d in WK.Strings:GetDescendants() do if d:IsA("BasePart") and d.Material == Enum.Material.Neon and (V(d.Position.X, 0, d.Position.Z) - Wp(-10, 170.5, 0)).Magnitude < 13 then stamp(d, "T0", d.Transparency); B8[#B8 + 1] = d end end end
  for _, d in B8 do d.Transparency = on and d:GetAttribute("T0") or 1 end end
local ENDTAGS, TAGON = {}, true   -- the plates of the last three columns: blank in s65 only, so nobody can stop the video and read whose switch it is
for r = 0, 15 do for k = 17, 19 do local w = WALL:FindFirstChild("Sw_" .. r .. "_" .. k); local g = w and w:FindFirstChild("Tag") and w.Tag:FindFirstChildOfClass("SurfaceGui"); if g then g.Enabled = true; ENDTAGS[#ENDTAGS + 1] = g end end end
local function endTags(on) if on == TAGON then return end; TAGON = on; for _, g in ENDTAGS do g.Enabled = on end; for _, d in WALL:GetDescendants() do if d:IsA("BasePart") and d.Name:find("^Bootee") then d.Transparency = on and 0 or 1 end end end   -- (and the tiny bootee, a pink speck at the far end of that lens)
local function world(T)
  lampSet("Lamp_7", T < T7OFF and wake(T, T7ON) or (T < T7STAY and (1 - up(T, T7OFF, 0.12)) or wake(T, T7STAY)))
  lampSet("Lamp_5", T < T5ON and die(T, T5OFF) or wake(T, T5ON)); lampSet("Lamp_Bakery", 0); lampSet("Lamp_Pike", die(T, TPIKE))
  lampSet("Lamp_8", T < T8OFF and (T > c(61) + 0.35 and math.max(0.25, 0.7 + 0.45 * nz(T, 27, 9.4)) or 1) or die(T, T8OFF))
  local seven = (T >= c(24) + 0.42 and T < c(28) + 0.2) or T >= T7STAY
  lever(WALL.Sw_7, lerp(-140, -40, up(T, c(24) + 0.16, 0.2)) - 100 * up(T, c(28) + 0.1, 0.1) + 100 * up(T, T7STAY, 0.1), seven)
  lever(WALL.Sw_5, -40, not (T >= T5OFF and T < T5ON)); lever(WALL.Sw_9, -40, true)
  oldSwitch(-115 * up(T, c(44) - 0.3, 0.36))
  strings(true); bulbs8(true); endTags(true); lunch(0, 0); mugTo(MUGHOME); STEAMFX.Enabled = true; hallLights(1, 1, nil, 1); lever(SWE, -40, true); lever(WALL.Sw_12, -40, true); chairShift(0); worksDoors(1, 1); leafKnobs(true); bakeryDoor(0); door(0)
  for _, n in PROPS_ALL do local q = P:FindFirstChild(n); if q then park(q) end end
  for i = 1, 4 do local q = P:FindFirstChild("Smoke" .. i); if q then q.Position = V(0, -900, 0) end end
  puffs(-1, V(0, 0, 0), GREY, 0, 0, 0, 1)
  for _, q in P:GetChildren() do if q.Name == "Key7" or q.Name == "DawnRay" or q.Name:sub(1, 4) == "KeyS" then q.SpotLight.Enabled = false elseif q.Name == "Petal" or q.Name:sub(1, 6) == "Flare7" then q.Position = V(0, -900, 0) end end
  if T >= c(14) and T < c(53) then onPost(0) end
  Move.at(T)
end
local function key(n, at, to, b, col, ang)   -- a soft light for one shot; world() turns every one off again
  local q = P:FindFirstChild("KeyS" .. n); if not q then q = Instance.new("Part"); q.Name = "KeyS" .. n; q.Size = V(0.2, 0.2, 0.2); q.Transparency = 1; q.Anchored = true; q.CanCollide = false; q.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Range = 40; l.Shadows = false; l.Parent = q; q.Parent = P end
  q.CFrame = CFrame.lookAt(at, to); q.SpotLight.Enabled = true; q.SpotLight.Brightness = b; q.SpotLight.Color = col; q.SpotLight.Angle = ang or 60
end
local WARMK, COLDK = Color3.fromRGB(255, 206, 150), Color3.fromRGB(170, 196, 255)

---------------------------------------------------------------- people
local function boyAt(x, z, a, y, emo, Pz, T) local b = stand("Boy", x, z, a, y); clip(b, "breathing_idle", T); pose(b, Pz or {}); face(b, "Eli", emo); return b end
local function mumAt(x, z, a, y, emo, Pz, T) local m = stand("Mum", x, z, a, y); clip(m, "breathing_idle", T + 0.4); pose(m, Pz or {}); face(m, "Mom", emo); return m end
local function talk(T, a, b, shut, open) return (T >= a and T < b and math.floor(T * 7.5) % 2 == 0) and open or shut end   -- mouth: open and shut 7 to 8 times a second while the words run
-- the rug over the old man's knees: a seated R6 leg points its sole at the lens, and two soles read as a brown box
local function lapRugProp()
  return prop("LapRug", function() local m = Instance.new("Model"); local wool, band, line, cream = Color3.fromRGB(112, 82, 74), Color3.fromRGB(206, 166, 92), Color3.fromRGB(72, 88, 126), Color3.fromRGB(226, 216, 194)   -- a knee rug: warm wool, mustard bands, thin blue lines, a cream fringe
    local function pt(n, sz, cf, col) local d = Instance.new("Part"); d.Name = n; d.Size = sz; d.CFrame = cf; d.Color = col or wool; d.Material = Enum.Material.Fabric; d.Parent = m end
    local fr = CFrame.new(0, -1.0, -1.25) * CFrame.Angles(rad(-7), 0, 0)
    pt("Top", V(2.7, 0.24, 2.5), CFrame.new(0, 0, 0)); pt("Front", V(2.7, 2.2, 0.24), CFrame.new(0, -1.0, -1.25) * CFrame.Angles(rad(-7), 0, 0)); pt("Fold", V(2.74, 0.3, 0.5), CFrame.new(0, 0.06, 1.0), wool:Lerp(Color3.new(0, 0, 0), 0.25))
    pt("SideR", V(0.24, 1.1, 2.5), CFrame.new(1.35, -0.5, 0) * CFrame.Angles(0, 0, rad(5))); pt("SideL", V(0.24, 1.1, 2.5), CFrame.new(-1.35, -0.5, 0) * CFrame.Angles(0, 0, rad(-5)))
    for _, x in { -0.85, 0, 0.85 } do pt("Band", V(0.34, 0.27, 2.52), CFrame.new(x, 0, 0), band); pt("Band", V(0.34, 2.21, 0.27), fr * CFrame.new(x, 0, 0), band) end
    for _, x in { -0.43, 0.43 } do pt("Line", V(0.08, 0.27, 2.52), CFrame.new(x, 0, 0), line); pt("Line", V(0.08, 2.21, 0.27), fr * CFrame.new(x, 0, 0), line) end
    for i = 0, 8 do pt("Fringe", V(0.14, 0.34, 0.1), fr * CFrame.new(-1.2 + i * 0.3, -1.22, 0), cream) end
    m.WorldPivot = CFrame.new(); return m end)
end
local function lapRug(p) local q = lapRugProp(); after(function() q:PivotTo(p.Torso.CFrame * CFrame.new(0, -0.42, -1.36)) end) end
local function pikeSit(T, emo, Pz)
  local p = actor("Pike"); sit(p, SEAT.X, SEAT.Y - 2.70 + PC:GetAttribute("SeatY"), SZ + 0.25, SEAT.X, SZ + 10, T)
  Pz = Pz or {}; Pz.RL, Pz.LL = 90, 90; Pz.RA = Pz.RA or { 42, -16 }; Pz.LA = Pz.LA or { 42, -16 }; pose(p, Pz); face(p, "Pike", emo or "tired"); lapRug(p); return p
end
local function pikeAt(x, z, a, emo, Pz, T) local p = stand("Pike", x, z, a, FH); clip(p, "breathing_idle", T); pose(p, Pz or {}); face(p, "Pike", emo); return p end
local function mugInHands(p, dy) after(function() mugTo(Act.handsCF(p, dy or 0.1) * CFrame.new(0, 0, -0.28)) end) end
local function mugOnArm() mugTo(ARMTOP) end
local function mugCF(p) local a = p["Right Arm"]; local e = a.CFrame * V(0, -a.Size.Y / 2, 0); return CFrame.new(e - a.CFrame.UpVector * 0.44 + V(0, 0.12, 0)) * CFrame.Angles(0, rad(150), 0) end   -- upright over the end of his right hand
local function mugInHand(p) after(function() mugTo(mugCF(p)) end) end
local function walkers(T, z0, dir)   -- the living street: Carter up the far kerb, the baker's friend the other way
  local r = stand("Carter", 3.4, z0 + 3.4 * T * dir, 90 * dir); gait(r, "walk", T); return r
end
-- a seated R6 leg is 0.8 thick and the gap under number 5's table is 0.44: the table and all that stands on it go up 0.46 (each part once, marked)
do local LIFT = 0.46
  local tc = Wp(-21.9, 127.4)
  for _, d in WK.Interiors.Dining5:GetDescendants() do if d:IsA("BasePart") and not d:GetAttribute("Lifted") and not (d.Name == "BackPost" or d.Name == "Slat" or d.Name == "Cushion" or d.Name == "Seat") then
    local q = d.Position; local inside = math.abs(q.X - tc.X) < 2.1 and math.abs(q.Z - tc.Z) < 4.3
    if inside and q.Y - d.Size.Y / 2 > 11.9 and q.Y < 14.6 then d.CFrame += V(0, LIFT, 0); d:SetAttribute("Lifted", true)
    elseif d.Parent.Name == "Table" and q.Y < 11.98 and d.Size.Y > 0.9 then d.Size += V(0, LIFT, 0); d.CFrame += V(0, LIFT / 2, 0); d:SetAttribute("Lifted", true)
    elseif d.Parent.Name == "Table" and q.Y < 12.1 and q.Y > 11 then d.CFrame += V(0, LIFT, 0); d:SetAttribute("Lifted", true) end end end
end
-- the jug stands off the line from s27's lens to the girl's face
do local D5 = WK.Interiors.Dining5; local jug = D5:FindFirstChild("Jug", true); local to = Wp(-22.8, 128.0); local mv = V(to.X - jug.Position.X, 0, to.Z - jug.Position.Z)   -- absolute: safe to run twice
  for _, d in D5:GetDescendants() do if d:IsA("BasePart") and d.Name:match("^Jug") then d.CFrame += mv end end end
-- the leaves that grew out of the bakery's stone step stand at its foot, among the flowers: the widow stands on that step (absolute: safe to run twice)
do for _, d in WK.Dress1.P2:GetChildren() do if d:IsA("BasePart") and d.Name == "Tuft" then local p0 = stamp(d, "P0", d.Position); local x, z = 52000 - p0.X, p0.Z
  if x > 14.1 and x < 15.9 and z > 10.1 and z < 15.1 then d.CFrame = d.CFrame.Rotation + V(52000 - (13.0 + (x - 14.1) * 0.5), p0.Y, p0.Z) end end end end
-- the flowers left at the baker's door are a month old: dried brown, the candles burnt out. They lie ON the step (they were set 0.38 above it), and the south candle stands clear of the crate (absolute: safe to run twice)
do for _, d in WK.Dress1.P2:GetChildren() do local n = d.Name
  if d:IsA("BasePart") and (n == "Flower" or n == "Stem" or n == "Candle" or n == "CandleFlame" or n == "Card") then
    local p0 = stamp(d, "P0", d.Position); local c0 = stamp(d, "C0", d.Color); local z = p0.Z
    if (n == "Candle" or n == "CandleFlame") and z < 12 then z = 11.9 end
    d.CFrame = d.CFrame.Rotation + V(p0.X, p0.Y - 0.38, z)
    if n == "Flower" or n == "Stem" then d.Transparency = 1   -- up close the heads are balls of wool: only the jar of dead flowers is left at the door
    elseif n == "CandleFlame" then d.Transparency = 1; for _, l in d:GetChildren() do if l:IsA("Light") then l.Enabled = false end end end
  end end end
-- number 5 at supper: nobody in the room ever looks round
local function family(T)
  local o = T >= c(27) and T < c(28); local th = o and 8 * math.sin((T - c(27)) * 13) or 0       -- seen from outside (s27): he throws both arms up mid-story, she turns to him
  local function s(who, x, z, tx, tz, Pz) local r = actor(who); sit(r, 52000 - x, ground(52000 - x, z, 13.5), z, 52000 - tx, tz, T); Pz.RL, Pz.LL = 88, 88; pose(r, Pz); return r end
  local a = s("Kid5a", -18.95, 129.2, -21.9, 129.2, { RA = { 58 + 34 * pulse(T, c(26) + 0.2, 0.16, c(28), 0.2), -8 }, LA = { 40, -10 }, HT = -26 + 14 * nz(T, 1.6, 2), HU = 4 + 5 * nz(T, 3, 5), BT = -8 })
  if o then pose(a, { RA = { 150 + th, 14 }, LA = { 150 - th, 14 }, HT = 48, HU = 4, BT = -6, RL = 88, LL = 88 }) end
  local b = s("Kid5b", -18.95, 125.6, -21.9, 125.6, { RA = { 50, -6 }, LA = { 66 + 22 * nz(T, 3.4, 8), -14 }, HT = -22 + 10 * nz(T, 1.9, 3), HU = 6 + 6 * nz(T, 3.3, 6), BT = 10 })
  if o then pose(b, { RA = { 50, -6 }, LA = { 84 + th, -10 }, HT = -58, HU = 6 + 0.4 * th, BT = 8, RL = 88, LL = 88 }) end
  face(b, "Nate", talk(T, c(26), c(28), "happy", "happy_talk_1"))
  s("Dad5", -21.9, 132.4, -21.9, 127.4, { RA = { 62 + 13 * math.sin(T * 11), -14 }, LA = { 56, -12 }, BF = -8, HU = -8 })                          -- carving
  s("Mum5", -21.9, 122.6, -21.9, 127.4, { RA = { 66 + 12 * up(T, c(26) + 0.15, 0.3), -10 }, LA = { 48, -8 }, HT = 16, HU = 2 }); pose(actor("Mum5"), { RL = 80, LL = 80 })                        -- passing the bread
  local g = stand("Gran5", -25.4, 124.6, 40); clip(g, "talking_general", T + 1.2); pose(g, { HU = 8 + 6 * nz(T, 4, 1), BF = 3 * nz(T, 4, 1) })             -- laughing by the fire
  return a, b
end
-- a lens set off a mark: o = { x, z, y = floor, a = the way the person faces, yaw = lens off their front (+ = their left), h = frame height, f = fov,
--   lens, aim = heights over the feet, s = scale, push (minus = pull), side = aim shift to the lens's right, roll, hand }
local function onto(o, u, T)
  local s = o.s or 0.86; local d = o.h / (2 * math.tan(rad(o.f) / 2)); local a = rad(o.a + o.yaw)
  local l = Wp(o.x, o.z, o.y + o.aim * s); local p = Wp(o.x + math.cos(a) * d, o.z + math.sin(a) * d, o.y + (o.lens or o.aim) * s)
  local rt = (l - p):Cross(Vector3.yAxis).Unit * (o.side or 0); l = l + rt
  return shotCam(p, p + (l - p) * (o.push or 0.12), l, l, u, T, o.hand or 0.3, o.roll), o.f
end
local function path(p0, l0, f, push, u, T, roll, p1, l1) return shotCam(p0, p1 or (p0 + ((l1 or l0) - p0) * push), l0, l1 or l0, u, T, 0.3, roll), f end

local function capProp() return prop("CapB", function() local m = Instance.new("Model"); local h = CAST.Pike["Accessory (default)"].Handle:Clone(); for _, d in h:GetChildren() do if d:IsA("JointInstance") or d:IsA("WeldConstraint") or d:IsA("Attachment") then d:Destroy() end end; h.Parent = m; m:SetAttribute("Off", CAST.Pike.Head.CFrame:ToObjectSpace(h.CFrame)); m.PrimaryPart = h; h.Size = h.Size * 0.95; return m end) end
---------------------------------------------------------------- shots
local MOOD = {}
local function sh(k, mood, name, fn) MOOD[k] = mood; shot(k, "s" .. k .. " " .. name, function(t, u, d, T) world(T); return fn(t, u, d, T) end); S[#S].mood = mood end

-- KITCHEN, night
local MX, MZ = -19.7, 147.6
sh(8, "kitchen", "mum didn't cry", function(t, u, d, T)
  local k = ease(t / 0.72); local x, z = lerp(-20.9, MX, k), lerp(150.4, MZ, k)
  local m = stand("Mum", x, z, alerp(ang(-20.9, 150.4, MX, MZ), 0, up(t, 0.5, 0.3)))
  if t < 0.74 then gait(m, "walk", T, { rate = 1.3, k = 1 - up(t, 0.6, 0.14) }) else clip(m, "breathing_idle", T); pose(m, { RA = { 48 * up(t, 0.72, 0.18), -24 }, LA = { 48 * up(t, 0.72, 0.18), 22 }, HU = -10 * up(t, 0.72, 0.18) }) end
  face(m, "Mom", "sad2")
  boyAt(-18.4, 153.2, ang(-18.4, 153.2, x, z), nil, "worry", { HU = 6, RA = { 8, 4 }, LA = { 8 + 60 * up(t, 0.2, 0.3), 14 } }, T)
  return path(Wp(-26.9, 153.7, 13.6), Wp(-19.3, 151.0, 12.5), 56, 0, u, T, nil, Wp(-26.0, 153.2, 13.5), Wp(-19.4, 148.6, 12.5))   -- the lens goes with her to the counter: she is whole in the last frame
end)
local function counterHands(t, T, tremble, press, extraR)
  local q = tremble * 5 * nz(T, 21, 3.3)
  return { RA = { lerp(44, 34, press) + q + (extraR or 0), lerp(-26, -14, press) + tremble * 3 * nz(T, 17, 8) }, LA = { lerp(44, 34, press) - q, lerp(24, 16, press) + tremble * 3 * nz(T, 19, 1) }, HU = -14 - 6 * press, BF = -4 - 5 * press }
end
local function counterCam(u, T) return path(Wp(-17.25, 144.95, 13.7), Wp(-18.85, 147.8, 12.55), 60, 0.10, u, T) end
sh(9, "kitchen", "packing my lunch", function(t, u, d, T)
  local press = pulse(t, 0.8, 0.12, 1.35, 0.15); local tremble = 1 - up(t, 0.78, 0.08)
  local reach = pulse(t, 1.4, 0.14, 1.72, 0.1); local shut = up(t, 1.72, 0.16)
  lunch(shut, up(t, 1.48, 0.24))
  local Pz = counterHands(t, T, tremble, press); Pz.LA[1] += 14 * reach + 16 * pulse(t, 1.7, 0.1, 1.9, 0.1); Pz.LA[2] += 10 * reach
  Pz.BF += 3 * pulse(t, 1.1, 0.12, 1.3, 0.16)                              -- one breath
  mumAt(MX, MZ, 0, nil, "sad2", Pz, T)
  key(1, Wp(-16.6, 144.6, 15.4), Wp(-19, 147.6, 12.6), 1.6, WARMK, 80); return counterCam(u, T)
end)
sh(10, "kitchen", "bed, love", function(t, u, d, T)
  local Pz = counterHands(t, T, 0.25, 0); Pz.LA = { 30 + 14 * pulse(t, 0, 0.12, 0.42, 0.15), -4 }
  mumAt(MX, MZ, 0, nil, talk(T, T - t, T - t + 0.55, "sad2", "sad_talk_1"), Pz, T)
  local back = up(t, 0.42, 0.24)
  boyAt(-18.9 + 0.5 * back, 153.0 + 0.5 * back, ang(-18.9, 153, MX, MZ), nil, "hurt", { HU = 4 - 14 * up(t, 0.3, 0.2), RL = -16 * math.sin(math.pi * back), LL = 14 * math.sin(math.pi * back) }, T)
  return path(Wp(-21.7, 144.9, 13.9), Wp(-18.8, 153.2, 12.35), 32, 0.12, u, T)
end)

-- THE BAKERY, a month dead
local function widow(x, z, a, Pz, T, y) local w = stand("Widow", x, z, a, y); w:SetAttribute("FloorY", y or ground(52000 - x, z, 14)); clip(w, "breathing_idle", T); pose(w, Pz); return w end
local function sweepPose(T, k) local s = math.sin(T * 5.2) * k; return { RA = { 52 + 12 * s, -22 }, LA = { 38 + 12 * s, -26 }, BF = -12, BT = 14 * s, HU = -16 }, s end
local function broomIn(w, sw, at)   -- its straw on the ground in front of her (or at the spot given), its stick through her hands
  local b = prop("Broom", function() local m = SS.SL_Gen.Broom:Clone(); m:ScaleTo(1.75); local cf, z = m:GetBoundingBox()
    local st = Instance.new("Part"); st.Name = "Stick"; st.Shape = Enum.PartType.Cylinder; st.Size = V(3.7, 0.16, 0.16); st.Color = Color3.fromRGB(196, 152, 96); st.Material = Enum.Material.Wood; st.CFrame = cf * CFrame.new(0, 1.9, 0) * CFrame.Angles(0, 0, rad(90)); st.Parent = m
    m.PrimaryPart = nil; m.WorldPivot = cf * CFrame.new(0, -z.Y / 2 + 2.5, 0); return m end); after(function()
    local rt = w.HumanoidRootPart.CFrame; local hand = Act.handsCF(w, 0).Position; local foot = hand + rt.LookVector * 0.9 + rt.RightVector * sw * 0.05; foot = at or V(foot.X, w:GetAttribute("FloorY") + 0.04, foot.Z)
    local up2 = (hand - foot).Unit; local cf = CFrame.fromMatrix(foot + up2 * 2.5, rt.RightVector, up2); b:PivotTo(cf) end) end
-- an upturned bread crate by the door, and on it the jar of flowers: a month dead, so the picture on the mesh is browned (a MeshPart will not take a tint, a SpecialMesh will)
local function crate() return prop("Crate", function() local m = Instance.new("Model")
    local function pt(sz, cf, col) local d = Instance.new("Part"); d.Size = sz; d.CFrame = cf; d.Color = col; d.Material = Enum.Material.Wood; d.Parent = m end
    local dk, lt = Color3.fromRGB(70, 52, 38), Color3.fromRGB(146, 114, 78)
    pt(V(1.0, 1.1, 1.4), CFrame.new(0, 0.55, 0), dk)
    for i = 0, 2 do pt(V(1.12, 0.26, 1.52), CFrame.new(0, 0.16 + i * 0.4, 0), lt) end
    for _, s in { -1, 1 } do for _, q in { -1, 1 } do pt(V(0.16, 1.16, 0.16), CFrame.new(s * 0.52, 0.58, q * 0.72), lt) end end
    pt(V(1.12, 0.1, 1.52), CFrame.new(0, 1.15, 0), lt); m.WorldPivot = CFrame.new(); return m end) end
local function flowers()
  crate():PivotTo(CFrame.new(Wp(14.95, 10.8, 2.45)))
  local m = prop("Flowers", function() local src = SS.SL_Gen.DeadFlowers:FindFirstChildWhichIsA("MeshPart", true); local p = Instance.new("Part"); p.Size = src.Size
    local sm = Instance.new("SpecialMesh"); sm.MeshType = Enum.MeshType.FileMesh; sm.MeshId = src.MeshId; sm.TextureId = src.TextureID; sm.Scale = src.Size / src.MeshSize; sm.VertexColor = Vector3.new(0.6, 0.47, 0.34); sm.Parent = p
    local m = Instance.new("Model"); p.Parent = m; m.PrimaryPart = p; return m end)
  m:PivotTo(CFrame.new(Wp(14.95, 10.8, 2.45 + 1.2 + 0.85)))
end
sh(11, "wick", "the baker's light", function(t, u, d, T)   -- from up the road: the dead lamp top left, the whole sign, the CLOSED card clear of her; she sweeps by the crate of dead flowers, stops, leans on the broom
  flowers(); local lean = up(t, 0.62, 0.2); local Pz = sweepPose(T, 1 - lean); Pz.HU = -16 + 8 * lean; Pz.BF = -12 - 6 * lean
  broomIn(widow(14.2, 8.7, 150, Pz, T), 14 * math.sin(T * 5.2) * (1 - lean))
  key(1, Wp(6, 14, 12), Wp(14.4, 9.5, 5), 2.0, COLDK)
  return path(Wp(-8, 22, 4.2), Wp(15.1, 11.2, 9.2), 60, 0.12, u, T)
end)
sh(12, "wick", "last month", function(t, u, d, T)   -- from the road, low: the jar of dead flowers on its crate, the CLOSED card over it, dried bunches along the step; her broom comes along the wall and goes round the crate's corner, only her arm and hands in frame; a petal lifts
  flowers(); local r = ease(clamp(t / 0.62))
  local w = widow(13.12, 6.9, 66.4, { RA = { 50 + 10 * r, -22 }, LA = { 40 + 14 * r, -26 }, BF = -8, BT = -14 + 26 * r, HU = -16 }, T)
  local a0, a1, a2 = Wp(14.9, 9.2, 2.04), Wp(14.0, 9.2, 2.04), Wp(13.45, 10.0, 2.04)
  broomIn(w, 0, a0:Lerp(a1, r):Lerp(a1:Lerp(a2, r), r)); key(1, Wp(7, 7, 10), Wp(15.0, 10.8, 4.4), 2.4, COLDK)
  local q = P:FindFirstChild("Petal"); if not q then q = Instance.new("Part"); q.Name = "Petal"; q.Color = Color3.fromRGB(150, 104, 84); q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.Parent = P end
  local k = clamp((t - 0.42) / 0.36); q.Size = V(0.26, 0.02, 0.18); q.CFrame = CFrame.new(Wp(14.7 - 1.3 * k, 10.7 + 0.5 * k, 5.0 + 0.5 * math.sin(k * 2.4) - 0.25 * k)) * CFrame.Angles(k * 5, k * 3, 0)
  return path(Wp(6.5, 7.2, 3.7), Wp(14.87, 10.41, 3.0), 58, 0.07, u, T)
end)
sh(13, "wick", "gone by sunrise", function(t, u, d, T)   -- along the bakery front, over the candles and flowers on its step: she looks up past us at the dead lamp, lets her head sink, and turns her back on it
  flowers(); local dn = up(t, 0.5, 0.35); local tn = up(t, 0.62, 0.5)
  local w = widow(13.6, 8.8, alerp(ang(13.6, 8.8, 10, 18), 196, tn), { HU = 24 - 42 * dn, HT = 10 * tn, RA = { 46, -20 }, LA = { 34, -24 }, BF = -3 - 7 * dn, DY = -0.05 * dn }, T)
  broomIn(w, 0); key(1, Wp(8.5, 15.5, 10.5), Wp(13.6, 8.8, 5.6), 2.2, COLDK)
  return path(Wp(14.8, 16.8, 5.2), Wp(13.6, 8.8, 5.0), 52, 0.14, u, T)
end)

-- THE RUN
sh(14, "wick", "I ran to find", function(t, u, d, T)
  door(1e3); local x = lerp(-14.4, -5.6, u); local g0 = math.max(ground(52000 - x, 153.2, 14), 8); local hop = t < 0.25 and 1.5 * (1 - (t / 0.25) ^ 2) or 0
  local b = stand("Boy", x, 153.2 - 0.9 * u, -6, math.min(g0, 9.4) + hop); gait(b, "run", T, { ph = 0.2 }); face(b, "Eli", "strain")
  return path(Wp(-1.2, 149.4, 11.4), Wp(-12.6, 153.2, 11.2), 50, 0, u, T, 4, Wp(-0.6, 149.8, 11.0), Wp(-6.4, 152.5, 11.2))
end)
sh(15, "wick", "the lamplighter", function(t, u, d, T)
  local b = stand("Boy", 0.4, 171 + 11.5 * t, 90); gait(b, "run", T); face(b, "Eli", "strain")
  return path(Wp(2.4, 153.2, 11.6), Wp(-0.8, 200, 19.5), 54, 0, u, T, nil, Wp(2.0, 160.0, 11.7), Wp(-0.8, 204, 19.8))
end)
sh(16, "wick", "mr pike's ladder", function(t, u, d, T)   -- he skids to a stop leaning back, one arm out; then his eyes go up the ladder (its foot at the right edge, no post behind his head)
  door(1e3); local k = 1 - (1 - clamp(t / 0.42)) ^ 2; local b = stand("Boy", -5.0, lerp(140.6, 144.4, k), 92)
  if t < 0.2 then gait(b, "run", T) else clip(b, "breathing_idle", T); local s = 1 - up(t, 0.36, 0.2); local lk = up(t, 0.52, 0.18)
    pose(b, { RL = 36 * s, LL = -10 * s, BF = 16 * s - 5 * (1 - s) - 3 * math.abs(nz(T, 5, 2)), DY = -0.1 * s, LA = { 24, 30 + 44 * s }, RA = { 8 - 26 * s, 8 }, HU = 4 + 24 * lk, HT = 30 * lk }) end
  face(b, "Eli", "alarm")
  return path(Wp(0.6, 151.6, 12.1), Wp(-5.9, 145.2, 11.8), 52, 0.12, u, T)
end)
sh(17, "wick", "leaning on our post", function(t, u, d, T)
  door(1e3); onPost(1.4 * math.sin((t - 0.7) * 9) * pulse(t, 0.72, 0.05, 0.95, 0.25))
  local k = ease(t / 0.75); local b = stand("Boy", lerp(-4.2, -6.4, k), lerp(143.6, 145.2, k), alerp(140, 120, k)); if t < 0.75 then gait(b, "walk", T, { k = 1 - up(t, 0.6, 0.15) }) else clip(b, "breathing_idle", T) end
  pose(b, { HU = 14 + 18 * k }, true); face(b, "Eli", "awe")
  return path(Wp(3.4, 129.6, 10.8), Wp(-8.2, 147.0, 16.0), 66, 0.12, u, T)
end)
sh(18, "wick", "never leaves his ladder", function(t, u, d, T)
  door(1e3); onPost(1.6 * math.sin(t * 6.5) * (1 - 0.5 * u)); local look = 58 * pulse(t, 0.55, 0.12, 0.8, 0.12) - 58 * up(t, 0.84, 0.13)
  boyAt(-5.5, 145.4, 118, nil, "worry", { RA = { 96 * up(t, 0.05, 0.2), 6 }, HT = look, HU = 12 * (1 - up(t, 0.5, 0.1)), BT = look * 0.25 }, T)
  return path(Wp(-0.7, 150.2, 12.6), Wp(-6.2, 145.7, 12.2), 44, 0.14, u, T)
end)
sh(19, "wick", "his shed door", function(t, u, d, T)
  local z = lerp(224.5, 232.5, 1 - (1 - clamp(t / 0.95)) ^ 1.6); local b = stand("Boy", 0.6, z, 94); if t < 0.9 then gait(b, "run", T, { k = 1 - 0.7 * up(t, 0.6, 0.3) }) else clip(b, "breathing_idle", T) end
  face(b, "Eli", "worry"); worksDoors(0.14, 0.05); key(1, Wp(5, 222, 23), Wp(0.6, 232, 17), 3, WARMK)
  return path(Wp(5.4, 211.5, 16.2), Wp(-1.2, 240, 22.4), 58, 0.12, u, T)
end)
sh(20, "hall", "was open", function(t, u, d, T)   -- from inside: a slice of him in the gap, his left hand flat on the leaf; it swings and he leans in after it, his head tipping back
  local k = up(t, 0.1, 0.36); worksDoors(0.42 + 0.58 * k, 0.3 + 0.2 * k); local s = up(t, 0.34, 0.3)
  local b = stand("Boy", lerp(-1.7, -1.9, s), lerp(240.5, 241.3, s), 90, 15.3 + 0.12 * s); clip(b, "breathing_idle", T)
  pose(b, { LA = { 88, lerp(-33, 27, k) }, RA = { 14, 6 }, BF = -15 * s, HU = 4 + 24 * s, RL = -16 * math.sin(s * 3.1), LL = 12 * s }); face(b, "Eli", t < 0.42 and "worry" or "awe")
  key(1, Wp(-1, 246.5, 24), Wp(-1.8, 241.0, 18.6), 1.0 + 1.8 * k, WARMK, 30)
  return path(Wp(0.9, 248.9, 18.3), Wp(-1.5, 240.9, 18.2), 48, 0, u, T, nil, Wp(0.2, 247.8, 18.3))
end)

-- THE HALL
sh(21, "hall", "wall of switches", function(t, u, d, T)
  pikeSit(T); local k = (ease(t / 0.55) + ease((t - 0.6) / 0.5)) / 2; local b = stand("Boy", -1, lerp(249.2, 252.2, k), 90, FH)
  gait(b, "walk", t, { rate = 0.95, ph = 0, k = 1 - up(t, 0.95, 0.2) }); pose(b, { HU = 6 + 30 * k }, true); face(b, "Eli", "awe")
  return path(Wp(-1, 237.6, 18.4), Wp(-1, 256, 21.6), 64, 0, u, T, nil, Wp(-1, 234.2, 19.1), Wp(-1, 256, 22.6))
end)
sh(22, "hall", "one for every house", function(t, u, d, T)   -- he comes along the row toward the lens; the plates between us read 4, 5, 6; at 1.1 his eyes jump ahead, to the lens side: the shot ends on his face
  boyAt(lerp(-7.9, -7.1, u), 254.7, 90, FH, "awe", { HT = -40 - 22 * up(t, 1.0, 0.2), HU = 3 + 3 * nz(T, 3, 1), RA = { 40, 0 }, RL = 9 * math.sin(t * 6), LL = -9 * math.sin(t * 6) }, T)
  return path(Wp(-2.6, 254.8, 19.7), Wp(-7.6, 255.1, 19.15), 40, 0, u, T, nil, Wp(-2.55, 254.8, 19.7), Wp(-6.8, 255.05, 19.15))
end)
sh(23, "hall", "ours was down", function(t, u, d, T)   -- from knee height straight in front of 7, looking up: its tag reads clear under the dropped handle, lit bulbs either side; his arm comes along the row from the left and stops dead beside it
  local k = 1 - (1 - clamp(t / 0.28)) ^ 2
  boyAt(lerp(-6.5, -5.58, k), 254.85, 90, FH, "dread", { RA = { 75 + (t > 0.5 and 1.6 * nz(T, 24, 2) or 0), 0 }, HT = -26, HU = -4 }, T)
  key(1, Wp(-4.6, 252.6, 16.0), Wp(-4.4, 255.8, 18.2), 1.5, WARMK, 36)   -- from below: his sleeve reads as his brown coat, not a black slab
  return path(Wp(-3.5, 253.4, 16.1), Wp(-3.5, 256.83, 19.05), 50, 0, u, T, nil, Wp(-3.5, 253.9, 16.1))
end)
sh(24, "hall", "I pushed it up", function(t, u, d, T)   -- along the wall from the far side: his far hand under the handle and his whole body behind it, his face clear above the row; CLACK and the bulb's light lands on him
  local g = up(t, 0.16, 0.2); local on = up(t, 0.4, 0.06)
  boyAt(-3.01, 254.65, 62, FH + 0.28 * g, t < 0.42 and "strain" or "glad", { LA = { 80.5 + 23.5 * g, 0 }, RA = { -8 - 26 * g, 10 }, BF = -3, HU = 2 + 12 * g, HT = -22, RL = -10 * g, LL = 6 }, T)
  key(1, Wp(-3.3, 256.6, 19.6), Wp(-2.98, 254.8, 19.4), 2.6 * on, WARMK, 80)
  return path(Wp(6.2, 256.0, 18.34), Wp(-3.3, 255.5, 18.5), 50, 0.25, u, T, 3)
end)
local YX, YZ, YARD = -0.6, 232.4, 14.8   -- his mark out in the yard, seen through the works door
local function flare7(a, b)   -- lamp 7's head is 25 px from the works door: a soft ball of its light for the moment it catches
  local dark = a <= 0.01 and b < 0; if dark then a = 1.9 else a = a * 1.35 end; b = 0
  for i, sz in { a, b } do local n = i == 1 and "Flare7" or "Flare7b"; local q = P:FindFirstChild(n)
    if not q then q = Instance.new("Part"); q.Name = n; q.Shape = Enum.PartType.Ball; q.Material = Enum.Material.Neon; q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.CastShadow = false; q.Parent = P end
    q.Color = dark and Color3.fromRGB(22, 21, 27) or i == 1 and Color3.fromRGB(255, 226, 170) or Color3.fromRGB(255, 196, 120); q.Transparency = i == 1 and 0.05 or 0.88; q.Size = V(sz, sz, sz); q.Position = sz > 0.05 and Wp(-10, 147.2, 21.2) or V(0, -900, 0) end
end
sh(25, "wick", "our light came on", function(t, u, d, T)   -- from the hall floor, out through the door: he runs out into the yard; far down the hill beside his head the dark lamp flickers and blooms on; he jumps, fist up, and turns half back, grinning
  local h = pulse(t, 0.72, 0.1, 0.9, 0.16); local g = up(t, 0.64, 0.14); local tn = up(t, 0.74, 0.26); local run = 1 - up(t, 0, 0.36)
  local b = stand("Boy", YX, YZ + 6.0 * run, -90 - 118 * tn, YARD + 0.9 * h); if t < 0.36 then gait(b, "run", T, { k = run }) else clip(b, "breathing_idle", T) end
  pose(b, { LA = { 16 + 152 * g, 10 }, RA = { 10, 6 }, HU = 8 + 6 * g - 8 * tn, HT = -44 * tn, RL = -26 * h, LL = 30 * h }, t < 0.36); face(b, "Eli", t < 0.6 and "worry" or "grin")
  key(1, Wp(-5, 239, 21), Wp(YX, YZ, 17.4), 1.5, WARMK, 40)
  local e = math.exp(-math.max(t - 0.6, 0) / 0.2); local fl = t < 0.4 and 0 or (t < 0.6 and 0.5 + 0.5 * math.abs(nz(T, 31, 3)) or 1)
  flare7(t < 0.6 and (fl > 0.62 and fl or 0) or 1.3 + 1.3 * e, t < 0.6 and -1 or 1)
  return path(Wp(-1.0, 251.0, 18.42), Wp(-1.0, 198.4, 18.42), 58, 0, u, T, nil, Wp(-1.0, 248.8, 18.42))
end)
sh(26, "dinner", "then next door's", function(t, u, d, T)   -- 26 and 27 swapped from the plan 2026-12-25: lamp 5 hangs too high to be seen from any seat at the table
  family(T)
  return path(Wp(-26.4, 132.6, 15.0), Wp(-19.76, 128.14, 13.8), 54, 0.08, u, T)
end)
sh(27, "wick", "went out", function(t, u, d, T)                    -- from the road, looking up: the lamp dies over their bright window, not one head turns
  family(T); walkers(T - c(27) + 2, 158, 1); key(1, Wp(-14.6, 127.4, 16.0), Wp(-19.4, 127.4, 14.6), 3.2, WARMK, 110)
  return path(Wp(-1.6, 132.6, 16.4), Wp(-12.6, 127.3, 17.9), 64, 0.06, u, T)
end)
sh(28, "hall", "pulled it back down", function(t, u, d, T)
  pikeSit(T); local g = up(t, 0.08, 0.12); local off = up(t, 0.34, 0.1); local st = (ease((t - 0.42) / 0.26) + ease((t - 0.7) / 0.26)) / 2; local w = up(t, 0.98, 0.12)
  boyAt(-3.5, lerp(255.1, 252.6, st), 90 - 66 * st, FH, "alarm", { RA = { lerp(lerp(118, 70, g), 62, off) - 30 * w, lerp(-34, 30, off) - 26 * w }, LA = { lerp(lerp(118, 70, g), 62, off) - 30 * w, lerp(-34, 30, off) - 26 * w }, BF = -14 * g + 20 * off - 4 * st,
    RL = 24 * math.sin(st * 9), LL = -24 * math.sin(st * 9), HU = 2 }, T)
  local l = Wp(-3.0, 253.9, 18.1); local p1 = Wp(5.2, 252.4, 18.9)
  return path(p1 + (l - p1) * 0.25, l, 52, 0, u, T, -3, p1)
end)
sh(29, "hall", "doesn't work like that", function(t, u, d, T)   -- the corner behind him is unlit: a mug steams in it, in one hand, in a small pool of light. His shoulders jump, he spins to the voice and backs off; the lens swings past him to the mug
  darkHall(1, 0.3, DARKA); local p = pikeSit(T, talk(T, T - t + 0.1, T - t + 1.1, "tired", "tired_talk"), { RA = { 67, -10 } }); mugInHand(p)
  key(1, Wp(-9.2, 248.6, 21.5), Wp(-8.95, 245.0, 18.5), 1.6, WARMK, 16)
  local j = pulse(t, 0.18, 0.06, 0.32, 0.12); local k = up(t, 0.5, 0.34); local bk = up(t, 0.82, 0.4)
  boyAt(-3.2, 252.4, alerp(24, -131, k), FH, "alarm", { HOP = 0.22 * j, BF = 6 * j + 5 * bk, RA = { 14 + 30 * k - 34 * bk, 12 - 8 * k }, LA = { 14 - 8 * k, 8 - 5 * k }, HU = 4, RL = -20 * math.sin(bk * 3.1), LL = 20 * math.sin(bk * 3.1) }, T)
  key(2, Wp(1.0, 255.6, 19.6), Wp(-3.2, 252.4, 19.1 - 0.9 * k), 0.9 + 1.5 * k, WARMK, 16 + 30 * k)
  return path(Wp(1.6, 254.0, 18.7), Wp(-4.6, 251.6, 19.1), 50, 0, u, T, nil, Wp(1.3, 253.2, 18.8), Wp(-6.07, 249.6, 18.8))
end)
sh(30, "hall", "mr pike was sitting", function(t, u, d, T)   -- only his hand and the mug are lit, low in his lap; a small lift, and the stove's light finds his moustache and glasses
  local k = up(t, 0.2, 0.26); local f = up(t, 0.42, 0.22); darkHall(1, 0.3 + 0.9 * f, DARKA)
  local p = pikeSit(T, "tired", { RA = { 67 + 13 * k, -10 }, HU = -8 + 12 * k, BF = 2 * k }); mugInHand(p)
  key(1, Wp(-9.2, 248.6, 21.5), Wp(-8.95, 245.0, 18.5 + 0.5 * k), 1.6, WARMK, 16)
  key(2, Wp(-10.1, 250.3, 16.7), Wp(-10.2, 244.0, 20.0), 2.2 * f, Color3.fromRGB(255, 150, 90), 34)
  return path(Wp(-7.0, 250.9, 19.7), Wp(-9.9, 244.3, 19.45), 52, 0.14, u, T)
end)
local BX, BZ = -5.6, 250.6                                               -- where he stands while the old man talks
sh(31, "hall", "in the dark behind me", function(t, u, d, T)   -- low over the workbench, between two lamp heads: the boy lit by the wall, small, his back to us; the old man in the unlit half, setting his mug down on the chair arm
  darkHall(0.9, 0.9, Color3.fromRGB(78, 74, 86)); local dn = up(t, 0.08, 0.3); local k = up(t, 0.5, 0.3)
  local p = pikeSit(T, "tired", { RA = { 70 - 30 * dn - 6 * k, -10 + 14 * k } }); STEAMFX.Enabled = false; STEAMFX:Clear()
  after(function() mugTo(mugCF(p):Lerp(ARMTOP, k)) end)
  key(1, Wp(-9.2, 248.6, 21.5), Wp(-9.3, 244.8, 18.6), 1.4, WARMK, 24); key(2, Wp(-10.1, 250.3, 16.7), Wp(-10.2, 244.0, 20.0), 1.4, Color3.fromRGB(255, 150, 90), 34)
  boyAt(BX + 0.4 * up(t, 0.1, 0.3), BZ, ang(BX, BZ, SX, SZ), FH, "alarm", { RA = { 14, 8 }, LA = { 14, 8 }, BF = 2, HU = 4 }, T)
  key(3, Wp(-3.5, 253.5, 25), Wp(BX, BZ, 17.4), 2.6, WARMK, 46); key(4, Wp(12.6, 249.4, 20.8), Wp(8.8, 247.2, 17.8), 1.5, WARMK, 60)   -- the boy's lit half; the bench under the lens reads as a bench
  return path(Wp(10.5, 247.1, 18.9), Wp(-7.5, 248.2, 19.2), 66, 0, u, T, nil, Wp(10.12, 247.1, 18.9))
end)
sh(32, "hall", "one has to be dark", function(t, u, d, T)
  darkHall(1); mugOnArm(); local k = up(t, 0.02, 0.14); pikeSit(T, talk(T, T - t, T - t + 0.9, "tired", "tired_talk"), { RA = { 44 + 20 * k, 14 }, HU = -4 + 6 * nz(T, 2.4, 4), HT = -16, BF = -5 * k })
  key(1, Wp(-10.1, 250.3, 16.7), Wp(-10.2, 244.0, 20.0), 2.2, Color3.fromRGB(255, 150, 90), 34); key(2, Wp(-5.6, 249.6, 21.0), Wp(-10.2, 244.0, 20.0), 0.5, WARMK, 30)
  return path(Wp(-6.3, 250.6, 20.2), Wp(-9.9, 243.9, 20.0), 36, 0.14, u, T)
end)
sh(33, "hall", "by morning, son", function(t, u, d, T)   -- from the old man's side: the tally board DARK BY MORNING over the boy's shoulder; he shakes his head once, and his eyes start round to it
  darkHall(0.6); mugOnArm(); pikeSit(T, "tired", { HU = 2 })
  boyAt(-8.7, 250.8, -102, FH, "dread", { HT = 20 * math.sin(clamp((t - 0.38) / 0.4) * 6.28) - 22 * up(t, 0.84, 0.18), HU = 6 + 4 * up(t, 0.84, 0.18), RA = { 12, 6 }, LA = { 12, 6 } }, T)
  key(1, Wp(-6.0, 246.0, 20.5), Wp(-8.7, 250.8, 19.2), 1.3, WARMK, 30)
  return path(Wp(-7.0, 244.4, 18.4), Wp(-9.74, 251.92, 19.38), 50, 0.10, u, T)
end)
sh(34, "hall", "any house you like", function(t, u, d, T)   -- from the wall itself: the old man nods at it from the dark, and the boy turns, head first, to face all of it
  darkHall(0.85); mugOnArm(); local n = pulse(t, 0.05, 0.12, 0.28, 0.2)
  pikeSit(T, talk(T, T - t, T - t + 1.0, "tired", "tired_talk"), { HU = -12 * n + 6 * up(t, 0.3, 0.2), RA = { 44 + 40 * up(t, 0.08, 0.2) * (1 - up(t, 0.75, 0.3)), 6 } })
  key(2, Wp(-9.0, 248.8, 21.5), Wp(-10.2, 244.2, 19.3), 1.3, WARMK, 24)
  local hd = up(t, 0.28, 0.3); local k = up(t, 0.6, 0.5)
  boyAt(-7.0, 251.2, alerp(247, 90, k), FH, "dread", { HT = -62 * hd * (1 - k) - 14 * k, HU = 3 + 9 * k, RA = { 10, 6 }, LA = { 10, 6 }, RL = 12 * math.sin(k * 6.28), LL = -12 * math.sin(k * 6.28) }, T)
  key(1, Wp(-4.2, 256.3, 20.0), Wp(-7.0, 251.2, 19.2), 1.5 * k, WARMK, 44)
  return path(Wp(-1.6, 256.1, 18.2), Wp(-7.7, 248.95, 18.4), 56, 0.12, u, T)
end)
sh(35, "hall", "every switch had a name", function(t, u, d, T)
  local x = 2.0 - 1.1 * (u + 0.12 * math.sin(u * 9)); boyAt(x, 254.95, 90, FH, "dread", { LA = { 80 + 3 * nz(T, 2, 1), 6 }, HT = -34 + 8 * nz(T, 1.5, 7), HU = 2, RL = 8 * math.sin(t * 5), LL = -8 * math.sin(t * 5) }, T)
  return path(Wp(8.0, 254.9, 19.7), Wp(2.0, 255.3, 18.95), 40, 0, u, T, nil, Wp(7.0, 254.9, 19.7), Wp(1.1, 255.3, 18.95))
end)
sh(36, "hall", "even the new baby", function(t, u, d, T)
  local k = up(t, 0, 0.16); boyAt(-2.6, lerp(253.7, 254.05, k), 90, FH, "dread", { RA = { lerp(60, 91, k) + 1.4 * nz(T, 13, 3) + 5 * up(t, 0.55, 0.2), 0 }, HT = -20 }, T)
  return path(Wp(0.7, 253.1, 19.8), Wp(-1.95, 256.2, 18.95), 40, 0.14, u, T)
end)
sh(37, "hall", "at number nine", function(t, u, d, T)
  local away = up(t, 0.42, 0.3); local w = up(t, 0.74, 0.22)
  boyAt(-2.9, 254.6 - 0.3 * away, 78, FH, t < 0.42 and "dread" or "tear", { RA = { lerp(96, 66, away) - 40 * w, lerp(0, 24, away) - 40 * w }, HT = -22 - 12 * away, HU = 2 - 10 * up(t, 0.3, 0.16), BF = 6 * away }, T)
  return path(Wp(1.9, 255.7, 19.7), Wp(-3.0, 254.7, 19.25), 42, 0.12, u, T)
end)
sh(38, "hall", "then I saw one", function(t, u, d, T)
  boyAt(-2.6, 253.2, -20, FH, t < 0.3 and "tear" or "worry", { HU = -16 + 14 * up(t, 0.26, 0.16), HT = 34 - 6 * up(t, 0.1, 0.3) + 14 * up(t, 0.4, 0.2), RA = { 10, 4 }, LA = { 14, 4 } }, T)
  return path(Wp(3.2, 250.6, 19.3), Wp(-2.4, 253.2, 18.9), 38, 0.14, u, T)
end)
sh(39, "hall", "covered in dust", function(t, u, d, T)
  local k = up(t, 0.35, 0.35); boyAt(lerp(5.6, 7.5, k), lerp(253.0, 254.0, k), 48, FH, "worry", { HU = -22, BF = -16 * k, HT = 0, RL = 14 * math.sin(k * 3.1), LL = -14 * math.sin(k * 3.1) }, T)
  puffs(t - 0.72, Wp(9.8, 256.1, 18.3), DUST, 4, 0.5, 0.5, 0.07)
  return path(Wp(10.2, 251.5, 17.9), Wp(9.75, 256.4, 17.7), 46, 0.16, u, T)
end)
local function crouch(T, x, z, a, emo, o, k) k = k or 1; o = o or {}; local Pz = { RL = -58 * k, LL = 62 * k, DY = -0.95 * k, BF = -10 * k }; for n, v in o do Pz[n] = v end; return boyAt(x, z, a, FH, emo, Pz, T) end
sh(40, "hall", "the only one without a name", function(t, u, d, T)   -- he crouches beside it and points: the brass holder where a name goes is empty; at once he looks back over his shoulder into the hall, and holds it
  local f = pulse(t, 0.02, 0.14, 0.3, 0.14); local lk = up(t, 0.36, 0.28)
  crouch(T, 7.1, 254.7, 62 - 62 * lk, "worry", { RA = { 8 + 58 * f, 13 * f }, HT = -70 * lk, HU = -12 + 16 * lk, BT = -45 * lk }, up(t, -0.1, 0.4))
  key(1, Wp(8.4, 254.4, 18.4), Wp(9.8, 256.4, 16.6), 1.5, WARMK, 34); key(2, Wp(5.6, 250.2, 18.6), Wp(7.1, 254.7, 18.3), 1.1 * lk, WARMK, 40)
  return path(Wp(6.5, 247.6, 17.3), Wp(8.37, 255.7, 17.0), 58, 0.18, u, T)
end)
sh(41, "hall", "I thought about", function(t, u, d, T)
  crouch(T, 8.2, 254.6, -28, "numb", { HT = -14, HU = 2 - 10 * up(t, 0.25, 0.3), BF = -10 + 7 * up(t, 0.55, 0.3) })
  return path(Wp(10.5, 250.5, 18.7), Wp(8.2, 254.5, 18.3), 42, 0.12, u, T)
end)
sh(42, "kitchen", "mum's lunchbox", function(t, u, d, T)
  local Pz = counterHands(t, T, 0.5 * (1 - up(t, 0.75, 0.15)), 1, 10 * pulse(t, 0.38, 0.06, 0.48, 0.08)); key(1, Wp(-16.6, 144.6, 15.4), Wp(-19, 147.6, 12.6), 1.6, WARMK, 80); mumAt(MX, MZ, 0, nil, "sad2", Pz, T)
  return counterCam(u, T)
end)
sh(43, "hall", "and I pulled it", function(t, u, d, T)
  local pl = up(t, 0.45, 0.35); oldSwitch(-22 * up(t, 0.72, 0.2)); puffs(t - 0.7, Wp(9.8, 256.0, 18.1), DUST, 7, 0.9, 0.4, 0.08)
  crouch(T, 9.3, 255.0 - 0.35 * pl, 84, "strain", { RA = { 92 - 14 * pl, -20 }, LA = { 92 - 14 * pl, -20 }, BF = -8 + 22 * pl, HU = 4 + 8 * pl, HT = 58 })
  return path(Wp(4.4, 254.2, 18.5), Wp(9.5, 255.35, 17.75), 52, 0.1, u, T, 4)
end)
sh(44, "hall", "click", function(t, u, d, T)
  puffs(t - 0.05, Wp(9.8, 256.0, 17.9), DUST, 8, 2.0, 0.8, 0.09)
  return path(Wp(8.4, 251.2, 17.9), Wp(9.85, 256.5, 17.15), 40, 0.25, u, T)
end)

-- IT WORKED
sh(45, "wick", "our light came on", function(t, u, d, T)
  mumAt(-19.75, 149.4, -20, FK, t < 0.45 and "worried2" or "happy", { HU = 4 + 22 * up(t, 0.24, 0.2), RA = { 46, -10 }, LA = { 46, -6 } }, T); walkers(T - c(45), 158, 1)
  return path(Wp(-0.8, 141.6, 10.8), Wp(-13.0, 147.6, 16.6), 58, 0.12, u, T)
end)
sh(46, "hall", "and stayed on", function(t, u, d, T)
  local r = up(t, 0.95, 0.3); boyAt(-0.8, 240.0, -92, FH, t < 0.95 and "worry" or "smile", { RA = { 30 - 24 * r, -12 + 14 * r }, LA = { 30 - 24 * r, -12 + 14 * r }, HU = 6 + 6 * pulse(t, 1.2, 0.1, 1.4, 0.1), BF = -7 + 9 * r, DY = 0.06 - 0.12 * r }, T)
  return path(Wp(-2.9, 234.4, 19.3), Wp(-0.8, 240.0, 18.75), 40, 0.14, u, T)
end)
sh(47, "wick", "down the street", function(t, u, d, T)   -- the same doorway, and now the whole row burns; a chair creaks behind him and he looks round over his shoulder, still smiling
  local k = up(t, 0.46, 0.32)
  boyAt(YX, YZ, -88 - 100 * k, YARD, "smile", { RA = { 8, 4 }, LA = { 8, 4 }, HU = 5 - 4 * k, HT = -60 * k }, T)
  key(1, Wp(-5, 239, 21), Wp(YX, YZ, 17.4), 1.5, WARMK, 40)
  return path(Wp(-1.0, 251.0, 18.42), Wp(-1.0, 198.4, 18.42), 58, 0, u, T, nil, Wp(-1.0, 248.8, 18.42))
end)
sh(48, "hall", "mr pike's own light", function(t, u, d, T)
  mugOnArm(); local r = up(t, 0.06, 0.4); local w = up(t, 0.5, 0.66); local sy = SEAT.Y - 2.70 + PC:GetAttribute("SeatY") - 1.5 * 1.02
  local p = stand("Pike", lerp(SX, SX + 3.4, w), lerp(SZ + 0.25, SZ + 2.7, r) - 0.4 * w, alerp(90, 0, up(t, 0.42, 0.3)), lerp(sy, FH, r))
  clip(p, "breathing_idle", T); pose(p, { RL = 90 * (1 - r) + 26 * math.sin(w * 6.2), LL = 90 * (1 - r) - 26 * math.sin(w * 6.2), BF = -26 * math.sin(math.pi * r) - 4, RA = { lerp(42, 6, r) + 10 * math.sin(w * 6), 6 }, LA = { lerp(42, 6, r) - 10 * math.sin(w * 6), 6 }, HU = 4 }); face(p, "Pike", "tired")
  return path(Wp(-2.2, 253.2, 19.3), Wp(-8.1, 245.6, 18.4), 52, 0.12, u, T)
end)
local WX, WZ = -9.3, 242.45                                                -- at his window (the chair stands back from it in these three)
sh(49, "wick", "went out", function(t, u, d, T)   -- from down the road: his lamp, and under it his window with him in it. The lamp flashes and dies; the head in the window does not move
  chairShift(3.4); hallLights(0.2, 1, nil, 0.5); pikeAt(WX, WZ, -90, "tired", { HU = 16, RA = { 20, 2 }, LA = { 20, 2 } }, T); puffs(t - 0.5, Wp(-9.8, 236, 29.6), GREY, 4, 0.4, 2, 0.8)
  key(1, Wp(-9.8, 236.3, 28.4), Wp(WX, WZ - 0.2, 20.2), 1.8 * die(T, TPIKE), WARMK, 50); key(2, Wp(6, 214, 24), Wp(-9.6, 240, 21), 0.8, COLDK, 40)
  return path(Wp(3.5, 213.5, 18.7), Wp(-9.12, 238.27, 21.9), 46, 0.14, u, T)
end)
sh(50, "hall", "sixty years", function(t, u, d, T)   -- through his window: he looks up at his own dark lamp, and smiles
  chairShift(3.4); local e = t < 0.3 and "tired" or talk(T, T - t + 0.3, T - t + 0.78, "relief", "relief_talk"); if t > 0.8 then e = "relief_shut" end
  pikeAt(WX, WZ, -90, e, { HU = 10 - 6 * up(t, 0.6, 0.25), BF = 3 - 6 * up(t, 0.55, 0.3), RA = { 8, 2 }, LA = { 8, 2 } }, T)
  key(1, Wp(-6.5, 236.5, 21.5), Wp(WX, WZ, 19.9), 1.4, COLDK, 30)
  return path(Wp(WX + 0.87, 237.5, 19.9), Wp(WX, WZ, 19.42), 43, 0.12, u, T)
end)
sh(51, "hall", "waited for someone", function(t, u, d, T)   -- from the yard, past the window's post: his face behind the glass, three-quarter, his far hand flat on the pane; he says it to the glass and nods
  chairShift(3.4); pikeAt(-9.95, 241.6, -90, talk(T, T - t, T - t + 0.95, "relief", "relief_talk"), { LA = { 100, -36 }, RA = { 8, 2 }, HU = 5 - 9 * pulse(t, 0.5, 0.12, 0.66, 0.14), HT = -12 }, T)
  key(1, Wp(-14.5, 236.0, 22.0), Wp(-10.3, 241.6, 19.9), 1.5, COLDK, 30)
  local a = rad(56); local p0 = Wp(-12.8, 237.4, 19.6); return path(p0, Wp(-12.8 + 5 * math.cos(a), 237.4 + 5 * math.sin(a), 19.55), 50, 0.10, u, T)
end)
sh(52, "hall", "to pull that one", function(t, u, d, T)
  boyAt(-1, 249.2, 214, FH, t < 0.36 and "smile" or "dread", { HT = -64 * pulse(t, 0.72, 0.14, 1.02, 0.14), HU = 4 - 4 * up(t, 0.4, 0.2), BF = 4 * up(t, 0.4, 0.3) }, T)
  return path(Wp(-3.7, 247.0, 19.5), Wp(-1, 249.2, 19.15), 40, 0.12, u, T)
end)
-- THE LADDER
local function ladderIn(r, cf) local l = ladder1(); after(function() l:PivotTo(r.Torso.CFrame * cf) end) end
local CARRY = CFrame.new(1.55, 0.8, -0.72) * CFrame.Angles(0, 0, rad(-32))   -- leaning on his right shoulder, its foot by his left shoe: taller than he is, and his face stays clear of it
-- from level across his chest (k 0, as it is handed to him) to CARRY (k 1): it turns about the point where it crosses his middle, and that point sinks, so no rail ever crosses his face
local function hoist(k) local a = rad(lerp(84, 32, k)); local s = lerp(0.1, 2.92, k); return CFrame.new(s * math.sin(a), lerp(-0.45, -1.68, k) + s * math.cos(a), lerp(-1.0, -0.72, k)) * CFrame.Angles(0, 0, -a) end
local function carryPose(k, o) local Pz = { RA = { lerp(66, 45, k), lerp(-14, 40, k) }, LA = { lerp(66, 45, k), lerp(-14, -40, k) } }; for n, v in o or {} do Pz[n] = v end; return Pz end
sh(53, "hall", "he put the ladder", function(t, u, d, T)   -- as the boy sees it, from the doorway: the old man swings the ladder down level across himself and holds it out, its flat side to us and his face clear above it, the wall of switches behind him
  local k = up(t, 0.04, 0.4); local out = up(t, 0.4, 0.22)
  local p = pikeAt(-0.8, 246.2, -90, "tired", { RA = { 70 + 16 * k + 6 * out, 22 - 30 * k }, LA = { 70 + 16 * k + 6 * out, -22 + 14 * k }, BF = 3 - 5 * out, HU = -4 }, T)
  local a = rad(lerp(40, 84, k)); ladderIn(p, CFrame.new(lerp(0.6, 0, k), lerp(-0.3, -0.6, k), -1.5 - 0.5 * out) * CFrame.Angles(0, 0, -a))
  key(1, Wp(2.5, 241.6, 21.5), Wp(-0.8, 245.4, 18.6), 1.2, WARMK, 40)
  return path(Wp(-0.8, 239.3, 18.3), Wp(-0.8, 246.2, 18.7), 56, 0.10, u, T)
end)
sh(54, "hall", "in my hands", function(t, u, d, T)   -- it lands level in his arms and he dips under it; he shifts a foot and heaves it up against his shoulder. The old man's hands leave it at the right edge and he steps back
  local dip = pulse(t, 0.02, 0.14, 0.4, 0.4); local k = 0.5 * up(t, 0.42, 0.46); local sh2 = math.sin(clamp((t - 0.7) / 0.35) * math.pi)   -- half way up is as far as it gets here: his face stays clear over the rail
  local b = boyAt(0.2 - 0.3 * up(t, 0.7, 0.3), 243.6, lerp(110, 92, up(t, 0.1, 0.5)), FH, t < 1.0 and "strain" or "flat", carryPose(k, { BF = -12 * dip + 6 * sh2, BT = 10 * sh2, DY = -0.22 * dip, RL = 18 * dip, LL = -10 * dip + 22 * sh2, HU = 6 }), T)
  ladderIn(b, hoist(k) * CFrame.Angles(0, 0, rad(10 * dip - 6 * sh2)))
  local w = up(t, 0.06, 0.44); pikeAt(-0.8 - 0.78 * w, 246.3 + 0.91 * w, -70, "tired", { RA = { 66 * (1 - w), -8 }, LA = { 66 * (1 - w), -8 }, RL = 16 * math.sin(w * 3.14), LL = -16 * math.sin(w * 3.14) }, T)
  return path(Wp(4.3, 249.9, 18.6), Wp(0.2, 243.6, 18.3), 52, 0.12, u, T)
end)
sh(55, "hall", "you pick now", function(t, u, d, T)   -- the old man at the boy's back, his hand coming down on the free shoulder, end on to the lens (the only side of an R6 arm that shows a hand), and squeezing once; the boy looks round and up at him, the ladder on his other shoulder
  local h = up(t, 0, 0.14); local sq = pulse(t, 0.38, 0.08, 0.52, 0.1); local lk = up(t, 0.55, 0.16)
  local b = boyAt(-0.1, 243.6, 105, FH, "dread", carryPose(1, { LA = { 10 - 4 * sq, 4 }, HU = 4 + 14 * lk, HT = 30 * lk, DY = -0.06 * h - 0.05 * sq }), T); ladderIn(b, CARRY)
  pikeAt(-3.0, 242.05, 90, "tired", { RA = { 122 - 27 * h - 3 * sq, 5 }, LA = { 8, 2 }, HU = -10, HT = -24 }, T)
  key(1, Wp(-3.4, 248.5, 21.0), Wp(-2.9, 242.2, 19.8), 0.7, WARMK, 26)
  return path(Wp(-0.9, 249.9, 19.6), Wp(-1.15, 243.4, 19.0), 50, 0.10, u, T)
end)
sh(56, "hall", "son", function(t, u, d, T) leafKnobs(false)   -- the weight of the hand is gone; he is alone with a ladder taller than he is, the empty hooks behind him. The lens backs away
  local dn = up(t, 0.3, 0.3)
  local b = boyAt(-0.1, 243.6, 105, FH, "numb", carryPose(1, { HU = 18 - 34 * dn, HT = 30 * (1 - up(t, 0.12, 0.3)), DY = -0.06 * (1 - up(t, 0.02, 0.2)), BF = -4 * dn }), T); ladderIn(b, CARRY)
  local l = Wp(-0.1, 243.6, 18.3); local p1 = Wp(-4.6, 252.1, 18.8)
  return path(p1 + (l - p1) * 0.14, l, 50, 0, u, T, nil, p1)
end)
sh(57, "dawn", "he was gone by sunrise", function(t, u, d, T)   -- his window at first light: the chair empty, the rug left over the seat, the mug cold on the arm, his cap on the corner of the chair back with its peak to us; the pink of the morning comes across them one by one
  mugOnArm(); STEAMFX.Enabled = false; STEAMFX:Clear(); lampSet("Lamp_Pike", 0); hallLights(0, 0.12, nil, 0.2); LIT.Ambient = Color3.fromRGB(176, 152, 158); strings(false)
  local cap = capProp(); cap:PivotTo(CFrame.lookAt(Wp(-8.6, 242.15, 20.5), Wp(-8.6, 252, 19.3)) * cap:GetAttribute("Off"))
  lapRugProp():PivotTo(CFrame.new(Wp(SX, 244.37, SEAT.Y - 2.70 + PC:GetAttribute("SeatY") + 0.13)) * CFrame.Angles(0, math.pi, 0))
  local q = P:FindFirstChild("DawnRay"); if not q then q = Instance.new("Part"); q.Name = "DawnRay"; q.Size = V(0.2, 0.2, 0.2); q.Transparency = 1; q.Anchored = true; q.CanCollide = false; q.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Range = 40; l.Color = Color3.fromRGB(255, 170, 140); l.Shadows = true; l.Parent = q; q.Parent = P end
  local e = ease(clamp(t / 1.3))
  q.CFrame = CFrame.lookAt(Wp(-9.2, 227, 36), Wp(lerp(-8.4, -10.2, e), 248.6, 15.4)); q.SpotLight.Enabled = true; q.SpotLight.Angle = 16; q.SpotLight.Brightness = 5 + 8 * e
  key(1, Wp(-8.6, 248.5, 24.0), Wp(lerp(-8.5, -10.0, e), lerp(242.4, 244.0, e), lerp(20.6, 18.6, e)), 2.2 + 3.0 * e, Color3.fromRGB(255, 196, 178), 44)
  return path(Wp(-9.0, 256.0, 18.9), Wp(-10.1, 243.4, 19.4), 64, 0.12, u, T)
end)
sh(58, "morning", "mum packed my lunch", function(t, u, d, T)
  lunch(up(t, 0.68, 0.14), up(t, 0.3, 0.24)); local w = 9 * math.sin(t * 15) * (1 - up(t, 0.3, 0.1)); local Pz = counterHands(t, T, 0, 0); Pz.RA[1] += w; Pz.LA[1] += -w + 18 * pulse(t, 0.28, 0.12, 0.8, 0.1); Pz.HU = -10
  local m = mumAt(MX, MZ, 0, nil, "happy", Pz, T); after(function() local hp = m.Head.Position; key(1, hp + V(-0.8, 3.6, 0.8), hp, 1.6, WARMK, 30); key(2, Wp(-16.6, 144.9, 16.2), hp + V(0, 0.35, 0), 1.9, Color3.fromRGB(255, 176, 60), 26)
    local a = up(t, 0.3, 0.24); if a > 0 and a < 1 then local arm = m["Left Arm"]; local he = arm.CFrame * V(0, -arm.Size.Y / 2, 0); he += (Wp(-17.25, 144.95, 13.7) - he).Unit * 0.5 - V(0, 0.22, 0); local w = math.sin(math.pi * a); local c0 = APPLE[1][1].Position; for _, x in APPLE do x[1].CFrame += (he - c0) * w end end   -- the apple rides at the end of her hand into the box
  end); return counterCam(u, T)   -- a warm top light: her dark hair stays brown through the grade's blue shadow step
end)
sh(59, "morning", "the next day too", function(t, u, d, T)
  lunch(1, 1, true); local bx = prop("ShutBox", function() local m = LB:Clone(); m.Napkin:Destroy(); m:PivotTo(LBHOME); m.Lid.CFrame = m:GetAttribute("Hinge") * CFrame.Angles(rad(m:GetAttribute("ShutDeg")), 0, 0) * m:GetAttribute("LidRest"); m.PrimaryPart = nil; m.WorldPivot = CFrame.new(m.Box.Position); return m end)
  local tk = up(t, 0.3, 0.2)
  local m = mumAt(-20.2, 149.0, ang(-20.2, 149.0, -19.4, 152.7), FK, "happy", { RA = { 62 - 40 * up(t, 0.55, 0.2), -10 }, LA = { 62 - 40 * up(t, 0.55, 0.2), -10 }, HU = -4 }, T)
  local b = boyAt(-19.4, 152.7, ang(-19.4, 152.7, -20.2, 149.0), FK, "numb", { RA = { 20 + 48 * tk, -14 }, LA = { 20 + 48 * tk, -14 }, HU = -14 * pulse(t, 0.6, 0.15, 1.02, 0.15) + 10 * up(t, 1.05, 0.15) }, T)
  after(function() local a, e = Act.handsCF(m, 0.25), Act.handsCF(b, 0.25); bx:PivotTo(CFrame.new(a.Position:Lerp(e.Position, up(t, 0.4, 0.25))) * b.Torso.CFrame.Rotation) end)
  return path(Wp(-17.2, 145.3, 14.0), Wp(-19.3, 152.4, 12.7), 42, 0.12, u, T)
end)

-- THE NEXT NIGHT
local L8 = { x = -10, z = 170.5 }
sh(60, "lastnight", "that night", function(t, u, d, T)
  local r = stand("Carter", lerp(0.2, 3.4, u), lerp(143, 146.5, u), 46); gait(r, "jog", T); local w = stand("Widow", -7.2 - 1.4 * u, 160, 180); gait(w, "walk", T)
  return path(Wp(4.5, 121, G + 2.6), Wp(-5.0, 165, G + 9.2), 50, 0.12, u, T)
end)
sh(61, "lastnight", "another streetlight", function(t, u, d, T) return path(Wp(-5.8, 161.4, 11.2), Wp(-10.6, 170.5, 20.0), 46, 0.14, u, T) end)
local function boyLadder(T, x, z, a, emo, o) local Pz = { LA = { 55, -20 }, RA = { 10, 4 } }; for n, v in o or {} do Pz[n] = v end; local b = boyAt(x, z, a, nil, emo, Pz, T); ladderIn(b, CFrame.new(-1.9, 0.73, -0.9) * CFrame.Angles(rad(3 * nz(T, 1.2, 6)), 0, 0)); return b end   -- upright on its foot at his left side, his left hand on the near rail
sh(62, "lastnight", "went out", function(t, u, d, T)   -- from down the road: the boy alone in the middle of it with the ladder upright beside him, staring up at the dead lamp against the sky. The lens backs away
  boyLadder(T, -2.6, 164.5, ang(-2.6, 164.5, L8.x, L8.z), "numb", { HU = 34, BT = 5 * pulse(t, 0.45, 0.12, 0.7, 0.15), DY = -0.06 * up(t, 0.45, 0.15) })
  key(1, Wp(4, 158, 20), Wp(-2.6, 164.5, 12), 2.4, COLDK); bulbs8(false); for _, d in WK.Lamps.Lamp_8:GetDescendants() do if d.Name == "Glass" then d.Material = Enum.Material.Neon; d.Color = Color3.fromRGB(62, 70, 86) end end   -- its dead panes hold a little of the sky, so the unlit head reads against the black trees
  key(2, Wp(-7.2, 164.5, 18.5), Wp(L8.x, L8.z, 21.2), 9, COLDK, 24); local l = Wp(-6.47, 169.96, 12.5); local p1 = Wp(-1.1, 147.6, 11.3); return path(p1 + (l - p1) * 0.14, l, 66, 0, u, T, nil, p1)
end)
sh(63, "lastnight", "and somehow", function(t, u, d, T)
  boyLadder(T, -2.6, 164.5, 142, "numb", { HU = 26 - 30 * up(t, 0.26, 0.16), HT = -10 * up(t, 0.26, 0.16) - 34 * up(t, 0.56, 0.16) })
  key(1, Wp(-7, 171, 17), Wp(-2.6, 164.5, 13), 1.3, Color3.fromRGB(255, 236, 214))
  return path(Wp(-6.3, 168.1, 12.5), Wp(-2.8, 164.5, 12.5), 38, 0.12, u, T)
end)
local KE = SWE:GetAttribute("Pivot").Position; local KX = 52000 - KE.X      -- the switch he already knows, the last of the bottom row: its tag is never seen
local function capOn(b) local q = capProp()
  after(function() local o = q:GetAttribute("Off"); q:PivotTo(b.Head.CFrame * CFrame.new(o.Position * 0.9 + V(0, -0.1, 0)) * o.Rotation) end) end
sh(64, "hall", "I already knew", function(t, u, d, T)   -- he walks to the wall in the old man's cap, eyes on one switch, reading no plate; behind him the empty chair in its corner
  STEAMFX.Enabled = false; STEAMFX:Clear(); key(2, Wp(-10, 232, 26), Wp(-10.2, 243.5, 18.5), 1.2, COLDK, 30)
  local b = stand("Boy", KX - 1.49, lerp(248.3, 251.7, u), 90, FH); gait(b, "walk", T, { rate = 1.2, RA = t > 0.6 and { 52 * up(t, 0.6, 0.26), 0 } or nil }); face(b, "Eli", "flat"); capOn(b)
  return path(Wp(7.4, 256.1, 18.8), Wp(3.36, 249.19, 18.4), 56, 0, u, T, nil, Wp(8.4, 256.15, 18.8), Wp(3.61, 252.54, 18.4))
end)
sh(65, "hall", "whose switch to pull", function(t, u, d, T)   -- along the wall: his hand closes over one handle, his eyes on it; the name under it is never seen. It starts down, and the picture cuts
  STEAMFX.Enabled = false; STEAMFX:Clear()
  endTags(false); local k = up(t, 0, 0.26); local g = up(t, 0.86, 0.24); local deg = -40 - 60 * g; lever(SWE, deg, true)
  local ky = KE.Y + 0.52 * math.cos(rad(deg)); local a = math.deg(math.asin(math.clamp((ky - (FH + 3.01)) / 1.29, -1, 1)))
  local b = boyAt(KX - 1.49, lerp(254.9, 255.41, k) - 0.18 * g, 80, FH, "numb", { RA = { lerp(52, 90 + a, k), 0 }, HT = -50, HU = -22 }, T); capOn(b)
  key(1, Wp(6.5, 256.6, 19.8), Wp(4.2, 255.6, 19.2), 1.2, WARMK)
  return path(Wp(KX + 3.28, 256.60, 18.6), Wp(KX - 0.364, 255.958, 18.393), 54, 0.10, u, T)
end)
M_WORLD_REST = function() world(0); for _, n in { "Lamp_7", "Lamp_5", "Lamp_Bakery", "Lamp_Pike", "Lamp_8" } do lampSet(n, 0.8) end; for _, q in P:GetChildren() do if q.Name == "DawnRay" then q.SpotLight.Enabled = false end end end
end
