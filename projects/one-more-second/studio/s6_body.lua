---------------------------------------------------------------- Scene 6: the photo hall, shots s41-s45 (projects/one-more-second/shots.md, plan_yes 2026-12-22; v1_yes 2026-12-23), 30 fps
-- Video time 52.91-60.62 s (frame 0 here = video frame 1587). Cuts = each row's first word in words.json:
-- s41 52.91 "There", s42 54.31 "at", s43 55.78 "I", s44 58.00 "I", s45 59.71 "I", s46 60.62.
-- Photos hang on the NORTH wall (z 10.96): TWO at x -15, FIVE at -18.6, SEVEN at -22, centres at y 6.1. He walks in from
-- the entry (east). Every lens looks at the wall on a diagonal from the west, so his face and the picture are both in it.
local CUTS = { 52.91, 54.31, 55.78, 58.00, 59.71, 60.62 }
local T0, END = CUTS[1], CUTS[#CUTS]
local WALL = 10.96
local TWO, FIVE, SEVEN = -15, -18.6, -22
local AT2 = V(TWO + 0.5, 0, 9.5)        -- where he stands for photo TWO: a little east of it, turned to it
local F2 = V(-0.64, 0, 0.77)

local function hallLife(T, rattle)   -- H2 lamp, H6 branch shadows, H4 the frames his fingers touch
  local br = piece("Branch"); if br then br:PivotTo(home(br) * CFrame.Angles(0, 0, rad(5) * math.sin(T * 1.7))) end
  local hlp = piece("HallLamp"); local l = hlp and hlp:FindFirstChildWhichIsA("Light", true); if l then l.Brightness = 0.9 + 0.25 * math.noise(T * 7, 1.7) end
  for _, n in { "Photo_TWO", "Photo_FIVE", "Photo_SEVEN" } do
    local f = piece(n); if f and f:IsA("Model") then f:PivotTo(home(f) * CFrame.Angles(0, 0, rad(1.6) * ((rattle and rattle[n]) or 0))) end
  end
end
local function eli(p, f, T) local e = actor("Eli"); put(e, O.X + p.X, 3, p.Z, O.X + p.X + f.X * 20, p.Z + f.Z * 20); return e end

local S = {}
local function shot(k, name, fn) S[#S + 1] = { t0 = CUTS[k], d = CUTS[k + 1] - CUTS[k], name = name, mood = "hall", fn = fn } end

-- s41 "There was my sister at two," WIDE on the diagonal from the west, push 5%: he comes down the hall at us along
-- the photo wall, fingertips trailing the frames; his eyes reach the big picture, his head follows, he stops at it
shot(1, "s41 two", function(t, u, d, T)
  local stop = 0.79
  local x = lerp(-10.9, AT2.X, ease(t / stop) * 0.35 + clamp(t / stop) * 0.65)
  local turn = ease((t - 0.6) / 0.3)
  local f = dirLerp(V(-1, 0, 0), F2, turn)
  local e = eli(V(x, 0, lerp(7.4, AT2.Z, ease(seg(t, 0.1, 0.6)))), f, T)   -- clear of the umbrella stand by the hall mouth
  if t < stop then gait(e, "walk", t, { k = 1 - 0.5 * ease((t - 0.5) / 0.29), rate = 1.2, LA = { 58, 34 } }); pose(e, { HT = 46 * ease((t - 0.45) / 0.3) * (1 - turn), HU = 12 * ease((t - 0.45) / 0.3) }, true)
  else clip(e, "breathing_idle", T); pose(e, { HU = 16, HT = 6, LA = { lerp(58, 14, ease((t - stop) / 0.3)), 20 }, RA = { 8, 4 } }) end
  face(e, "Eli", "hurt")
  hallLife(T, { Photo_TWO = math.sin(T * 40) * bump(t, 0.72, 0.12) })
  local l = W(TWO - 0.2, 4.4, 10.2)
  local p0 = W(-23.4, 4.2, 5.2); local p1 = p0 + (l - p0) * 0.05
  return shotCam(p0, p1, l, l, u, T, 0.7), 44
end)

-- s42 "at five, at seven." INSERT along the wall, the lens sliding with him: FIVE beside his face, his hand flat on the
-- wall by it, his eyes sweep it; two quick steps; SEVEN, the hand again; his head turns back toward TWO
shot(2, "s42 fiveseven", function(t, u, d, T)
  local go = ease((t - 0.36) / 0.7)   -- 0.4 s for the 3.4 studs was 8 pops
  local px = lerp(FIVE, SEVEN, go)
  local moving = true
  local f = dirLerp(V(-0.5, 0, 0.87), V(-1, 0, 0), math.sin(go * math.pi))
  local e = eli(V(px - 0.1, 0, 9.55), f, T)
  local land = ease((t - 0.1) / 0.1) * (1 - ease((t - 0.34) / 0.08)) + ease((t - 1.0) / 0.1)
  local back = ease((t - 1.15) / 0.25)
  if moving then gait(e, "jog", t, { k = 0.8 * math.sin(go * math.pi), rate = 2.5, LA = { 40, 20 } })
  else clip(e, "breathing_idle", T) end
  pose(e, { LA = { lerp(30, 104, land), lerp(6, 24, land) }, RA = { 8, 4 }, HU = 14 - 4 * back, HT = lerp(8 + 14 * math.sin(t * 9) * (1 - back), -80, back) }, moving)
  face(e, "Eli", "hurt")
  hallLife(T, { Photo_FIVE = math.sin(T * 40) * bump(t, 0.2, 0.1), Photo_SEVEN = math.sin(T * 40) * bump(t, 1.1, 0.1) })
  local pc = lerp(FIVE, SEVEN, ease((t - 0.1) / 1.25))   -- the lens takes the whole shot to cross; he gets there first
  local l = W(pc + 0.1, 4.6, 10.5)
  local p0 = W(pc - 4.6, 4.5, 7.1)
  return shotCam(p0, p0 + (l - p0) * 0.04, l, l, u, T, 0.6), 44
end)

-- s43 "I remembered holding her up for one of those pictures." MEDIUM 3/4 along the wall, push 12%, held: both hands
-- rise, bent under a small weight, and fit under the toddler in the picture; a tiny bounce; the ghost of a smile
local function two(T, up, bounce, open, f)
  local e = eli(AT2, f or F2, T); clip(e, "breathing_idle", T)
  local a = lerp(10, 148, up) + 5 * bounce
  pose(e, { RA = { a, lerp(4, -6, up) + 16 * open }, LA = { a, lerp(4, -6, up) + 16 * open }, HU = lerp(10, 22, up), HT = 4, DY = 0.05 * bounce })
  return e
end
shot(3, "s43 holding", function(t, u, d, T)
  local up = ease((t - 0.42) / 0.56)
  local e = two(T, up, bump(t, 1.34, 0.07), 0)
  face(e, "Eli", t > 1.6 and "smile" or "hurt")
  hallLife(T)
  local l = W(TWO + 0.15, 4.45, 10.3)
  local p0 = W(-20.6, 4.4, 6.9); local p1 = p0 + (l - p0) * 0.2
  return shotCam(p0, p1, l, l, u, T, 0.4), 40
end)

-- s44 "I wasn't in it." INSERT, the same axis close on his face, held (4% push): the hands open and come down, his
-- eyes leave the picture and drop, lips part; silence, one tear; then his eyes go to the bedroom door
shot(4, "s44 notinit", function(t, u, d, T)
  local open = ease((t - 0.25) / 0.08); local down = ease((t - 0.3) / 0.4); local away = ease((t - 1.35) / 0.25)
  local e = two(T, 1 - down, 0, open * (1 - down), dirLerp(F2, V(-1, 0, 0.12), ease(seg(t, 0.3, 0.75))))   -- he turns from the picture, down the hall to the lens
  pose(e, { HU = lerp(22, -8, ease((t - 0.57) / 0.2)) + 8 * away, HT = 4 - 20 * away, BF = 3 * down })
  face(e, "Eli", t > 0.9 and "tear" or "hurt")
  hallLife(T, { Photo_TWO = math.sin(T * 30) * bump(t, 0.7, 0.12) * 0.6 })
  solve(e)
  local l = e.Head.Position + V(0, 0.1, 0.25)
  local p0 = W(-20.4, 4.3, 9.0); local p1 = p0 + (l - p0) * 0.13
  return shotCam(p0, p1, l, l, u, T, 0.3), 36
end)

-- s45 "I opened my bedroom" FULL from inside the hall behind him: his hand lies on the handle too long, turns it, his
-- shoulder goes in, and the door swings away from us into the dark
local function bedroomDoor(a) local d = piece("BedroomDoor"); if d then d:PivotTo(home(d) * CFrame.Angles(0, rad(90 - a), 0)) end end   -- the set is built with it open: a = 0 shut, 90 open
shot(5, "s45 door", function(t, u, d, T)
  local turn = ease((t - 0.24) / 0.1); local push = ease((t - 0.35) / 0.2); local swing = ease((t - 0.45) / 0.46)
  bedroomDoor(86 * swing)
  local e = eli(V(-40.2 - 0.9 * push, 0, 8.2), V(-1, 0, 0.1), T); clip(e, "breathing_idle", T)
  pose(e, { LA = { lerp(62, 74, push) * (1 - 0.6 * swing), 10 }, RA = { 8, 4 }, BF = -10 * push * (1 - 0.5 * swing), BT = -14 * push, HU = -4 })
  face(e, "Eli", "numb")
  hallLife(T)
  local l = W(-41.4, 4.1, 8.5)
  local gh = P.Ghost; used[gh] = true; gh.CFrame = CFrame.new(W(-37.6, 5.2, 6.6)); gh.Light.Brightness = 1.3; gh.Light.Range = 12   -- he was a black shape at the door
  local p0 = W(-32.6, 4.2, 6.6); local p1 = p0 + (l - p0) * 0.22
  return shotCam(p0, p1, l, l, u, T, 0.6), 42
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
  bedroomDoor(0)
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
function M.finish() bedroomDoor(90); hallLife(0); cam.CameraType = Enum.CameraType.Fixed end
return M
