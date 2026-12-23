---------------------------------------------------------------- Scene 8: the masked man, shots s53-s59 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 72.88-82.10 s (frame 0 here = video frame 2186). Cuts = each row's first word in words.json:
-- s53 72.88 "A", s54 73.74 "steel", s55 74.62 "stood", s56 76.06 "You", s57 77.14 "with", s58 78.20 "for",
-- s59 80.24 "I", end 82.10 (black as 'wrist' starts: the edit's).
-- ROOM coordinates as in scene 7 (rx east, rz north, the door at rx 0, rz 0). The hall light is dead: the device in
-- Eli's left hand and the window are the room's light. The cast rig "Man" is never named on screen.
local CUTS = { 72.88, 73.74, 74.62, 76.06, 77.14, 78.20, 80.24, 82.10 }
local T0, END = CUTS[1], CUTS[#CUTS]
local function rv(x, z) return V(-42 - z, 0, 7.5 + x) end
local function RW(x, y, z) return W(-42 - z, y, 7.5 + x) end
local function rd(x, z) return V(-z, 0, x).Unit end
local BEDSIDE = V(2.75, 0, 9.6)
local BACKED = V(3.0, 0, 10.5)                                    -- one step back, against the boxes
local F_DOOR = V(-0.1, 0, -1)
local function at(who, p, f) local r = actor(who); local q, g = rv(p.X, p.Z), rd(f.X, f.Z); put(r, O.X + q.X, 3, q.Z, O.X + q.X + g.X * 20, q.Z + g.Z * 20); return r end
local function bedroomDoor(a) local d = piece("BedroomDoor"); if d then d:PivotTo(home(d) * CFrame.Angles(0, rad(90 - a), 0)) end end   -- the set is built with it open: a = 0 shut, 90 open
local function wallE(on) local w = piece("StoreWallE"); if w then w:PivotTo(home(w) + V(0, on and 0 or -400, 0)) end end

local function room(T, o)   -- the room after the shaking: the top box on the carpet, the hall light dead
  o = o or {}
  local cu = piece("Curtain"); if cu then cu.CFrame = home(cu) * CFrame.Angles(0, 0, rad(2.2) * math.sin(T * 1.3)) end
  local bulb = piece("Bulb"); if bulb then bulb:PivotTo(home(bulb) * CFrame.Angles(rad(4) * math.sin(T * 2.6), 0, rad(2) * math.sin(T * 1.7))) end
  local hl = piece("HallLight"); local sp = hl and hl:FindFirstChild("Sliver"); if sp then sp.Brightness = 3 * (o.hall or 0) end
  local dust = piece("Dust")
  if dust then for i, m in dust:GetChildren() do local h = m:GetAttribute("Home"); if h then m.Position = h + V(math.sin(T * 0.5 + i) * 0.3, math.sin(T * 0.37 + i * 2.1) * 0.4 - 1.2, math.cos(T * 0.43 + i * 1.3) * 0.3) end end end
  local bed = piece("BoxBed")
  if bed then
    for i, b in bed:GetChildren() do
      if b:IsA("Model") then
        local cf = home(b)
        if b.Name == "TopBox" and o.tip ~= 0 then cf = CFrame.new(RW(3.1, 0.62, 6.2)) * CFrame.Angles(0, 0.4, 0) * CFrame.Angles(0, 0, rad(-96))
        else cf = cf + V(0, (o.hop or 0) * (0.7 + 0.3 * math.sin(i * 2.3)), 0) end
        b:PivotTo(cf)
      end
    end
  end
end
local COOL = Color3.fromRGB(170, 214, 255)
local function glow(pos, a, range)
  local h = P.FX; used[h] = true; h.CFrame = CFrame.new(pos)
  h.Pulse.Brightness = 5 * a; h.Pulse.Range = range or 11; h.Pulse.Color = COOL; h.Pulse.Shadows = false; h.Ring.Enabled = false; h.Spikes.Enabled = false
end
-- Eli with the device in his left fist; o.p = where, o.lift = how high, pulse = R8
local function boy(T, o)
  o = o or {}
  local e = at("Eli", o.p or BEDSIDE, o.f or F_DOOR)
  gait(e, "walk", T, { k = 0 })
  pose(e, { LA = o.LA or { lerp(54, 84, o.lift or 0.35), lerp(-10, -22, o.lift or 0.35) }, RA = o.RA or { 8, 4 }, HU = o.HU or 8, HT = o.HT or 0, BF = -(o.lean or 0), BT = o.BT or 0, DY = o.DY or 0 }, true)
  local s = e:GetScale()
  after(function()
    local cf = devIn(e["Left Arm"], s, o.sq or 0, T * 300, o.flip or 1, 0)
    glow((cf * CFrame.new(0, 1.2 * DEV_S, -0.3)).Position, (o.a or 0.8) * (0.85 + 0.15 * math.sin(T * 7)), o.range)
  end)
  return e
end
-- the man: p, f in room coordinates; walk = gait phase time or nil; hood = head down (degrees)
local function man(T, p, f, o)
  o = o or {}
  local m = at("Man", p, f)
  gait(m, "walk", o.walk or T, { k = o.k or 0, rate = 0.85 })
  pose(m, { HU = -(o.hood or 0), HT = o.HT or 0, BF = -(o.lean or 0), LA = o.LA or { 4, 5 }, RA = o.RA or { 4, 5 }, DY = o.DY or 0 }, true)
  return m
end
local MAN_DOOR = V(0, 0, 0.5)

local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = "storagedark", fn = fn } end

-- s53 "A man in a" FULL, low on the carpet inside the room: a shape blocks the dark hall, a boot swings over the
-- threshold and lands (the floor jumps), the second boot and the cloak hem follow
shot(1, "s53 boot", function(t, u, d, T)
  local go = clamp(t / 0.62)
  local z = lerp(-3.4, MAN_DOOR.Z, go)
  local land = bump(t, 0.28, 0.04) + 0.7 * bump(t, 0.6, 0.04)
  man(T, V(0, 0, z), V(0, 0, 1), { walk = t * 1.15, k = 1 - ease(seg(t, 0.5, 0.66)), hood = 26 })
  room(T, { hop = 0.12 * land })
  local l = RW(0.1, 1.5, 0.4)
  local p0 = RW(1.7, 0.9, 5.2); local p1 = p0 + (l - p0) * 0.10
  return shotCam(p0, p1, l, l + V(0, 0.5, 0), u, T, 0.5 + 2 * land), 44
end)

-- s54 "steel mask" MEDIUM on his chest and hood, push 14%: the head comes up out of the hood's shadow and stops dead on us
shot(2, "s54 mask", function(t, u, d, T)
  local up = ease(seg(t, 0.10, 0.5))
  local m = man(T, MAN_DOOR, V(0.2, 0, 1), { hood = lerp(30, 0, up) })
  boy(T, { p = BEDSIDE })
  room(T)
  solve(m)
  local l = m.Head.Position + V(0, -0.3, 0)
  local p0 = l + rd(0.42, 1) * 5.2 + V(0, -0.5, 0); local p1 = p0 + (l - p0) * 0.14
  return shotCam(p0, p1, l, l, u, T, 0.3), 40
end)

-- s55 "stood in the doorway." WIDE from the pillow end of the box bed, PULL 6%: he fills
-- the door, frame right; Eli, frame left, backs one step into the boxes, the device against his chest; his chin comes up to the mask
shot(3, "s55 doorway", function(t, u, d, T)
  local back = ease(seg(t, 0, 0.28))
  local m = man(T, MAN_DOOR, V(0.2, 0, 1), { hood = 0 })
  local e = boy(T, { p = BEDSIDE:Lerp(BACKED, back), lift = 0.15 + 0.3 * back, HU = lerp(2, 20, ease(seg(t, 0.7, 1.0))), DY = 0.03 * math.sin(T * 9) * ease(seg(t, 0.9, 1.1)), lean = -4 * back, flip = 0 })
  face(e, "Eli", "alarm")
  room(T, { hop = 0.08 * bump(t, 0.28, 0.04) })
  local l = RW(1.6, 3.9, 5.0)
  local p1 = RW(6.0, 5.0, 15.5); local p0 = p1 + (l - p1) * 0.06   -- past Eli (frame left, near) to the door (frame right, far): side-on they do not fit a tall frame
  return shotCam(p0, p1, l, l, u, T, 0.4), 44
end)

-- s56 "You have been messing" MEDIUM over the man's shoulder, push 9%: the hood tilts down to him; Eli's right hand
-- creeps across his chest toward the button, stops, moves again; his eyes never leave the mask
shot(4, "s56 messing", function(t, u, d, T)
  local m = man(T, MAN_DOOR + V(0.3, 0, 0.9), V(0.25, 0, 1), { hood = 8 * ease(seg(t, 0, 0.2)), LA = { 4 + 16 * ease(seg(t, 0.52, 0.68)), 5 } })
  local creep = ease(seg(t, 0.28, 0.70)) * 0.7 + ease(seg(t, 0.85, 1.08)) * 0.3
  local e = boy(T, { p = BACKED, lift = 0.45, HU = 18, RA = { lerp(8, 52, creep), lerp(4, -22, creep) }, flip = 0 })
  face(e, "Eli", "alarm")
  room(T)
  solve(m); solve(e)
  local l = e.Head.Position + V(0, -0.6, 0)
  local p0 = ots(m.Head.Position, l, 2.9, 1.5, 0.5); local p1 = p0 + (l - p0) * 0.09
  return shotCam(p0, p1, l, l, u, T, 0.4), 38
end)

-- s57 "with the multiverse" FULL front, push 12%: he takes the last step; the device's three small pictures slide on
-- to his cloak and steel; the mask tilts down to look at them; his gauntlet closes over one, it goes dark
shot(5, "s57 multiverse", function(t, u, d, T)
  local step = ease(seg(t, 0, 0.3))
  local m = man(T, V(0.3, 0, lerp(1.4, 2.6, step)), V(0.25, 0, 1), { walk = t * 1.1, k = 1 - step, hood = 10 * ease(seg(t, 0.44, 0.6)), RA = { 4 + 66 * ease(seg(t, 0.8, 1.0)), 5 - 30 * ease(seg(t, 0.8, 1.0)) } })
  room(T)
  solve(m)
  local s = m:GetScale(); local on = ease(seg(t, 0.26, 0.5))
  for k, n in { "Screen_door", "Screen_page", "Screen_locker" } do
    local c = P["Pic" .. k]; used[c] = true
    local dark = (k == 1) and ease(seg(t, 0.92, 1.0)) or 0
    c.CFrame = m.Torso.CFrame * CFrame.new((k - 2) * 0.6 * s + lerp(2.2, 0, on) * s, (0.5 - 0.42 * (k % 2)) * s, -0.95 * s)
    c.Gui.Pic.Image = FACES[n] or ""; c.Gui.Pic.ImageTransparency = lerp(1, 0.6, on) + 0.4 * dark
  end
  glow(RW(2.6, 3.6, 8.6), 0.9, 14)
  local l = m.Torso.Position + V(0, 0.6, 0)
  local p0 = RW(2.3, 3.8, 9.2); local p1 = p0 + (l - p0) * 0.12
  return shotCam(p0, p1, l, l + V(0, 0.5, 0), u, T, 0.4), 44
end)

-- s58 "for too long, boy." CLOSE on the mask, held: a breath lifts the shoulders; on 'boy' one step, the mask grows a
-- third and the floor thuds; dead still; then his left gauntlet opens into the bottom of the frame
shot(6, "s58 boy", function(t, u, d, T)
  local step = ease(seg(t, 0.7, 1.7))
  local m = man(T, V(lerp(0.3, 1.2, step), 0, lerp(2.6, 3.7, step)), V(0.3, 0, 1), { walk = 0.2 + step * 0.55, k = math.sin(step * math.pi), hood = 6, DY = 0.06 * bump(t, 0.3, 0.12),
    LA = { 4 + 74 * ease(seg(t, 1.3, 1.95)), 5 + 8 * ease(seg(t, 1.3, 1.95)) } })
  room(T, { hop = 0.1 * bump(t, 1.3, 0.04) })
  glow(RW(2.8, 3.6, 9.6), 0.9, 14)
  solve(m)
  local l0 = RW(0.3, m.Head.Position.Y - 0.25, 2.6)
  local p0 = l0 + rd(0.45, 1) * 5.0 + V(0, -0.35, 0)
  local cf = shotCam(p0, p0 + (l0 - p0) * 0.04, l0, l0 + (m.Head.Position - RW(0.3, m.Head.Position.Y, 2.6)) * 0.45, u, T, 0.25 + 0.6 * bump(t, 1.4, 0.06))
  return cf, 36
end)

-- s59 "I reached for the button. He caught my wrist." INSERT, the hero, one unbroken shot, the push stops dead with the
-- arm: his eyes drop to the button, he twists the device up and away and cocks his right hand over it; the man's boot
-- lands; he slams for it; STEEL CLOSES on the wrist and the arm stops; his eyes snap up
local CATCH = 1.49
local MANX, MANZ = 0.6, 10.55   -- measured at the catch frame: his left hand then closes on the boy's right wrist
shot(7, "s59 wrist", function(t, u, d, T)
  local twist = ease(seg(t, 0.05, 0.7)); local cock = ease(seg(t, 0.3, 0.9))
  local slam = clamp((t - 1.1) / (CATCH - 1.1)); slam = slam * slam * 0.62                    -- the arm is 62% of the way when it is caught
  local held = t >= CATCH
  local jolt = held and math.exp(-(t - CATCH) * 14) * math.sin((t - CATCH) * 60) or 0
  local RAu = lerp(lerp(8, 128, cock), 92, slam); local RAo = lerp(lerp(4, 16, cock), -34, slam)
  local e = boy(T, { p = BACKED, f = V(-1, 0, -0.45), LA = { lerp(70, 128, twist), lerp(-16, 8, twist) }, RA = { RAu + 3 * jolt, RAo }, BT = -16 * twist + 10 * slam,
    HU = held and lerp(-18, 22, ease(seg(t, 1.6, 1.68))) or lerp(8, -18, ease(seg(t, 0, 0.14))), lean = 4 * cock, flip = 1 - twist, a = 1 })
  face(e, "Eli", (held and t > 1.6 and "alarm") or (t > 0.3 and "strain") or "alarm")
  -- the man comes the last steps and his left hand is there on the catch
  local come = ease(seg(t, 0.0, 1.05))
  local reach = ease(seg(t, 1.30, CATCH))
  local mp = V(lerp(0.2, MANX, come), 0, lerp(3.7, MANZ, come))   -- he ends WEST of the boy, facing east: his left arm and the boy's right arm are both on the lens side
  local m = man(T, mp, dirLerp(V(0.1, 0, 1), V(1, 0, 0), ease(seg(come, 0.5, 1))), { walk = 0.75 + come * 1.1, k = math.sin(come * math.pi) * 0.9, hood = 12, lean = 6 * reach, LA = { lerp(10, 82, reach) + 2 * jolt, lerp(5, 2, reach) } })
  room(T, { hop = 0.1 * bump(t, 0.82, 0.04) })
  solve(e); solve(m)
  local wrist = handR(e)
  local l = e.Head.Position + rd(-1, -0.45) * 0.75 + V(0, 0.15, 0)   -- a fixed aim: following the wrist swung the whole frame (8 pops)
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(RW(2.6, 5.2, 6.0)); gh.Light.Brightness = 1.1; gh.Light.Range = 13
  local p0 = RW(3.5, 4.4, 2.0); local stop = math.min(u, CATCH / d)   -- from the door side: the boy frame left, the man's arm in from frame right
  local cf = shotCam(p0, p0 + (l - p0) * 0.09, l, l, stop / (CATCH / d), T, 0.5 + 0.8 * math.abs(jolt))
  return cf, 44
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
  bedroomDoor(86); wallE(true)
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
function M.finish() bedroomDoor(90); wallE(true); room(0, { tip = 0, hall = 1 }); P.FX.Pulse.Brightness = 0; P.Ghost.Light.Brightness = 0; cam.CameraType = Enum.CameraType.Fixed end
return M
