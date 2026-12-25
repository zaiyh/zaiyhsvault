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
local function ladder1() return prop("Ladder1", function() local m = KITS.Ladder:Clone(); for _, k in { "Seg1", "Seg2", "Seg3" } do m[k]:Destroy() end; m.PrimaryPart = nil; m.WorldPivot = CFrame.new(0, m.Seg0.Size.Y / 2, 0); return m end) end
local function genProp(n, src, k) return prop(n, function() local m = SS.SL_Gen[src]:Clone(); if k then m:ScaleTo(k) end; return m end) end
local PROPS_ALL = { "Ladder3", "Ladder1", "Broom", "Flowers", "ShutBox", "CapB" }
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
local function world(T)
  lampSet("Lamp_7", T < T7OFF and wake(T, T7ON) or (T < T7STAY and (1 - up(T, T7OFF, 0.12)) or wake(T, T7STAY)))
  lampSet("Lamp_5", T < T5ON and die(T, T5OFF) or wake(T, T5ON)); lampSet("Lamp_Bakery", 0); lampSet("Lamp_Pike", die(T, TPIKE))
  lampSet("Lamp_8", T < T8OFF and (T > c(61) + 0.35 and math.max(0.25, 0.7 + 0.45 * nz(T, 27, 9.4)) or 1) or die(T, T8OFF))
  local seven = (T >= c(24) + 0.42 and T < c(28) + 0.2) or T >= T7STAY
  lever(WALL.Sw_7, lerp(-140, -40, up(T, c(24) + 0.16, 0.2)) - 100 * up(T, c(28) + 0.1, 0.1) + 100 * up(T, T7STAY, 0.1), seven)
  lever(WALL.Sw_5, -40, not (T >= T5OFF and T < T5ON)); lever(WALL.Sw_9, -40, true)
  oldSwitch(-115 * up(T, c(44) - 0.3, 0.36))
  lunch(0, 0); MUG:PivotTo(MUGHOME); chairShift(0); worksDoors(1, 1); bakeryDoor(0); door(0)
  for _, n in PROPS_ALL do local q = P:FindFirstChild(n); if q then park(q) end end
  for i = 1, 4 do local q = P:FindFirstChild("Smoke" .. i); if q then q.Position = V(0, -900, 0) end end
  puffs(-1, V(0, 0, 0), GREY, 0, 0, 0, 1)
  for _, q in P:GetChildren() do if q.Name == "Key7" or q.Name == "DawnRay" or q.Name:sub(1, 4) == "KeyS" then q.SpotLight.Enabled = false elseif q.Name == "Petal" then q.Position = V(0, -900, 0) end end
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
local function pikeSit(T, emo, Pz)
  local p = actor("Pike"); sit(p, SEAT.X, SEAT.Y - 2.70 + PC:GetAttribute("SeatY"), SZ + 0.25, SEAT.X, SZ + 10, T)
  Pz = Pz or {}; Pz.RL, Pz.LL = 90, 90; Pz.RA = Pz.RA or { 42, -16 }; Pz.LA = Pz.LA or { 42, -16 }; pose(p, Pz); face(p, "Pike", emo or "tired"); return p
end
local function pikeAt(x, z, a, emo, Pz, T) local p = stand("Pike", x, z, a, FH); clip(p, "breathing_idle", T); pose(p, Pz or {}); face(p, "Pike", emo); return p end
local function mugInHands(p, dy) after(function() MUG:PivotTo(Act.handsCF(p, dy or 0.1) * CFrame.new(0, 0, -0.28)) end) end
local function mugOnArm() MUG:PivotTo(ARMTOP) end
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
  return path(Wp(-26.9, 153.7, 13.6), Wp(-19.4, 149.6, 12.4), 52, 0.12, u, T)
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
local function broomIn(w, sw)   -- its straw on the step in front of her, its stick through her hands
  local b = prop("Broom", function() local m = SS.SL_Gen.Broom:Clone(); m:ScaleTo(1.75); local cf, z = m:GetBoundingBox()
    local st = Instance.new("Part"); st.Name = "Stick"; st.Shape = Enum.PartType.Cylinder; st.Size = V(3.7, 0.16, 0.16); st.Color = Color3.fromRGB(196, 152, 96); st.Material = Enum.Material.Wood; st.CFrame = cf * CFrame.new(0, 1.9, 0) * CFrame.Angles(0, 0, rad(90)); st.Parent = m
    m.PrimaryPart = nil; m.WorldPivot = cf * CFrame.new(0, -z.Y / 2 + 2.5, 0); return m end); after(function()
    local rt = w.HumanoidRootPart.CFrame; local hand = Act.handsCF(w, 0).Position; local foot = hand + rt.LookVector * 0.9 + rt.RightVector * sw * 0.05; foot = V(foot.X, w:GetAttribute("FloorY") + 0.04, foot.Z)
    local up2 = (hand - foot).Unit; local cf = CFrame.fromMatrix(foot + up2 * 2.5, rt.RightVector, up2); b:PivotTo(cf) end) end
local function flowers() genProp("Flowers", "DeadFlowers"):PivotTo(CFrame.new(Wp(14.75, 10.75, 2.45 + 0.85))) end
sh(11, "wick", "the baker's light", function(t, u, d, T)
  flowers(); local lean = up(t, 0.62, 0.2); local Pz = sweepPose(T, 1 - lean); Pz.HU = -16 + 8 * lean; Pz.BF = -12 - 6 * lean
  broomIn(widow(14.7, 13.3, 200, Pz, T, 2.45), 14 * math.sin(T * 5.2) * (1 - lean))
  key(1, Wp(6, 9, 12), Wp(14.8, 13, 5), 2.2, COLDK)
  return path(Wp(-6.4, 9.4, 4.4), Wp(13.4, 14.6, 8.4), 58, 0.12, u, T)
end)
sh(12, "wick", "last month", function(t, u, d, T)
  flowers(); local Pz, s = sweepPose(T, 1); broomIn(widow(14.6, 13.2, 232, Pz, T, 2.45), 16 * s); key(1, Wp(7, 7, 10), Wp(14.8, 12, 5), 2.4, COLDK)
  local q = P:FindFirstChild("Petal"); if not q then q = Instance.new("Part"); q.Name = "Petal"; q.Size = V(0.18, 0.02, 0.12); q.Color = Color3.fromRGB(196, 140, 130); q.Anchored = true; q.CanCollide = false; q.CanQuery = false; q.Parent = P end
  local k = clamp((t - 0.45) / 0.4); q.CFrame = CFrame.new(Wp(14.5 - 1.6 * k, 10.7 + 0.7 * k, 3.5 + 0.5 * math.sin(k * 3))) * CFrame.Angles(k * 5, k * 3, 0); after(function() end)
  return path(Wp(8.8, 9.0, 4.9), Wp(14.8, 12.7, 5.35), 54, 0.10, u, T)
end)
sh(13, "wick", "gone by sunrise", function(t, u, d, T)
  flowers(); local dn = up(t, 0.5, 0.35); local tn = up(t, 0.62, 0.4)
  local w = widow(14.6, 12.7, alerp(ang(14.6, 12.7, 10, 17.5), 196, tn), { HU = 24 - 42 * dn, HT = 10 * tn, RA = { 46, -20 }, LA = { 34, -24 }, BF = -3 - 7 * dn, DY = -0.05 * dn }, T, 2.45)
  broomIn(w, 0); key(1, Wp(7.5, 12, 10), Wp(14.6, 12.5, 6), 2.2, COLDK)
  return path(Wp(6.8, 11.6, 5.7), Wp(15.0, 12.6, 5.6), 48, 0.14, u, T)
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
sh(16, "wick", "mr pike's ladder", function(t, u, d, T)
  door(1e3); local k = 1 - (1 - clamp(t / 0.42)) ^ 2; local b = stand("Boy", -5.0, lerp(140.6, 144.4, k), 92)
  if t < 0.2 then gait(b, "run", T); else clip(b, "breathing_idle", T); local s = 1 - up(t, 0.34, 0.2)
    pose(b, { RL = 34 * s, LL = -8 * s, BF = 14 * s - 3 * math.abs(nz(T, 5, 2)), LA = { 20 + 60 * up(t, 0.2, 0.1), 24 }, RA = { -20 * s, 26 }, HU = 26 * up(t, 0.5, 0.16), HT = 24 * up(t, 0.5, 0.16) }) end
  face(b, "Eli", "alarm")
  return path(Wp(-2.9, 152.3, 12.3), Wp(-5.3, 144.6, 11.7), 52, 0.12, u, T)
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
sh(20, "hall", "was open", function(t, u, d, T)
  local k = up(t, 0.1, 0.34); worksDoors(0.42 + 0.58 * k, 0.3 + 0.2 * k); local s = up(t, 0.4, 0.28)
  local b = stand("Boy", -2.1, lerp(238.9, 240.6, s), 84, 15.3); clip(b, "breathing_idle", T); pose(b, { LA = { 88 - 30 * s, 6 }, BF = -12 * s, HU = 6 + 20 * s, RL = -14 * s, LL = 12 * s }); face(b, "Eli", t < 0.42 and "worry" or "awe")
  return path(Wp(0.2, 249.6, 18.9), Wp(-1.4, 240.4, 18.3), 48, 0.15, u, T)
end)

-- THE HALL
sh(21, "hall", "wall of switches", function(t, u, d, T)
  pikeSit(T); local k = (ease(t / 0.55) + ease((t - 0.6) / 0.5)) / 2; local b = stand("Boy", -1, lerp(249.2, 252.2, k), 90, FH)
  gait(b, "walk", t, { rate = 0.95, ph = 0, k = 1 - up(t, 0.95, 0.2) }); pose(b, { HU = 6 + 30 * k }, true); face(b, "Eli", "awe")
  return path(Wp(-1, 237.6, 18.4), Wp(-1, 256, 21.6), 64, 0, u, T, nil, Wp(-1, 234.2, 19.1), Wp(-1, 256, 22.6))
end)
sh(22, "hall", "one for every house", function(t, u, d, T)
  boyAt(lerp(-4.7, -3.9, u), 254.7, 90, FH, "awe", { HT = 44 - 30 * up(t, 1.0, 0.2), HU = 3 + 3 * nz(T, 3, 1), RA = { 40, 0 }, RL = 9 * math.sin(t * 6), LL = -9 * math.sin(t * 6) }, T)
  return path(Wp(-10.2, 254.9, 19.7), Wp(-4.6, 255.15, 19.05), 40, 0, u, T, nil, Wp(-9.2, 254.9, 19.7), Wp(-3.8, 255.15, 19.05))
end)
sh(23, "hall", "ours was down", function(t, u, d, T)
  local k = 1 - (1 - clamp(t / 0.28)) ^ 2
  boyAt(lerp(-3.6, -2.75, k), 254.55, 90, FH, "dread", { LA = { 80 + (t > 0.5 and 1.6 * nz(T, 24, 2) or 0), 0 }, HT = 16, HU = -4 }, T)
  return path(Wp(-5.9, 252.2, 19.7), Wp(-3.3, 256.4, 19.1), 34, 0.14, u, T)
end)
sh(24, "hall", "I pushed it up", function(t, u, d, T)
  local g = up(t, 0.16, 0.2)
  boyAt(-3.5, 255.1, 90, FH + 0.28 * g, t < 0.42 and "strain" or "glad", { RA = { 74 + 44 * g, -34 }, LA = { 74 + 44 * g, -34 }, BF = -10 + 14 * g, HU = 4 + 10 * g, HT = 22, RL = -10 * g, LL = 6 }, T)
  return path(Wp(-9.9, 252.2, 18.9), Wp(-3.7, 255.2, 18.1), 62, 0.18, u, T, 3)
end)
sh(25, "hall", "our light came on", function(t, u, d, T)
  local h = pulse(t, 0.72, 0.12, 0.9, 0.16); local g = up(t, 0.66, 0.12)
  local b = stand("Boy", 0.9, 240.4 - 0.7 * ease(t / 0.3), -96, 15.42 + 1.0 * h); clip(b, "breathing_idle", T)
  pose(b, { RA = { 60 + 112 * g, 12 }, LA = { 82 - 60 * g, 20 }, HU = 8 + 8 * g, HT = 46 * g, RL = -30 * h, LL = 34 * h }); face(b, "Eli", "grin")
  return path(Wp(0.4, 255.0, 19.4), Wp(-3.0, 200, 18.6), 69, 0.0, u, T, nil, Wp(0.2, 253.0, 19.4), Wp(-3.6, 200, 18.7))
end)
sh(26, "dinner", "then next door's", function(t, u, d, T)   -- 26 and 27 swapped from the plan 2026-12-25: lamp 5 hangs too high to be seen from any seat at the table
  family(T)
  return path(Wp(-25.2, 132.0, 15.2), Wp(-19.2, 127.4, 13.7), 54, 0.08, u, T)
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
sh(29, "hall", "doesn't work like that", function(t, u, d, T)
  pikeSit(T, talk(T, T - t + 0.1, T - t + 1.1, "tired", "tired_talk")); local j = pulse(t, 0.18, 0.06, 0.32, 0.12); local k = up(t, 0.86, 0.3); local bk = up(t, 0.96, 0.28)
  boyAt(-2.6 + 1.0 * bk, 252.2 + 0.2 * bk, 60 + 128 * k, FH, "alarm", { HOP = 0.22 * j, BF = 6 * j + 5 * bk, RA = { 18 + 40 * k, 10 }, LA = { 18 + 30 * k, 14 }, HT = 26 * k, HU = 4, RL = -20 * math.sin(bk * 3.1), LL = 20 * math.sin(bk * 3.1) }, T)
  return path(Wp(2.0, 254.9, 19.5), Wp(-3.0, 251.4, 18.8), 50, 0.12, u, T)
end)
sh(30, "hall", "mr pike was sitting", function(t, u, d, T)
  local k = pulse(t, 0.22, 0.2, 0.66, 0.2); mugInHands(pikeSit(T, "tired", { RA = { 48 + 52 * k, -30 }, LA = { 48 + 52 * k, -30 }, HU = 4 * k - 4 }))
  return path(Wp(-5.0, 252.2, 19.4), Wp(-9.9, 244.4, 18.5), 48, 0.14, u, T)
end)
local BX, BZ = -5.0, 250.6                                               -- where he stands while the old man talks
sh(31, "hall", "in the dark behind me", function(t, u, d, T)
  local k = up(t, 0.3, 0.4); local p = pikeSit(T, "tired", { RA = { 48 - 8 * k, -30 + 34 * k }, LA = { 48 - 6 * k, -30 + 14 * k } }); if t < 0.7 then mugInHands(p) else mugOnArm() end
  boyAt(BX + 0.5 * up(t, 0.1, 0.3), BZ, ang(BX, BZ, SX, SZ), FH, "alarm", { RA = { 26, 16 }, LA = { 26, 16 }, BF = 5, HU = 4 }, T)
  return path(Wp(10.5, 255.9, 19.9), Wp(-6.4, 247.8, 17.9), 66, 0.10, u, T)
end)
sh(32, "hall", "one has to be dark", function(t, u, d, T)
  mugOnArm(); local k = up(t, 0.02, 0.14); pikeSit(T, talk(T, T - t, T - t + 0.9, "tired", "tired_talk"), { RA = { 44 + 20 * k, 14 }, HU = -4 + 6 * nz(T, 2.4, 4), HT = -16, BF = -5 * k })
  return path(Wp(-6.3, 250.6, 20.2), Wp(-9.9, 243.9, 20.0), 36, 0.14, u, T)
end)
sh(33, "hall", "by morning, son", function(t, u, d, T)
  mugOnArm(); pikeSit(T, "tired", { HU = 2 })
  boyAt(-8.7, 250.8, -100, FH, "dread", { HT = 24 * math.sin(clamp((t - 0.38) / 0.4) * 6.28) + 34 * up(t, 0.82, 0.16), HU = 8, RA = { 12, 6 }, LA = { 12, 6 } }, T)
  return path(Wp(-5.4, 244.8, 19.9), Wp(-9.9, 251.7, 19.1), 42, 0.10, u, T)
end)
sh(34, "hall", "any house you like", function(t, u, d, T)
  mugOnArm(); pikeSit(T, talk(T, T - t, T - t + 1.0, "tired", "tired_talk"), { HU = -12 * pulse(t, 0.05, 0.12, 0.25, 0.2) + 8 * up(t, 0.3, 0.2), HT = -34, RA = { 44 + 26 * up(t, 0.1, 0.2), 10 } })
  local k = up(t, 0.55, 0.5); boyAt(-6.2, 248.4, lerp(230, 96, k), FH, "dread", { HT = -40 * up(t, 0.28, 0.25) * (1 - k), HU = 4 + 14 * k, RL = 12 * math.sin(k * 6), LL = -12 * math.sin(k * 6) }, T)
  return path(Wp(6.6, 245.4, 19.2), Wp(-8.0, 246.1, 18.6), 48, 0.10, u, T)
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
  local away = up(t, 0.5, 0.1); local w = up(t, 0.74, 0.22)
  boyAt(-2.9, 254.6 - 0.3 * away, 78, FH, t < 0.42 and "dread" or "tear", { RA = { lerp(96, 66, away) - 40 * w, lerp(0, 24, away) - 40 * w }, HT = -22 - 12 * away, HU = 2 - 10 * up(t, 0.3, 0.16), BF = 6 * away }, T)
  return path(Wp(1.9, 255.7, 19.7), Wp(-3.0, 254.7, 19.25), 42, 0.12, u, T)
end)
sh(38, "hall", "then I saw one", function(t, u, d, T)
  boyAt(-2.6, 253.2, -20, FH, t < 0.3 and "tear" or "worry", { HU = -16 + 14 * up(t, 0.26, 0.16), HT = 34 - 6 * up(t, 0.1, 0.3) + 14 * up(t, 0.4, 0.2), RA = { 10, 4 }, LA = { 14, 4 } }, T)
  return path(Wp(3.2, 250.6, 19.3), Wp(-2.4, 253.2, 18.9), 38, 0.14, u, T)
end)
sh(39, "hall", "covered in dust", function(t, u, d, T)
  local k = up(t, 0.35, 0.35); boyAt(lerp(5.6, 7.5, k), lerp(253.0, 254.0, k), 48, FH, "worry", { HU = -22, BF = -16 * k, HT = 0, RL = 14 * math.sin(k * 3.1), LL = -14 * math.sin(k * 3.1) }, T)
  puffs(t - 0.86, Wp(9.8, 256.1, 18.3), DUST, 4, 0.5, 0.5, 0.07)
  return path(Wp(10.2, 251.5, 17.9), Wp(9.75, 256.4, 17.7), 46, 0.16, u, T)
end)
local function crouch(T, x, z, a, emo, o, k) k = k or 1; o = o or {}; local Pz = { RL = -58 * k, LL = 62 * k, DY = -0.95 * k, BF = -10 * k }; for n, v in o do Pz[n] = v end; return boyAt(x, z, a, FH, emo, Pz, T) end
sh(40, "hall", "the only one without a name", function(t, u, d, T)
  pikeSit(T); mugOnArm(); local f = pulse(t, 0.72, 0.16, 1.1, 0.14); local lk = up(t, 1.08, 0.2)
  crouch(T, 7.5, 254.4, 52, "worry", { RA = { 6 + 64 * f, 0 }, HT = 14 * pulse(t, 0.35, 0.2, 1.0, 0.1) + 74 * lk, HU = -10 + 12 * lk, BT = 26 * lk }, up(t, -0.1, 0.4))
  return path(Wp(6.0, 244.8, 18.9), Wp(8.7, 255.0, 17.75), 46, 0.14, u, T)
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
sh(47, "hall", "down the street", function(t, u, d, T)
  boyAt(-2.7, 239.6, -84, FH, "smile", { RA = { 8, 4 }, LA = { 8, 4 }, HU = 5, HT = 66 * up(t, 0.58, 0.18), BT = 14 * up(t, 0.6, 0.18) }, T)
  return path(Wp(0.6, 255.0, 19.6), Wp(-6.6, 200, 18.4), 67, 0, u, T, nil, Wp(0.5, 253.2, 19.6), Wp(-8.6, 200, 18.5))
end)
sh(48, "hall", "mr pike's own light", function(t, u, d, T)
  mugOnArm(); local r = up(t, 0.06, 0.4); local w = up(t, 0.5, 0.66); local sy = SEAT.Y - 2.70 + PC:GetAttribute("SeatY") - 1.5 * 1.02
  local p = stand("Pike", lerp(SX, SX + 3.4, w), lerp(SZ + 0.25, SZ + 2.7, r) - 0.4 * w, alerp(90, 0, up(t, 0.42, 0.3)), lerp(sy, FH, r))
  clip(p, "breathing_idle", T); pose(p, { RL = 90 * (1 - r) + 26 * math.sin(w * 6.2), LL = 90 * (1 - r) - 26 * math.sin(w * 6.2), BF = -26 * math.sin(math.pi * r) - 4, RA = { lerp(42, 6, r) + 10 * math.sin(w * 6), 6 }, LA = { lerp(42, 6, r) - 10 * math.sin(w * 6), 6 }, HU = 4 }); face(p, "Pike", "tired")
  return path(Wp(-2.2, 253.2, 19.3), Wp(-8.1, 245.6, 18.4), 52, 0.12, u, T)
end)
local WX, WZ = -8.75, 242.45                                               -- at his window (the chair stands back from it in these three)
sh(49, "wick", "went out", function(t, u, d, T)
  chairShift(3.4); pikeAt(-8.2, WZ, -90, "tired", { HU = 16, RA = { 20, 2 }, LA = { 20, 2 } }, T); puffs(t - 0.5, Wp(-9.8, 236, 29.6), GREY, 4, 0.4, 2, 0.8)
  key(1, Wp(-16, 226, 24), Wp(-9, 240, 21), 1.6, COLDK)
  return path(Wp(-14.0, 227.6, 18.0), Wp(-9.2, 239, 22.8), 52, 0.14, u, T)
end)
sh(50, "hall", "sixty years", function(t, u, d, T)
  chairShift(3.4); local e = t < 0.3 and "tired" or talk(T, T - t + 0.3, T - t + 0.78, "relief", "relief_talk"); if t > 0.8 then e = "relief_shut" end
  pikeAt(WX, WZ, -90, e, { HU = 10 - 6 * up(t, 0.6, 0.25), BF = 3 - 6 * up(t, 0.55, 0.3), RA = { 8, 2 }, LA = { 8, 2 } }, T)
  return path(Wp(-8.25, 238.8, 20.15), Wp(WX, WZ, 19.95), 43, 0.05, u, T)
end)
sh(51, "hall", "waited for someone", function(t, u, d, T)
  chairShift(3.4); pikeAt(WX, WZ + 0.3, -66, talk(T, T - t, T - t + 0.95, "relief", "relief_talk"), { RA = { 92, 8 }, HU = 5 - 9 * pulse(t, 0.5, 0.12, 0.66, 0.14), LA = { 8, 2 }, HT = 14 }, T)
  return path(Wp(-4.6, 241.6, 20.0), Wp(WX + 0.1, WZ + 0.2, 19.45), 50, 0.10, u, T)
end)
sh(52, "hall", "to pull that one", function(t, u, d, T)
  boyAt(-1, 249.2, 214, FH, t < 0.36 and "smile" or "dread", { HT = -64 * pulse(t, 0.72, 0.14, 1.02, 0.14), HU = 4 - 4 * up(t, 0.4, 0.2), BF = 4 * up(t, 0.4, 0.3) }, T)
  return path(Wp(-3.7, 247.0, 19.5), Wp(-1, 249.2, 19.15), 40, 0.12, u, T)
end)
-- THE LADDER
local function ladderIn(r, cf) local l = ladder1(); after(function() l:PivotTo(r.Torso.CFrame * cf) end) end
local CARRY = CFrame.new(0.1, -0.72, -1.15) * CFrame.Angles(rad(-6), 0, rad(80))   -- level across his chest: his face stays clear of it
sh(53, "hall", "he put the ladder", function(t, u, d, T)
  local k = up(t, 0.12, 0.4); local p = pikeAt(-3.2, 243.6, 20, "tired", { RA = { 60 + 24 * k, -8 }, LA = { 60 + 24 * k, -8 }, BT = -26 + 26 * k, BF = 3 }, T); ladderIn(p, CFrame.new(0.5 * (1 - k), lerp(-1.5, -0.55, k), -1.35) * CFrame.Angles(0, rad(64 * (1 - k)), 0) * CFrame.Angles(0, 0, rad(90)))
  boyAt(0.6, 245.0, 200, FH, "dread", { RA = { 50 * up(t, 0.3, 0.3), -4 }, LA = { 50 * up(t, 0.3, 0.3), -4 }, HU = 10, BF = 4 * k }, T)
  return path(Wp(4.4, 253.0, 19.6), Wp(-1.6, 244.2, 18.2), 56, 0.22, u, T, 3)
end)
sh(54, "hall", "in my hands", function(t, u, d, T)
  local dip = pulse(t, 0.02, 0.14, 0.4, 0.4); local sh2 = math.sin(clamp((t - 0.65) / 0.35) * math.pi)
  local b = boyAt(0.2 - 0.3 * up(t, 0.65, 0.3), 243.6, 82, FH, t < 0.95 and "strain" or "flat", { RA = { 66 - 16 * dip, -14 }, LA = { 66 - 16 * dip, -14 }, BF = -12 * dip + 6 * sh2, BT = 10 * sh2, DY = -0.22 * dip, RL = 18 * dip, LL = -10 * dip + 22 * sh2, HU = 6 }, T)
  ladderIn(b, CARRY * CFrame.Angles(0, 0, rad(12 * dip - 9 * sh2)))
  pikeAt(-2.9, 246.0, -30, "tired", { RA = { 60 * (1 - up(t, 0.1, 0.3)), -6 }, LA = { 60 * (1 - up(t, 0.1, 0.3)), -6 } }, T)
  return path(Wp(1.7, 252.6, 18.7), Wp(0.0, 243.6, 17.95), 50, 0.12, u, T)
end)
sh(55, "hall", "you pick now", function(t, u, d, T)
  local h = up(t, 0, 0.12); local b = boyAt(-0.1, 243.4, 104, FH, "dread", { RA = { 60, -14 }, LA = { 60, -14 }, HU = 4 + 16 * up(t, 0.55, 0.16), DY = -0.08 * h - 0.05 * pulse(t, 0.38, 0.08, 0.52, 0.1) }, T); ladderIn(b, CARRY)
  pikeAt(-1.5, 246.0, ang(-1.5, 246.0, -0.1, 243.4), "tired_talk", { RA = { 20 + 44 * h, -8 }, LA = { 8, 2 }, HU = -10 }, T)
  return path(Wp(2.0, 250.2, 20.2), Wp(-0.45, 243.5, 18.6), 44, 0.12, u, T)
end)
sh(56, "hall", "son", function(t, u, d, T)
  local b = boyAt(-0.1, 243.4, 88, FH, "numb", { RA = { 60, -14 }, LA = { 60, -14 }, HU = 14 - 30 * up(t, 0.5, 0.25), DY = -0.08 * (1 - up(t, 0.02, 0.2)) }, T); ladderIn(b, CARRY)
  if t < 0.42 then pikeAt(lerp(-1.9, -5.2, up(t, 0.05, 0.4)), 245.7, 180, "tired", { RA = { -40 * (1 - up(t, 0.1, 0.2)), 8 }, RL = 24, LL = -24 }, T) end
  local l = Wp(-0.2, 243.4, 17.9); local p1 = Wp(1.6, 253.2, 18.8)
  return path(p1 + (l - p1) * 0.14, l, 50, 0, u, T, nil, p1)
end)
sh(57, "dawn", "he was gone by sunrise", function(t, u, d, T)
  mugOnArm(); lampSet("Lamp_Pike", 0); capProp():PivotTo(CFrame.new(Wp(SX, SZ + 0.5, SEAT.Y - 2.70 + PC:GetAttribute("SeatY") + 0.42)) * CFrame.Angles(0, rad(160), 0))
  local q = P:FindFirstChild("DawnRay"); if not q then q = Instance.new("Part"); q.Name = "DawnRay"; q.Size = V(0.2, 0.2, 0.2); q.Transparency = 1; q.Anchored = true; q.CanCollide = false; q.CanQuery = false
    local l = Instance.new("SpotLight"); l.Face = Enum.NormalId.Front; l.Angle = 40; l.Range = 40; l.Color = Color3.fromRGB(255, 170, 140); l.Shadows = true; l.Parent = q; q.Parent = P end
  q.CFrame = CFrame.lookAt(Wp(-14.5 + 3 * u, 230, 27), Wp(-9.6, 245, 17.6)); q.SpotLight.Enabled = true; q.SpotLight.Brightness = 2 + 12 * ease(u)
  return path(Wp(-3.0, 252.6, 18.9), Wp(-9.7, 244.0, 18.2), 54, 0.12, u, T)
end)
sh(58, "morning", "mum packed my lunch", function(t, u, d, T)
  lunch(up(t, 0.68, 0.14), up(t, 0.3, 0.24)); local w = 9 * math.sin(t * 15) * (1 - up(t, 0.3, 0.1)); local Pz = counterHands(t, T, 0, 0); Pz.RA[1] += w; Pz.LA[1] += -w + 18 * pulse(t, 0.28, 0.12, 0.8, 0.1); Pz.HU = -10
  mumAt(MX, MZ, 0, nil, "happy", Pz, T); return counterCam(u, T)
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
local function boyLadder(T, x, z, a, emo, o) local Pz = { RA = { 52, 4 }, LA = { 10, 4 } }; for n, v in o or {} do Pz[n] = v end; local b = boyAt(x, z, a, nil, emo, Pz, T); ladderIn(b, CFrame.new(1.5, 0.35, -1.0) * CFrame.Angles(rad(3 * nz(T, 1.2, 6)), rad(90), 0)); return b end
sh(62, "lastnight", "went out", function(t, u, d, T)
  boyLadder(T, -2.6, 164.5, ang(-2.6, 164.5, L8.x, L8.z), "numb", { HU = 24, BT = 5 * pulse(t, 0.45, 0.12, 0.7, 0.15), DY = -0.06 * up(t, 0.45, 0.15) })
  key(1, Wp(4, 158, 20), Wp(-2.6, 164.5, 12), 2.4, COLDK); local l = Wp(-6.6, 172, 15.6); local p1 = Wp(3.4, 145.6, 12.4); return path(p1 + (l - p1) * 0.12, l, 56, 0, u, T, nil, p1)
end)
sh(63, "lastnight", "and somehow", function(t, u, d, T)
  boyLadder(T, -2.6, 164.5, 142, "numb", { HU = 26 - 30 * up(t, 0.26, 0.16), HT = -10 * up(t, 0.26, 0.16) - 34 * up(t, 0.56, 0.16) })
  key(1, Wp(-7, 171, 17), Wp(-2.6, 164.5, 13), 1.3, Color3.fromRGB(255, 236, 214))
  return path(Wp(-6.3, 168.1, 13.0), Wp(-2.8, 164.5, 13.0), 38, 0.12, u, T)
end)
local SW = WALL:FindFirstChild("Sw_12"); local XX = 52000 - SW.Plate.Position.X      -- the switch he already knows: its tag is never seen
local function capOn(b) local q = capProp()
  after(function() local o = q:GetAttribute("Off"); q:PivotTo(b.Head.CFrame * CFrame.new(o.Position * 0.9 + V(0, -0.1, 0)) * o.Rotation) end) end
sh(64, "hall", "I already knew", function(t, u, d, T)
  local z = lerp(249.4, 253.4, u); local b = stand("Boy", XX - 1.1, z, 90, FH); gait(b, "walk", T, { rate = 1.2, RA = t > 0.36 and { 94 * up(t, 0.36, 0.3), 0 } or nil }); face(b, "Eli", "flat"); capOn(b)
  return path(Wp(7.6, 249.4, 18.9), Wp(XX - 1, 249.4, 18.1), 50, 0, u, T, nil, Wp(6.9, 252.4, 18.9), Wp(XX - 1, 253.4, 18.1))
end)
sh(65, "hall", "whose switch to pull", function(t, u, d, T)
  local k = up(t, 0, 0.24); local g = up(t, 0.72, 0.2); lever(SW, -40 - 60 * g, true)
  local b = boyAt(XX - 1.25, lerp(254.5, 255.0, k), 90, FH, "numb", { RA = { lerp(80, 96, k) - 12 * g, 0 }, HT = -18, HU = 2 }, T); capOn(b)
  return path(Wp(XX + 4.3, 255.75, 20.0), Wp(XX - 0.8, 255.55, 19.0), 42, 0.16, u, T)
end)
M_WORLD_REST = function() world(0); for _, n in { "Lamp_7", "Lamp_5", "Lamp_Bakery", "Lamp_Pike", "Lamp_8" } do lampSet(n, 0.8) end; for _, q in P:GetChildren() do if q.Name == "DawnRay" then q.SpotLight.Enabled = false end end end
end
