---------------------------------------------------------------- Scene 5: home, the front entry, shots s34-s40 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 43.05-52.91 s (frame 0 here = video frame 1292). Cuts = each row's first word in words.json:
-- s34 43.05 "At", s35 43.91 "ran", s36 44.82 "That", s37 46.14 "I", s38 47.83 "She", s39 49.62 "What's", s40 51.53 "I", s41 52.91.
-- The three stand on one line from the door: Eli on the doormat (0, 1.6), Mia and Mom 5 to 6 studs in, a little east,
-- so the hall lens of s40 finds them behind him. A portrait frame holds people who stand in a row along the lens only.
local CUTS = { 43.05, 43.91, 44.82, 46.14, 47.83, 49.62, 51.53, 52.91 }
local T0, END = CUTS[1], CUTS[#CUTS]
local N, S_, WE = V(0, 0, 1), V(0, 0, -1), V(-1, 0, 0)
local DOOR0 = V(0.2, 0, -1.6)          -- Mia on the threshold at the cut
local HUG = V(1.8, 0, 6.1)             -- Mia against Mom's hip
local MOM0, MOM1 = V(1.4, 0, 12.4), V(2.0, 0, 7.2)
local MAT = V(0, 0, 1.6)
local T_HIT = CUTS[2] + 0.39           -- 'Mom': she hits Mom's hip
local T_ARM = CUTS[5] + 0.78           -- 'around': Mom's arm lands round Mia
local EP = { V(0, 0, 2.1), V(-2.2, 0, 6.4), V(-8, 0, 7.2) }   -- Eli's walk to the hall (s40)

---------------------------------------------------------------- the three of them, by video time (so every cut finds them where the last shot left them)
local function eliAt(T)   -- the doormat: in behind her, slows, wipes his feet; half a step in on 'Mom' (s37); s40 walks to the hall
  local e = actor("Eli")
  local a = ease(seg(T, T0 + 0.12, T0 + 1.0))
  local stepIn = ease(seg(T, CUTS[4] + 1.35, CUTS[4] + 1.62)) * 0.5
  local p = V(0.1, 0, -5.2):Lerp(MAT, a) + V(0, 0, stepIn)
  local f = N
  local gx = math.max(0, T - (CUTS[7] + 0.36)); local go = 4.4 * (gx - 0.2 * (1 - math.exp(-gx / 0.2)))   -- eased start: full speed on frame one was a pop
  if go > 0 then local q, d = path(EP, go); p = q; f = dirLerp(N, d, ease(seg(T, CUTS[7] + 0.3, CUTS[7] + 0.6))) end
  put(e, O.X + p.X, 3, p.Z, O.X + p.X + f.X * 20, p.Z + f.Z * 20)
  if a < 1 then gait(e, "jog", T, { k = 1 - 0.6 * a })
  elseif T >= CUTS[7] then gait(e, "walk", T - CUTS[7], { k = 0.9 * ease(seg(T, CUTS[7] + 0.3, CUTS[7] + 0.75)), rate = 1.0 })   -- one driver for the whole shot
  else clip(e, "breathing_idle", T) end
  return e, a, go
end
local function miaAt(T)   -- runs from the door to Mom; after the hit she stands against her
  local m = actor("Mia")
  local k = seg(T, T0 - 0.05, T_HIT)
  local back = ease(seg(T, T_HIT, T_HIT + 0.15)) * 0.3 + ease(seg(T, CUTS[5] + 1.3, CUTS[5] + 1.7)) * 0.5   -- Mom rocks back a step; later half a step back with her
  local p = DOOR0:Lerp(HUG, k) + V(0.06, 0, back)
  local f = (MOM1 - HUG).Unit
  put(m, O.X + p.X, 3, p.Z, O.X + p.X + f.X * 20, p.Z + f.Z * 20)
  if k < 1 then gait(m, "run", T, { k = 0.9 }) else clip(m, "breathing_idle", T) end
  return m, k, p
end
local function momAt(T)   -- out of the kitchen with the towel, meets her, rocks back a step; half a step back with her in s38
  local mo = actor("Mom")
  local k = ease(seg(T, T0 + 0.25, T_HIT - 0.04))
  local back = ease(seg(T, T_HIT, T_HIT + 0.15)) * 0.3 + ease(seg(T, CUTS[5] + 1.3, CUTS[5] + 1.7)) * 0.5
  local p = MOM0:Lerp(MOM1, k) + V(0.06, 0, back)
  local f = (MAT - MOM1).Unit
  put(mo, O.X + p.X, 3, p.Z, O.X + p.X + f.X * 20, p.Z + f.Z * 20)
  if k < 1 and k > 0 then gait(mo, "walk", T, { k = 0.8 }) else clip(mo, "breathing_idle", T) end
  towel(mo, 14 * bump(T, T_HIT + 0.08, 0.12))
  return mo, k, p
end
local function entry(T)   -- the room: door open behind him, the draught on the coats while it swings, leaves in over the mat
  local sw = seg(T, T0 - 0.2, T0 + 0.3)
  frontDoor(lerp(35, 94, ease(sw)) + 5 * bump(T, T0 + 0.36, 0.08))
  world(T, math.max(0, 1 - (T - T0) / 2.2))
  leaves(T, seg(T, T0 - 0.1, T0 + 1.1))
end
-- the hug: Mia's arms round Mom's hips (outside them), Mom's right hand on her head, bending to her
local function hug(m, mo, T, bend, stroke)
  pose(m, { RA = { 78, 14 }, LA = { 78, 14 }, HU = -8, BF = -4 })
  pose(mo, { BF = -6 - 10 * bend, HU = -14 - 12 * bend, RA = { 50 + 6 * math.sin(T * 5) * (stroke or 0), -30 }, LA = { 20, 6 } })
end

local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = "entry", fn = fn } end

-- s34 "At home, she" WIDE from the hall-mouth side to the front door, push 5%: the door swings open on the dusk street,
-- Mia is through it and across the hall, Eli comes in behind and slows on the mat
shot(1, "s34 home", function(t, u, d, T)
  entry(T)
  local m = miaAt(T); face(m, "Mia", "scared"); bag(m, 0.1 * math.sin(T * 14))
  local e = eliAt(T); face(e, "Eli", "glad")
  local mo = momAt(T); face(mo, "Mom", "worried2")
  local p0 = W(-4.4, 3.5, 12.6); local l = W(0.4, 3.5, 1.2)
  return shotCam(p0, p0 + (l - p0) * 0.05, l, l, u, T, 0.7), 44
end)

-- s35 "ran to Mom." FULL from beside the mat, 3/4 on the two of them (over Eli his backpack filled the frame), push: three running steps and she hits
-- Mom's hip; Mom rocks back a step, the towel swings, her hand lands on Mia's head
shot(2, "s35 ran", function(t, u, d, T)
  entry(T)
  local m, k = miaAt(T); local mo, mk = momAt(T)
  local hit = T >= T_HIT
  face(m, "Mia", "scared"); bag(m, hit and 0 or 0.1 * math.sin(T * 14))
  if hit then hug(m, mo, T, ease((t - 0.75) / 0.15), 0) else
    pose(mo, { RA = { 46 * mk, 20 }, LA = { 46 * mk, 20 }, BF = -4 * mk }, true) end   -- her arms come open as she walks
  face(mo, "Mom", t > 0.62 and "happy" or "worried2")
  local e = eliAt(T); face(e, "Eli", "glad")
  local wave = ease((t - 0.45) / 0.4)
  pose(e, { LA = { 30 * wave, 12 * wave }, HU = 2 })
  local l = W(1.9, 3.3, 6.7)
  local p0 = W(6.2, 3.7, 1.3); local p1 = p0 + (l - p0) * 0.10
  return shotCam(p0, p1, l, l, u, T, 0.7), 44
end)

-- s36 "That boy saved me." MEDIUM over Mom's shoulder, push 9%: Mia stands side-on, her whole arm straight back at Eli
-- on the mat; on 'saved' she grabs her own bag loop and yanks herself back a step to show how; then looks back at him, proud
shot(3, "s36 thatboy", function(t, u, d, T)
  entry(T)
  local mo, _, mp = momAt(T); local m, _, p = miaAt(T)
  local turn = ease(t / 0.36)   -- 0.14 s was a pop: a quarter turn in 4 frames
  local yank = bump(t, 0.66, 0.1); local look = ease((t - 0.98) / 0.2)
  local stepb = 0.9 * ease(t / 0.14) + 0.35 * ease((t - 0.58) / 0.12)                 -- half a step off Mom, then the yank takes her back toward him
  local f = dirLerp((MOM1 - HUG).Unit, V(-1, 0, 0), turn)                    -- side-on, facing west: her right arm is the one toward the door
  local q = p + (MAT - p).Unit * stepb
  put(m, O.X + q.X, 3, q.Z, O.X + q.X + f.X * 20, q.Z + f.Z * 20); clip(m, "breathing_idle", T)
  local grab = ease((t - 0.52) / 0.1) * (1 - ease((t - 0.9) / 0.12))
  local jab = 8 * bump(t, 0.42, 0.07)
  pose(m, { RA = { 6 + jab, lerp(86 + jab, 30, grab) }, LA = { 8 + 58 * grab, 4 - 40 * grab }, HT = lerp(72, -18, look), HU = 6 + 6 * bump(t, 0.85, 0.1),   -- her hand goes to her own strap at the chest (up at the loop it covered her face) HU = 6 + 6 * bump(t, 0.75, 0.1),
    BF = 10 * yank, DY = 0.12 * bump(t, 0.75, 0.12) })
  face(m, "Mia", said(T, 44.82, 45.95) and "talk" or "")
  bag(m, 0.35 * yank)
  pose(mo, { BF = -8, HU = lerp(-22, -4, look), HT = 4, RA = { 40 + 5 * math.sin(T * 5), -30 }, LA = { 6, 2 } })   -- strokes her hair; her eyes go from her to him
  face(mo, "Mom", "happy")
  local e = eliAt(T); face(e, "Eli", "glad"); pose(e, { LA = { 18, 8 } })
  solve(mo); solve(m)
  local l = m.Head.Position + V(0, -0.45, -0.3)
  local p0 = l + V(-3.9, 0.7, 3.1); local p1 = p0 + (l - p0) * 0.09   -- Mom's left side: on her right the lens sat inside her reaching arm
  return shotCam(p0, p1, l, l, u, T, 0.6), 38
end)

-- s37 I said, "I'm okay, Mom." MEDIUM front on Eli in the open door, the dusk street behind him, push 18%: a proud
-- breath, he looks at his palms, turns them to her, and the wave ends as an open hand; half a step in, waiting for the hug
shot(4, "s37 imokay", function(t, u, d, T)
  entry(T)
  local e = eliAt(T)
  local palms = ease((t - 0.3) / 0.14); local show = ease((t - 0.66) / 0.14); local wave = ease((t - 1.12) / 0.16)
  pose(e, { DY = 0.06 * bump(t, 0.12, 0.1), HU = lerp(lerp(4, -20, palms), 6, show),
    RA = { lerp(lerp(8, 44, palms), 58, show) * (1 - 0.7 * wave), lerp(4, 14, show) },
    LA = { lerp(lerp(lerp(8, 44, palms), 58, show), 112, wave), lerp(lerp(4, 14, show), 26, wave) } })
  face(e, "Eli", said(T, 46.84, 47.62) and "glad_talk" or "glad")
  local nb = actor("Neighbour1"); local nx = -9 + 3.2 * t   -- a neighbour going home along the far pavement
  put(nb, O.X + nx, 3, -21.6, O.X + nx + 20, -21.6); gait(nb, "walk", T, { k = 0.8 })
  solve(e)
  local l = e.Head.Position + V(0, -0.55, 0)
  local p0 = W(0.55, 4.15, 7.0); local p1 = p0 + (l - p0) * 0.18
  return shotCam(p0, p1, l, l, u, T, 0.5), 40
end)

-- s38 "She put an arm around my sister." FULL past Eli's raised hand, pull 8%: Mom straightens, her right arm lifts (it
-- could be for him), swings the other way and lands round Mia's shoulders; she draws her to her hip and half a step back
shot(5, "s38 arm", function(t, u, d, T)
  entry(T)
  local mo = momAt(T); local m, _, p = miaAt(T)
  local lift = ease((t - 0.23) / 0.24); local swing = ease((t - 0.53) / 0.22); local landed = ease((t - 0.78) / 0.1)
  -- Mia has turned round to him and stands at Mom's left hip, beaming at him, then looks up at Mom
  local q = p + V(-1.85, 0, 0.55); local f = (MAT - q).Unit
  put(m, O.X + q.X, 3, q.Z, O.X + q.X + f.X * 20, q.Z + f.Z * 20); clip(m, "breathing_idle", T)
  local up = ease((t - 1.2) / 0.2)
  pose(m, { HU = 4 + 22 * up, HT = -34 * up, BT = 6 * landed, RA = { 8, 4 }, LA = { 8, 4 } }); face(m, "Mia", ""); bag(m, 0)
  pose(mo, { BF = lerp(-8, 0, ease(t / 0.2)), HU = lerp(-4, -10, swing), HT = lerp(0, 16, swing),
    RA = { lerp(8, 62, lift) * (1 - swing) + 10 * swing, 6 }, LA = { lerp(10, 52, swing) + 4 * math.sin(T * 6) * ease((t - 1.2) / 0.1), lerp(4, 30, swing) - 8 * landed } })
  face(mo, "Mom", "happy")
  local e = eliAt(T); face(e, "Eli", t > 0.6 and "flat" or "glad")
  pose(e, { LA = { lerp(112, 96, ease((t - 0.55) / 0.2)), 26 }, RA = { 16, 14 }, HU = 4 })
  solve(e); solve(mo)
  local hd = handL(e)
  local l = mo.Head.Position:Lerp(m.Head.Position, 0.5) + V(0, 0.1, 0)
  local p1 = V(hd.X - 0.75, hd.Y + 0.95, hd.Z - 3.0); local p0 = p1 + (l - p1).Unit * 0.7
  return shotCam(p0, p1, l, l, u, T, 0.6), 42
end)

-- s39 "What's your name, sweetheart?" CLOSE on Eli past Mom's cheek and hair, held (4% push): the smile still there,
-- flat; on 'name' his eyes go between hers; on 'sweetheart' it is gone, the hand sinks, the shoulders drop; silence;
-- then his eyes leave her for the hall
shot(6, "s39 name", function(t, u, d, T)
  entry(T)
  local mo, _, mp = momAt(T); local m, _, p = miaAt(T)
  local q = p + V(-1.85, 0, 0.55); local f = (MAT - q).Unit
  put(m, O.X + q.X, 3, q.Z, O.X + q.X + f.X * 20, q.Z + f.Z * 20); clip(m, "breathing_idle", T); pose(m, { HU = 20, HT = -30 }); face(m, "Mia", ""); bag(m, 0)
  local lean = ease(t / 0.3)
  pose(mo, { BF = -14 * lean, HU = 4, HT = 0, BT = 6, LA = { 52 + 4 * math.sin(T * 4), 22 }, RA = { 10, 6 } }); face(mo, "Mom", "happy")
  local e = eliAt(T)
  local sink = ease((t - 0.75) / 0.3); local away = ease((t - 1.45) / 0.25)
  local dart = (t > 0.38 and t < 0.75) and (math.floor((t - 0.38) / 0.067) % 2 == 0 and 5 or -5) or 0
  pose(e, { LA = { lerp(96, 10, sink), lerp(26, 6, sink) }, RA = { 16 * (1 - sink) + 6, 10 }, DY = -0.07 * sink, BF = 3 * sink, HU = lerp(5, 1, sink), HT = dart - 46 * away })
  face(e, "Eli", t < 0.38 and "glad" or (t < 1.3 and "flat" or "hurt"))
  solve(e); solve(mo)
  local l = e.Head.Position + V(0, 0.02, 0)
  local p0 = ots(mo.Head.Position, l, 1.1, 1.5, 0.3); local p1 = p0 + (l - p0) * 0.06
  return shotCam(p0, p1, l, l, u, T, 0.35), 34
end)

-- s40 "I looked down the hall." MEDIUM from the hall mouth, the lens drawing back ahead of him: his eyes, then his head,
-- turn to the hall; three steps off the mat toward us; Mom turns after him with her hand still in Mia's hair
shot(7, "s40 hall", function(t, u, d, T)
  entry(T)
  local mo, _, mp = momAt(T); local m, _, p = miaAt(T)
  local e, _, go = eliAt(T)
  local after_ = ease((t - 0.9) / 0.4)
  local q = p + V(-1.85, 0, 0.55)
  local mf = dirLerp((MAT - q).Unit, WE, 0.5 * after_)
  put(m, O.X + q.X, 3, q.Z, O.X + q.X + mf.X * 20, q.Z + mf.Z * 20); clip(m, "breathing_idle", T); pose(m, { HU = 8, HT = 30 * ease((t - 0.5) / 0.3) }); face(m, "Mia", ""); bag(m, 0)
  local f0 = (MAT - MOM1).Unit; local f = dirLerp(f0, WE, 0.7 * after_)
  put(mo, O.X + mp.X, 3, mp.Z, O.X + mp.X + f.X * 20, mp.Z + f.Z * 20); clip(mo, "breathing_idle", T)
  pose(mo, { HT = 24 * ease((t - 0.5) / 0.4), LA = { 50, 24 }, RA = { 10, 6 } }); face(mo, "Mom", "worried2")
  local look = ease((t - 0.08) / 0.24)
  if go <= 0 then pose(e, { HT = 52 * look, HU = 3 }) else pose(e, { HU = 2, HT = 52 * (1 - ease((t - 0.36) / 0.3)) }, true) end
  face(e, "Eli", "hurt")
  solve(e)
  local l = e.Head.Position + V(0, -0.5, 0)
  local p0 = W(-7.6, 4.0, 10.6); local p1 = W(-10.2, 4.0, 8.4)
  return shotCam(p0, p1, l, l, u, T, 0.7), 40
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
function M.finish() frontDoor(0); cam.CameraType = Enum.CameraType.Fixed end
return M
