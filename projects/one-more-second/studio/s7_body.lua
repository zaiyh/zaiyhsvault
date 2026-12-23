---------------------------------------------------------------- Scene 7: the storage room, shots s46-s52 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 60.62-72.88 s (frame 0 here = video frame 1819). Cuts = each row's first word in words.json:
-- s46 60.62 "door", s47 63.02 "The", s48 64.15 "There", s49 65.38 "back", s50 67.10 "Every", s51 69.06 "another",
-- s52 71.40 "Then", s53 72.88.
-- ROOM coordinates (rx east, rz north; the door is in the south wall at rx 0, the black window in the north wall at
-- rz 20.3, the box bed along the east wall rx 4..9, rz 5..14.5). rx = world +Z, rz = world -X (the set's RoomFrame).
local CUTS = { 60.62, 63.02, 64.15, 65.38, 67.10, 69.06, 71.40, 72.88 }
local T0, END = CUTS[1], CUTS[#CUTS]
local function rv(x, z) return V(-42 - z, 0, 7.5 + x) end        -- room floor point -> set-local
local function RW(x, y, z) return W(-42 - z, y, 7.5 + x) end     -- room point -> world
local function rd(x, z) return V(-z, 0, x).Unit end              -- room direction -> set-local direction
local BEDSIDE = V(2.75, 0, 9.6)                                   -- where his shins stop: the edge of the bed that is not there
local F_BED = V(0.64, 0, 0.77)                                    -- turned to the boxes, still 3/4 to the window lens
local F_DOOR = V(0.1, 0, -1)                                      -- later: his back to the window, facing the door
local function eli(p, f) local e = actor("Eli"); local q, g = rv(p.X, p.Z), rd(f.X, f.Z); put(e, O.X + q.X, 3, q.Z, O.X + q.X + g.X * 20, q.Z + g.Z * 20); return e end
local function bedroomDoor(a) local d = piece("BedroomDoor"); if d then d:PivotTo(home(d) * CFrame.Angles(0, rad(90 - a), 0)) end end   -- the set is built with it open: a = 0 shut, 90 open

-- the room's own life: R1 curtain, R2 dust in the sliver, R5 bulb cord, the hall light (hall 0..1), the boxes (hop =
-- studs up, tip 0..1 = the top box goes over the edge and lands on the carpet by the door side of the bed)
local function room(T, o)
  o = o or {}
  local cu = piece("Curtain"); if cu then cu.CFrame = home(cu) * CFrame.Angles(0, 0, rad(2.2) * math.sin(T * 1.3)) end
  local bulb = piece("Bulb"); if bulb then bulb:PivotTo(home(bulb) * CFrame.Angles(rad(3 + 9 * (o.shake or 0)) * math.sin(T * (2.1 + 9 * (o.shake or 0))), 0, rad(2) * math.sin(T * 1.7))) end
  local hl = piece("HallLight"); local sp = hl and hl:FindFirstChild("Sliver"); if sp then sp.Brightness = 3 * (o.hall or 1) end
  local dust = piece("Dust")
  if dust then for i, m in dust:GetChildren() do local h = m:GetAttribute("Home"); if h then m.Position = h + V(math.sin(T * 0.5 + i) * 0.3, math.sin(T * 0.37 + i * 2.1) * 0.4 - 1.2 * (o.fall or 0), math.cos(T * 0.43 + i * 1.3) * 0.3) end end end
  local bed = piece("BoxBed")
  if bed then
    for i, b in bed:GetChildren() do
      if b:IsA("Model") then
        local cf = home(b)
        local hop = (o.hop or 0) * (0.7 + 0.3 * math.sin(i * 2.3))
        if b.Name == "TopBox" and (o.tip or 0) > 0 then
          local k = o.tip; local fall = k * k
          cf = CFrame.new(RW(lerp(5.4, 3.1, k), lerp(3.9, 0.62, fall), lerp(6.5, 6.2, k)) - O + O) * CFrame.Angles(0, 0.4, 0) * CFrame.Angles(0, 0, rad(-96) * ease(k))
        else cf = cf + V(0, hop, 0) end
        b:PivotTo(cf)
      end
    end
  end
end
-- the device's light: a point of light at `pos`; a = strength 0..1, col = colour, shadows for the flare
local function glow(pos, a, col, range, shadows)
  local h = P.FX; used[h] = true; h.CFrame = CFrame.new(pos)
  h.Pulse.Brightness = 5 * a; h.Pulse.Range = range or 9; h.Pulse.Color = col or Color3.fromRGB(190, 220, 255); h.Pulse.Shadows = shadows == true
  h.Ring.Enabled = false; h.Spikes.Enabled = false
end
local COOL, WHITE = Color3.fromRGB(170, 214, 255), Color3.fromRGB(255, 252, 244)

local S = {}
local function shot(k, name, fn, mood) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = mood or "storage", fn = fn } end

-- s46 "door. Boxes where my bed should've been." WIDE from the window side over the boxes to the lit door, HOLD: he
-- walks in out of the hall light with a hand out for a bed post, the hand lands on cardboard, his shins stop at the
-- edge of a bed that is not there; his eyes run the shape foot to pillow; the look goes out of him
local WALK = { V(0, 0, 0.4), V(1.3, 0, 5.2), BEDSIDE }
local WLEN = (WALK[2] - WALK[1]).Magnitude + (WALK[3] - WALK[2]).Magnitude
shot(1, "s46 boxes", function(t, u, d, T)
  bedroomDoor(86 + 3 * bump(t, 0.05, 0.05))
  local go = ease(seg(t, 0.1, 0.92))
  local p, dir = path(WALK, WLEN * go)
  local turn = ease(seg(t, 0.75, 1.15))
  local f = dirLerp(V(dir.X, 0, dir.Z), F_BED, turn)
  local e = eli(p, f)
  local reach = ease(seg(t, 0.3, 0.62)); local flat = ease(seg(t, 0.62, 0.8))
  local run = ease(seg(t, 1.39, 1.85))                                  -- eyes foot -> pillow
  gait(e, "walk", t, { k = ease(seg(t, 0.1, 0.25)) * (1 - ease(seg(t, 0.78, 0.95))), rate = 1.15, RA = { lerp(8, 64, reach) - 22 * flat, 6 }, LA = { 6, 4 } })
  pose(e, { HU = lerp(2, -14, ease(seg(t, 0.85, 1.2))) + 6 * run - 5 * ease(seg(t, 1.92, 2.2)), HT = lerp(0, -30, turn) + 44 * run, BF = -3 * flat }, true)
  face(e, "Eli", t > 1.6 and "hurt" or "numb")
  room(T)
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(1.5, 5.5, 15.5)); gh.Light.Brightness = 0.9; gh.Light.Range = 14
  local l0, l1 = RW(1.0, 3.5, 3.0), RW(2.5, 3.6, 8.5)
  local p0 = RW(4.3, 4.4, 17.2); local p1 = p0 + (l1 - p0) * 0.16
  return shotCam(p0, p1, l0, l1, u, T, 0.5), 44
end)

-- s47 "The button lit up." MEDIUM 3/4 over the box corner, push 18%: light pulses through the cloth at his ribs and
-- catches his chin; he looks down, opens the blazer, and it is out in his left hand, rings turning on their own
shot(2, "s47 lit", function(t, u, d, T)
  local e = eli(BEDSIDE, F_BED)
  local look = ease(seg(t, 0.26, 0.4)); local open = ease(seg(t, 0.41, 0.55)); local out = ease(seg(t, 0.55, 0.72))
  gait(e, "walk", T, { k = 0 })
  pose(e, { RA = { lerp(42, 10, ease(seg(t, 0.3, 0.6))), 6 }, LA = { lerp(6, 58, open) + 14 * out, lerp(4, -34, open) + 26 * out }, HU = lerp(-6, -26, look) + 8 * out, HT = -30 * (1 - look), BF = -4 * look }, true)
  face(e, "Eli", t > 0.63 and "dread" or "numb")
  room(T)
  local s = e:GetScale()
  after(function()
    local ribs = (e.Torso.CFrame * CFrame.new(-0.5 * s, -0.1 * s, -0.55 * s)).Position
    local pulse = bump(t, 0.16, 0.06) * 0.5 + 0.35 * ease(seg(t, 0.22, 0.45)) * (0.8 + 0.2 * math.sin(T * 11))
    if out > 0.2 then
      local cf = devIn(e["Left Arm"], s, 0, T * 220, 0, 0)
      local k = ease(seg(out, 0.2, 0.9))   -- the light rides up with the device: a jump from ribs to hand was a pop
      glow(ribs:Lerp((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, k), lerp(pulse, 0.75 + 0.1 * math.sin(T * 9), k), COOL, lerp(6, 9, k))
    else glow(ribs, pulse, COOL, 6) end
  end)
  solve(e)
  local l = e.Head.Position + V(0, -0.5, 0)
  local p0 = RW(7.6, 4.7, 14.0); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.4), 40
end)

-- the boy with the device in his left hand, facing the door (s48-s52): lift = how high he holds it, lean = into it
local function holder(T, o)
  local e = eli(BEDSIDE, F_DOOR)
  gait(e, "walk", T, { k = 0 })
  pose(e, { LA = { lerp(54, 84, o.lift or 0), lerp(-10, -22, o.lift or 0) }, RA = o.RA or { 8, 4 }, HU = o.HU or -16, HT = o.HT or 0, BF = -(o.lean or 0), DY = o.DY or 0 }, true)
  local s = e:GetScale()
  after(function()
    local cf = devIn(e["Left Arm"], s, o.sq or 0, T * 220, o.flip or 0, o.tilt or 0)
    local col = o.col or COOL
    glow((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, o.a or 0.8, col, o.range or 9, o.shadows)
    if o.pic then screen(cf, o.pic, o.static) end
  end)
  return e
end
local function front(e, dist, y, side)   -- a lens in front of him
  local q = rv(BEDSIDE.X, BEDSIDE.Z); local f = rd(F_DOOR.X, F_DOOR.Z)
  return O + q + f * dist + V(-f.Z, 0, f.X) * (side or 0) + V(0, y, 0)
end

-- s48 "There I was on the screen," INSERT over the device to his eyes, push 9%: he tilts it to us and himself, static,
-- then a face: his; the picture pulls back to the whole boy mid-lunge; he brings it closer, its light on his cheek
shot(3, "s48 screen", function(t, u, d, T)
  local close = ease(seg(t, 0.65, 0.9))
  local e = holder(T, { lift = 0.3 + 0.25 * close, flip = ease(seg(t, 0, 0.12)), HU = -20 + 8 * close, lean = 4 * close, pic = t < 0.3 and "Screen_face" or "Screen_lunge", static = (t > 0.28 and t < 0.32), a = 0.8 + 0.2 * math.sin(T * 23) * ease(seg(t, 0.9, 1.0)) })
  face(e, "Eli", "dread")
  room(T)
  solve(e)
  local l = e.Head.Position:Lerp(handL(e) + V(0, 0.7, 0), 0.6)
  local p0 = l + rd(F_DOOR.X, F_DOOR.Z) * 6.0 + V(0, -0.2, 0); local p1 = p0 + (l - p0) * 0.14
  return shotCam(p0, p1, l, l, u, T, 0.3), 36
end)

-- s49 "back in the headlights." MEDIUM front, push 18%: he leans in; the screen flares WHITE from below and his shadow
-- jumps up the boxes; his own right hand has come up, half out, the boy's pose; the light cuts back, he sees the hand, it sinks
shot(4, "s49 headlights", function(t, u, d, T)
  local flare = ease(seg(t, 0.47, 0.56)) * (1 - ease(seg(t, 0.95, 1.05)))
  local hand = ease(seg(t, 0.5, 0.68)) * (1 - ease(seg(t, 1.25, 1.7)))
  local sees = ease(seg(t, 1.1, 1.22))
  local e = holder(T, { lift = 0.4, flip = 1, lean = 6 * ease(seg(t, 0, 0.3)) - 3 * flare, HU = lerp(-12, -2, flare) - 14 * sees * (1 - ease(seg(t, 1.5, 1.72))), HT = -26 * sees,
    RA = { 8 + 62 * hand, 4 + 22 * hand }, a = 0.8 + 0.9 * flare, col = COOL:Lerp(WHITE, flare), range = 9 + 9 * flare, shadows = flare > 0.05, pic = "Screen_lunge" })
  face(e, "Eli", (flare > 0.3 and "alarm") or "dread")
  room(T)
  solve(e)
  local l = e.Head.Position + V(0, -0.2, 0)
  local p0 = front(e, 9.0, 4.0, -1.6); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.5), 40
end)

-- s50 "Every time I'd pressed it," s48's lens, push 9%: the plunger sinks by itself three times; each press brings up
-- a boy left behind (the shut classroom door, the ruined page, the blue locker), then all three look out at him
shot(5, "s50 pressed", function(t, u, d, T)
  local sq = bump(t, 0.02, 0.05) + bump(t, 0.70, 0.05) + bump(t, 1.24, 0.05)
  local pic = (t < 0.70 and "Screen_door") or (t < 1.24 and "Screen_page") or (t < 1.42 and "Screen_locker") or "Screen_three"
  local st = (t > 0.66 and t < 0.72) or (t > 1.20 and t < 1.26) or (t > 1.38 and t < 1.44)
  local e = holder(T, { lift = 0.5, flip = 1, sq = math.min(sq, 1), HU = -12, lean = 4, pic = pic, static = st, a = 0.8 + 0.5 * math.min(sq, 1) })
  face(e, "Eli", "dread")
  room(T)
  solve(e)
  local l = e.Head.Position:Lerp(handL(e) + V(0, 0.7, 0), 0.6)
  local p0 = l + rd(F_DOOR.X, F_DOOR.Z) * 5.4 + V(0, -0.2, 0); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.3), 36
end)

-- s51 "another me had taken my place." CLOSE, held (4% push), the black window beside his head: his eyes go to his own
-- hand on the button, his brows drop, the device lowers an inch, he sinks back against a box; in the glass a second
-- Eli, lit white from the right, still looks at us when he looks down
shot(6, "s51 another", function(t, u, d, T)
  local low = ease(seg(t, 1.2, 1.5)); local sink = ease(seg(t, 1.7, 2.3))
  local e = holder(T, { lift = 0.4 - 0.15 * low - 0.2 * sink, flip = 1, HU = lerp(-12, -24, ease(seg(t, 0.3, 0.45))) + 14 * ease(seg(t, 1.48, 1.7)), HT = 6 * sink, lean = -5 * sink, DY = -0.35 * sink, a = 0.7, pic = "Screen_three" })
  face(e, "Eli", t > 0.98 and "numb" or "dread")
  -- the other Eli outside the glass: he does not copy him
  local o = actor("OtherEli"); local q, g = rv(-0.7, 21.6), rd(0.1, -1)
  put(o, O.X + q.X, 3, q.Z, O.X + q.X + g.X * 20, q.Z + g.Z * 20, { dy = 1.9 }); gait(o, "walk", T, { k = 0 }); pose(o, { RA = { 30, 30 }, HU = -4 }, true)
  face(o, "Eli", "alarm")
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(-3.0, 6.6, 22.4)); gh.Light.Brightness = 3.2
  room(T)
  solve(e)
  local l = e.Head.Position + V(0, 0.15, 0) + rd(-1, 0) * 0.55
  local p0 = RW(3.3, 4.5, 2.4); local p1 = p0 + (l - p0) * 0.04
  return shotCam(p0, p1, l, l, u, T, 0.25), 36
end)

-- s52 "Then the floor shook." WIDE from the window, PULL 8%: the bulb cord trembles; first hit, the boxes hop and dust
-- drops, his hand grabs the stack; second hit, the top box goes over and bursts; the hall light pops and dies; he looks at the door
shot(7, "s52 shook", function(t, u, d, T)
  local h1, h2 = bump(t, 0.47, 0.05), bump(t, 0.71, 0.05)
  local tip = ease(seg(t, 0.68, 1.0))
  local dead = t > 0.9 and (t < 0.94 and 1.6 or 0) or 1
  local grab = ease(seg(t, 0.44, 0.56))
  local e = holder(T, { lift = 0.5 + 0.3 * grab, flip = 1, RA = { 8 + 40 * grab, 4 + 58 * grab }, HU = lerp(-16, 6, ease(seg(t, 0.4, 0.5))), HT = 10 * ease(seg(t, 1.0, 1.15)), DY = 0.12 * (h1 + h2), lean = 6 * grab, a = 0.8 })
  face(e, "Eli", t > 0.44 and "alarm" or "numb")
  room(T, { hop = 0.2 * h1 + 0.26 * h2, tip = tip, hall = dead, shake = ease(seg(t, 0, 0.4)) * (1 - 0.5 * ease(seg(t, 1.0, 1.4))), fall = ease(seg(t, 0.44, 1.2)) })
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(0.5, 5.5, 14.5)); gh.Light.Brightness = 1.2; gh.Light.Range = 14   -- moonlight on his back and the boxes
  local l = RW(3.0, 3.0, 7.5)
  local p1 = RW(-3.4, 4.3, 18.9); local p0 = p1 + (l - p1) * 0.08
  local cf = shotCam(p0, p1, l, l, u, T, 0.6 + 2.2 * (h1 + h2))
  return cf * CFrame.Angles(0, 0, rad(1.5) * (h1 - h2)), 44
end)

---------------------------------------------------------------- driver (same contract as the other shot files)
local M = {}
function M.count() return math.floor((END - T0) * FPS + 0.5) end
M.total, M.ACTORS, M.PROPS, M.OSCam = M.count(), A, P, OSCam
function M.cuts() local o = {}; for _, s in S do o[#o + 1] = s.name:match("^%S+") .. " " .. math.floor((s.t0 - T0) * FPS + 0.5) end; return table.concat(o, "\n") end
function M.camlog() local o = {}; for k, v in OSCam.LOG do o[#o + 1] = k .. " " .. tostring(v) end; table.sort(o); return table.concat(o, "\n") end
local function shotAt(T) local k = 1; for j, s in S do if s.t0 <= T + 1e-6 then k = j end end; return k end
local loaded = false
local function run(s, t, u, T)
  table.clear(used); table.clear(AFTER)
  for _, r in A:GetChildren() do park(r) end
  for _, p in P:GetChildren() do park(p) end
  P.FX.Pulse.Brightness = 0; P.Ghost.Light.Brightness = 0
  bedroomDoor(86)
  local cf, vf = s.fn(t, u, s.d, T)
  for r in used do if r:IsA("Model") and r:FindFirstChild("HumanoidRootPart") then solve(r) end end
  for _, f in AFTER do f() end
  for _, r in A:GetChildren() do if not used[r] then park(r) end end
  return cf, vf
end
function M.frame(i)
  ensureH()
  OSCam.SKIP = { P }; OSCam.ACTORS = A; OSCam.FG = workspace:FindFirstChild("OSFG"); OSCam.prep = solve; OSCam.frame()
  Act.setClip(function(r, n, tt) R.clip(r, n, tt) end)
  if not loaded then preFaces(); loaded = true end
  local T = T0 + i / FPS
  local s = S[shotAt(T)]; local t = T - s.t0; local u = t / s.d
  Moods.apply(s.mood)
  local cf, vf = run(s, t, u, T)
  cam.CameraType = Enum.CameraType.Scriptable
  cam.CFrame = cf * CFrame.Angles(0, 0, rad(90))
  cam.FieldOfView = math.deg(2 * math.atan(math.tan(rad(vf) / 2) * 9 / 16))
  M.view = { cf = cf, vfov = vf }
  return string.format("%d %s set=%s", i, s.name:match("^%S+"), s.mood)
end
function M.tile(p, fov) cam.CFrame = M.view.cf * CFrame.Angles(rad(p), 0, 0); cam.FieldOfView = fov; return string.format("%.4f", M.view.vfov) end
function M.finish() bedroomDoor(90); room(0); P.FX.Pulse.Brightness = 0; P.Ghost.Light.Brightness = 0; cam.CameraType = Enum.CameraType.Fixed end
return M
