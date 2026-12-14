-- Stars Fall On The Rich: V1 = shots A1-A13 (projects/star-gap/shots.md), cut on the word starts of words.json.
-- Places: Upper Town lawn top y 31.3 (U, x from 12000), Lower Town street y 0.4 under the deck (L, same x/z),
-- HOME film set at x 13000 (HM: back wall z -9, window x 2..10, table (-3, -1)).
local CUR = ""
local function U(x, z) return Vector2.new(12000 + x, z) end
local L = U
local function HM(x, z) return Vector2.new(13000 + x, z) end
-- A1-A13 cut by hand on the word starts; A14 on from cuts_from_words.py (the last shot holds 1.5 s after the voice)
local CUTS = { 0, 1.276, 1.836, 2.356, 2.884, 3.452, 4.548, 5.216, 6.128, 7.112, 7.8, 8.832, 10.192, 11.288, 12.928, 14.24, 15.464, 18.208, 18.896, 19.608, 20.6, 21.544, 23.008, 23.728, 24.48, 25.304, 26.248, 27.032, 28.072, 29.248, 31.032, 31.712, 32.28, 33.408, 34.496, 35.304, 36.904, 37.528, 38.416, 39.04, 39.848, 40.704, 42.256, 42.736, 43.512, 45.192, 46.8, 47.248, 48.856, 49.32, 50.752, 51.216, 52.848, 53.816, 55.28, 56.232, 56.712, 58.056, 60.24, 61.592, 62.272, 63.568, 64.712, 66.136, 67.968, 69.8, 70.432, 71.096, 72.208, 73.312, 74.36, 75.184, 76.568, 77.24, 78.016, 78.832, 80.04, 80.936, 82.688, 83.296, 83.92, 85.336, 86.192, 87.88, 89.176, 90.368, 91.12, 92.008, 92.96, 94.352, 95.352, 97.016, 98.336, 98.86, 100.578, 102.312, 103.928, 106.029, 107.766, 108.877, 110.635, 112.069, 113.887, 115.18, 118.029, 120.15, 122.635, 124.191, 125.019, 126.029, 127.37, 128.779, 130.243, 132.731, 134.443, 136.371, 138.287, 140.47 }
local n = 0
local function add(name, set, fn, emo) n += 1; shot(CUTS[n], CUTS[n + 1] - CUTS[n], name, set, fn, emo) end
local SC = { Kid = "scared" }

local function prop(m, cf) m:PivotTo(cf); used[m] = true; return m end
-- a falling star at pos moving along dir (unit), tail len studs
local function comet(m, pos, dir, len)
  m.Head.CFrame = CFrame.new(pos)
  for k, f in { 0.35, 0.65, 1 } do
    local t = m["Tail" .. k]; local l = len * f
    t.Size = V(t.Size.X, t.Size.Y, l); t.CFrame = CFrame.lookAt(pos - dir * (l / 2), pos)
  end
  used[m] = true
end
local function star(m, cf, bright) prop(m, cf); m.Core.PointLight.Brightness = bright or 2.5 end
-- sparkles round c (radius r) that rise and shrink over k 0..1
local function twinkle(c, r, k)
  for i, p in P.Twinkles:GetChildren() do
    local a = hash("tw" .. i) * math.pi * 2; local h = hash("th" .. i)
    local rr = r * (0.5 + 0.7 * hash("tr" .. i)) * (0.6 + 0.6 * k)
    local s = 0.32 * math.max(0, 1 - math.abs(k * 1.6 - h)) + 0.02
    p.Size = V(s, s, s); p.CFrame = CFrame.new(c + V(math.cos(a) * rr, (h * 2 - 0.6) * r + k * 1.5, math.sin(a) * rr)) * CFrame.Angles(0, 0, rad(45))
  end
  used[P.Twinkles] = true
end
local function burst(cf, k, big)
  local b = P.Burst; b:PivotTo(cf)   -- a camera-facing soft flash (build/props.luau): grow it, then fade it
  local s = 5 * (0.15 + 1.1 * ease(k)) * (big or 1); local f = b.BurstCore.Flash
  f.Size = UDim2.new(s, 0, s, 0)
  for _, i in f:GetChildren() do i.ImageTransparency = math.clamp(0.1 + k * 0.85, 0, 1) end
  b.BurstCore.PointLight.Brightness = 6 * (1 - k * 0.6)
  used[b] = true
end
-- hand-set lenses: never stop (half eased, half linear, like OSCam) and drift a little by hand (video_check: frozen tails)
local function LIN(x) return 0.5 * ease(x) + 0.5 * clamp(x) end
local function move(p0, p1, l0, l1, u, T) return handheld(dolly(p0, p1, l0, l1, u, LIN), T, 0.5) end
local function bothArms(r, up, out) arm(r, "L", up, out); arm(r, "R", up, out) end

-- A1 the mayor's daughter holds a glowing star up on the lawn (frame 0 is the event)
add("A1 star held up", "upper", function(t, u, d, T)
  local g = rig("Daughter"); at(g, U(0, 26), U(0, 34)); clip(g, "breathing_idle", t)
  bothArms(g, 165, 12); head(g, 22, 0); solve(g)
  star(P.Star, CFrame.new(H(g) + V(0, 1.8 * g:GetScale() + 0.08 * math.sin(t * 5), 0.2)) * CFrame.Angles(0, 0, t * 0.8), 3)
  return OSCam.push("A1", { sub = g, size = "wide", yaw = 30, fg = "Bush" }, u, d, T)
end)
-- A2 she wishes: the star bursts into light between her hands
add("A2 star bursts", "upper", function(t, u, d, T)
  local g = rig("Daughter"); at(g, U(0, 26), U(0, 34)); clip(g, "breathing_idle", t)
  bothArms(g, 80, 8); head(g, -8, 0); solve(g)
  local hc = Act.handsCF(g)
  burst(CFrame.new(hc.Position) * CFrame.Angles(0, 0, t), u)
  local h = g.HumanoidRootPart.CFrame   -- in front, a little high: her face over the burst, her arms below the lens line
  return move((h * CFrame.new(1.4, 1.6, -6.8)).Position, (h * CFrame.new(1.2, 1.5, -6.0)).Position, hc.Position + V(0, 0.9, 0), hc.Position + V(0, 1.0, 0), u, T), 60, 6
end)
-- A3 a pony appears in sparkles; she hugs its neck
add("A3 pony appears", "upper", function(t, u, d, T)
  local g = rig("Daughter"); local pc = U(-2.2, 27.6)
  at(g, U(-0.2, 26.8), pc); Act.play(g, "hug", t)
  local k = ease5(math.min(1, u * 2.2))
  P.Pony:ScaleTo(math.max(0.05, k)); prop(P.Pony, CFrame.lookAt(V(pc.X, 31.3, pc.Y), V(pc.X + 1, 31.3, pc.Y - 1)))
  twinkle(V(pc.X, 33, pc.Y), 2.4, u)
  local mid = V((pc.X + 12000 - 0.6) / 2, 33.2, (pc.Y + 26.2) / 2)   -- side-on: both the girl and the pony in profile
  return move(mid + V(7.5, 0.2, 6.5), mid + V(6.8, 0.1, 5.9), mid, mid + V(0, 0.15, 0), u, T), 58, 9
end)
-- A4 HOME: Dad staggers back from the window, hand to his eyes; the kid grabs his arm
add("A4 dad staggers", "home", function(t, u, d, T)
  local dad, kid = rig("Dad"), rig("Kid")
  at(dad, HM(6, -6.2), HM(5, 0)); Act.play(dad, "startled", t); arm(dad, "R", 150, -35); head(dad, 8, 0)
  at(kid, HM(4.1, -5.0), HM(6, -6.2)); Act.play(kid, "pull", t)
  return OSCam.push("A4", { sub = dad, size = "full", yaw = 35, dist = 10, avoid = { kid }, fg = "Crate" }, u, d, T)
end, SC)
-- A5 his eyes go grey
add("A5 eyes grey", "home", function(t, u, d, T)
  local dad = rig("Dad"); at(dad, HM(6, -6.2), HM(5, 0)); clip(dad, "breathing_idle", t); head(dad, 4, 0); solve(dad)
  local s = dad:GetScale(); local hcf = dad.Head.CFrame
  for i, e in P.BlindEyes:GetChildren() do e.CFrame = hcf * CFrame.new((i == 1 and -0.21 or 0.21) * s, 0.14 * s, -0.6 * s) end
  for _, e in P.BlindEyes:GetChildren() do e.Transparency = 1 - 0.75 * math.min(1, u * 2.5) end
  used[P.BlindEyes] = true
  return OSCam.push("A5", { sub = dad, size = "close", yaw = 10 }, u, d, T)
end)
-- A6-A7 UNDER: the kid sweeping the street, then stops and looks up at the underside (one jump-cut setup)
local KS, KF = L(0, 30), L(4, 31)
local function sweeper(t, look)
  local kid = rig("Kid"); at(kid, KS, KF); clip(kid, "breathing_idle", t)
  local sw = look and 0 or math.sin(t * 6)
  bend(kid, look and 0 or 18); bothArms(kid, look and 30 or 45 + 8 * sw, 4); head(kid, look and 38 or -10, 0); solve(kid)
  -- broom pivot = top of the handle at the hands; tilt it FORWARD until the bristles reach the floor ahead of the feet
  -- (the old -25 deg tilt sent them backward between the legs: zaiyh 2026-12-14), and sweep side to side
  local hr, hp = kid.HumanoidRootPart.CFrame, Act.handsCF(kid).Position
  local lift = hp.Y - (hr.Y - 3 * kid:GetScale())
  prop(P.Broom, CFrame.new(hp) * (hr - hr.Position) * CFrame.Angles(0, rad(16 * sw), 0)
    * CFrame.Angles(math.acos(math.clamp(lift / 4.95, 0, 1)), 0, 0))
  local f1 = rig("L1"); walk(f1, L(-8, 38), L(8, 37), t + 0.6, { speed = 3 })
  local f2 = rig("L2"); at(f2, L(7, 25), L(3, 30)); Act.play(f2, "talk", t)
  return kid
end
add("A6 kid sweeping", "under", function(t, u, d, T) local kid = sweeper(t, false)
  return OSCam.push("A6", { sub = kid, size = "wide", yaw = -40, push = 0.4, pan = 0.25, roll = 2 }, u, d, T) end)
add("A7 kid looks up", "under", function(t, u, d, T) local kid = sweeper(t + 1.1, true)
  return OSCam.push("A7", { sub = kid, size = "full", yaw = -25, push = 0.35, pan = 0.2 }, u, d, T) end)
-- A8 a star streaks across the night sky over both towns
add("A8 star streak", "reveal", function(t, u, d, T)
  local a, b = V(11905, 165, -150), V(12075, 118, -115)
  comet(P.Comet, a:Lerp(b, u), (b - a).Unit, 70)
  return move(V(12000, 7, 172), V(11994, 9, 150), V(12000, 33, 40), V(11996, 40, 40), u, T), 62, 80
end)
-- A9 a rich man on his lawn lunges with a net and catches the falling star
local RM, RF = U(-20, -30), U(-14, -36)
local function netCF(r) return Act.handsCF(r) * CFrame.Angles(rad(-35), 0, 0) * CFrame.new(0, -0.6, 0) end
add("A9 net catch", "upper", function(t, u, d, T)
  local r = rig("RichMan"); at(r, RM, RF); clip(r, "breathing_idle", t)
  bend(r, -6 + 10 * u); bothArms(r, 150 - 20 * u, 6); head(r, 30, 0); solve(r)
  local ncf = netCF(r); prop(P.Net, ncf)
  local hoop = (ncf * CFrame.new(0, 6.8, 0)).Position
  local k = math.min(1, u / 0.7); local from = hoop + V(-30, 48, -34)
  if k < 1 then comet(P.Comet, from:Lerp(hoop, ease(k)), (hoop - from).Unit, 30 * (1 - k) + 4)
  else star(P.Star, CFrame.new(hoop - V(0, 0.9, 0)), 3) end
  local h = r.HumanoidRootPart.CFrame   -- low, in front and to his left, looking up past him to the falling star and the hoop
  return move((h * CFrame.new(-4, -1.6, -13.5)).Position, (h * CFrame.new(-3.6, -1.5, -12.5)).Position, h.Position + V(0, 4.5, 0), h.Position + V(0, 5, 0), u, T), 66, 13
end)
-- A10 his hands cup the glowing star
add("A10 hands cup", "upper", function(t, u, d, T)
  local r = rig("RichMan"); at(r, RM, RF); clip(r, "breathing_idle", t); bothArms(r, 55, 4); head(r, -16, 0); solve(r)
  star(P.Star, Act.handsCF(r, 0.25) * CFrame.Angles(0, t, 0), 3.5)
  return OSCam.push("A10", { sub = r, size = "waist", yaw = -30, dist = 9, push = 0.3, pan = 0.1 }, u, d, T)
end)
-- A11 eyes shut, wishing, gold light on his face
add("A11 wishing", "upper", function(t, u, d, T)
  local r = rig("RichMan"); at(r, RM, RF); clip(r, "breathing_idle", t); bothArms(r, 60, 2); head(r, 4, 0); solve(r)
  star(P.Star, Act.handsCF(r, 0.3), 4 + 2 * u)
  return OSCam.push("A11", { sub = r, size = "waist", yaw = -20, dist = 9 }, u, d, T)
end)
-- A12 a star arcs onto the highest roof (the tower); a butler runs for it, the gardener points
add("A12 tower lands", "upper", function(t, u, d, T)
  local top = V(12030, 95.5, -74)   -- just above the new tower's star finial (library/sets/clock_tower, top y 94.3)
  local k = math.min(1, u / 0.6); local from = top + V(-20, 16, 6)   -- starts inside the frame, top left
  if k < 1 then
    local p = from:Lerp(top, k) + V(0, 18 * math.sin(k * math.pi), 0)
    local p2 = from:Lerp(top, k + 0.02) + V(0, 18 * math.sin((k + 0.02) * math.pi), 0)
    comet(P.Comet, p, (p2 - p).Unit, 18)
  else burst(CFrame.new(top), (u - 0.6) / 0.4, 5); star(P.Star, CFrame.new(top), 6) end
  local b = rig("Butler"); walk(b, U(20, -50), U(28, -66), t, { run = true, speed = 9 })
  local g = rig("Gardener"); at(g, U(12, -56), U(30, -74)); Act.play(g, "point", t)
  return move(V(12008, 34, -27), V(12017, 37, -41), V(12030, 55, -74), V(12032, 57.5, -74), u, T), 64, 40
end)
-- A13 UNDER: the kid points up between the stilts
add("A13 kid points up", "under", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, L(2, 40), L(2, 48)); Act.play(kid, "point", t); arm(kid, "R", 160, 0); head(kid, 34, 0)
  local f1 = rig("L3"); walk(f1, L(10, 52), L(-6, 52), t, { speed = 3 })
  local h = kid.HumanoidRootPart.CFrame   -- low on his left: the pointing arm stays on the far side of his face
  return move((h * CFrame.new(-5.6, -1.2, -15.5)).Position, (h * CFrame.new(-3.2, -0.6, -10.5)).Position, h.Position + V(0, 3.6, 0), h.Position + V(0, 4.2, 0), u, T), 64, 14   -- 1.6x further than V2: the stilts he points at read
end)
