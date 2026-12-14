;(function() -- own function scope: the base file is near Luau's 200-locals limit
-- Stars Fall On The Rich: V2 = shots A14-A116 (projects/star-gap/shots.md), after v1_shots.lua (same helpers, same CUTS).
-- Mayor's bedroom: x 11986..12014, z -13..13, floor y 31.4, ceiling 43.4 (MR); the Gap x/z -5..5 with a gold rail at 5.3.
-- Lower Town square x -24..24, z -22..22 round the Gap; bakery west row z 40; river z 70; Gap sign (7.6, -7.6).
local function MR(x, z) return Vector2.new(12000 + x, z) end
local function hrp(r) return r.HumanoidRootPart.CFrame end
-- hand-set lenses: video_check read 1-3 stud moves as frozen (A41-A53: 22 near-static shots, 9% frozen frames), so every
-- V2 hand lens travels 2.5x the path it is given and turns 1.6x as far (v1's own move() is left as recorded)
local move0 = move
local function move(p0, p1, l0, l1, u, T) return move0(p0, p0 + (p1 - p0) * 2.5, l0, l0 + (l1 - l0) * 1.6, u, T) end
-- where a walker's HRP is at the end of the shot (travel lens): walk() stops at b
local function pace(a, b, speed, r, d, y) local k = math.min(speed * r:GetScale() * d, (b - a).Magnitude); local e = a + (b - a).Unit * k; return V(a.X, y, a.Y), V(e.X, y, e.Y) end
local function flap(r, T) mouth(r, ({ 0, 1, 2, 1, 2, 1 })[math.floor(T * 9) % 6 + 1]) end
local UP = workspace.StarTown.Upper
local UN = workspace.StarTown.Under
local HOME = workspace.SetHome

-- per-frame state the story changes: the tally on the wall, the river colour, the mayor's ceiling
local MARKS = {}; for _, d in HOME:GetDescendants() do if d:IsA("BasePart") and d:GetAttribute("N") then MARKS[#MARKS + 1] = d end end
local function tally(c) for _, m in MARKS do m.Transparency = (m:GetAttribute("N") > c) and 1 or 0 end end
local WATER = UN:FindFirstChild("Water", true); local WATER0 = WATER.Color
local CAVE = {}; for _, p in UP:FindFirstChild("CeilingCave", true):GetChildren() do
  if p:IsA("BasePart") and p:GetAttribute("EndCF") then
    if not p:GetAttribute("StartCF") then p:SetAttribute("StartCF", p.CFrame) end
    CAVE[#CAVE + 1] = p
  end
end
local function cave(k)   -- 0 up .. 1 down on the bed; each piece falls after its Delay, accelerating
  for _, p in CAVE do
    local u = clamp((k * 1.6 - p:GetAttribute("Delay")) / 0.6); u = u * u
    p.CFrame = p:GetAttribute("StartCF"):Lerp(p:GetAttribute("EndCF"), u)
  end
end
-- a warm fill lamp for shots nothing lights (A52 mean 8.7, A99 mean 7.6 of 255 after +0.65 EV); off unless a shot sets it
local FILL = workspace:FindFirstChild("SGFill") or Instance.new("Part")
FILL.Name = "SGFill"; FILL.Anchored = true; FILL.CanCollide = false; FILL.CanQuery = false; FILL.CastShadow = false
FILL.Transparency = 1; FILL.Size = Vector3.new(0.2, 0.2, 0.2); FILL.Parent = workspace
local LAMP = FILL:FindFirstChildOfClass("PointLight") or Instance.new("PointLight", FILL)
LAMP.Color = Color3.fromRGB(255, 196, 140); LAMP.Shadows = false
local function fill(pos, b, r) FILL.Position = pos; LAMP.Brightness = b; LAMP.Range = r; LAMP.Enabled = true end
local nA50 = 50   -- shot index of A50 (shots are added in order A1..A116)
local add0 = add
local swapped = nil   -- a face decal a shot swapped (A90 Dad smiles), put back before the next shot
add = function(name, set, fn, emo)
  local i = n + 1
  add0(name, set, function(t, u, d, T)
    if swapped then swapped[1].Texture = swapped[2]; swapped = nil end
    tally(31); cave(0); P.Star:ScaleTo(1); LAMP.Enabled = false
    P.Comet.Head.PointLight.Brightness = 4; P.Comet.Head.BillboardGui.ImageLabel.ImageTransparency = 0   -- A68/A75 fade them
    WATER.Color = i >= nA50 and Color3.fromRGB(104, 78, 46) or WATER0
    return fn(t, u, d, T)
  end, emo)
end

-- falling bits: dust (grey specks drifting down), smoke (rising), trash (peels, bottles, junk through the Gap)
local function dust(c, r, h, t, up)
  for i, p in P.Dust:GetChildren() do
    local ph = hash("dp" .. i); local a = hash("da" .. i) * 6.28; local rr = r * hash("dr" .. i)
    local k = (t * (up and 0.35 or 0.5) + ph) % 1
    local y = up and (k * h) or (h * (1 - k))
    local s = up and (0.25 + 1.2 * k) or 0.12
    p.Size = V(s, s, s); p.Transparency = up and (0.35 + 0.6 * k) or 0.2
    p.Color = up and Color3.fromRGB(70, 66, 62) or Color3.fromRGB(196, 186, 168)
    p.CFrame = CFrame.new(c + V(math.cos(a) * rr + (up and k * 2 or 0), y, math.sin(a) * rr))
  end
  used[P.Dust] = true
end
local function trash(c, r, t, from, to)
  for i, p in P.Trash:GetChildren() do
    if p:IsA("BasePart") then
      local ph = hash("tp" .. i); local a = hash("ta" .. i) * 6.28; local rr = r * hash("tr" .. i)
      local k = (t * 0.9 + ph) % 1
      p.CFrame = CFrame.new(c + V(math.cos(a) * rr, from + (to - from) * k * k, math.sin(a) * rr)) * CFrame.Angles(t * 3 + i, t * 2, i)
    end
  end
  used[P.Trash] = true
end
-- a lamp or a part found once by name nearest a point
local cacheNear = {}
local function near(root, name, p)
  local key = name .. tostring(p); if cacheNear[key] then return cacheNear[key] end
  local best, bd
  for _, d in root:GetDescendants() do if d.Name == name and d:IsA("BasePart") then local dd = (d.Position - p).Magnitude; if not bd or dd < bd then best, bd = d, dd end end end
  cacheNear[key] = best; return best
end
-- the mayor's bedroom front wall is a film-set flat: out when the lens is behind it
local FLAT = UP:FindFirstChild("FilmFlat", true)
local function flat(cf) local p = cf.Position; FLAT.Transparency = (p.Z > 12.4 and math.abs(p.X - 12000) < 16 and p.Y > 31 and p.Y < 44) and 1 or 0; return cf end
local function shotM(cf, fov, f) flat(cf); return cf, fov, f end

---------------------------------------------------------------- L5 the rich built Upper Town
local function gateWide(key, t, u, d, T)
  local a, b = rig("RichMan"), rig("Butler")
  walk(a, U(-1.6, -97), U(-1.6, -80), t, { speed = 2.6 }); walk(b, U(1.6, -98), U(1.6, -80), t, { speed = 2.6 })
  return OSCam.wide(key, { center = V(12000, 31.3, -92), yaw = 0, dist = 30, lens = 4.4, fov = 58, people = { a, b } }, u, d, T)
end
add("A14 gate arch", "upper", function(t, u, d, T) return gateWide("A14", t, u, d, T) end)
-- A15 Lower folk pass between the giant stilts
add("A15 stilts street", "under", function(t, u, d, T)
  walk(rig("L1"), L(-3, 48), L(-3, 70), t, { speed = 3 }); walk(rig("L2"), L(3.5, 72), L(3.5, 50), t + 0.4, { speed = 3.2 })
  walk(rig("L3"), L(-6, 62), L(6, 62), t, { speed = 2.6 })
  return move(V(12008, 1.6, 82), V(12004, 1.8, 76), V(11999, 13, 52), V(11999, 14, 52), u, T), 64, 20
end)
-- A16 pull from the kid in the street up to the underside overhead
add("A16 reveal underside", "under", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, L(0, 40), L(0, 32)); clip(kid, "breathing_idle", t); head(kid, 30 * u, 0); solve(kid)
  local h = hrp(kid).Position
  return move(h + V(1.5, 1.0, -5), h + V(2.1, 2.6, -9.2), h + V(0, 1.2, 0), h + V(0, 4.6, 2.2), u * u * (3 - 2 * u), T), 66, 10   -- eased start: V2 jumped in its first frames (pop 429-432)
end)
-- L6 every house sits in its own big garden; nobody lives close
local function gardenWide(key, t, u, d, T)
  local g = rig("Gardener"); at(g, U(35, 6), U(39, 6)); clip(g, "breathing_idle", t)
  local w = math.sin(t * 9); bothArms(g, 70 + 10 * w, 4 - 14 * w); head(g, -8, 0); solve(g)
  return move(V(12030, 40, 88), V(12031, 40.4, 81), V(12054, 45, -4), V(12054.5, 45, -6), u, T), 62, 60   -- down the east row: three mansions, each alone in its garden (was one wall)
end
add("A17 garden wide", "upper", function(t, u, d, T) return gardenWide("A17", t, u, d, T) end)
add("A18 lady walks", "upper", function(t, u, d, T)
  local r = rig("RichMan"); local a, b = U(-30, 6), U(-30, 18)
  walk(r, a, b, t, { speed = 2.4 }); arm(r, "R", 160, 10 + 18 * math.sin(t * 12)); head(r, 6, 40); solve(r)
  local s = r:GetScale(); local y = 31.3 + 3 * s
  local far = rig("Gardener"); at(far, U(-56, 32), U(-30, 18)); Act.play(far, "wave", t)
  local pa, pb = pace(a, b, 2.4, r, d, y)
  return OSCam.travel("A18", { a = pa, b = pb, scale = s, side = 35 }, u, d, T)
end)
add("A19 balcony tea", "upper", function(t, u, d, T)
  local r = rig("RichMan"); at(r, Vector2.new(11944, -55.9), Vector2.new(11944, -40), { y = 42.45 }); clip(r, "breathing_idle", t)
  arm(r, "R", 100 + 8 * math.sin(t * 2), -20); head(r, 4, 0); solve(r)
  return OSCam.push("A19", { sub = r, size = "waist", yaw = -25, dist = 9 }, u, d, T)
end)
---------------------------------------------------------------- L7-L8 down here: under their floors
local function homePair(t)
  local kid, dad = rig("Kid"), rig("Dad")
  at(kid, HM(-6, 1.4), HM(-3, -1)); clip(kid, "breathing_idle", t)
  at(dad, HM(-0.6, -2.6), HM(-3, -1)); clip(dad, "breathing_idle", t)
  return kid, dad
end
add("A20 footsteps above", "home", function(t, u, d, T)
  local kid, dad = homePair(t); local k = ease(u * 2.5)
  head(kid, 38 * k, 0); head(dad, 34 * k, 0); solve(kid); solve(dad)
  dust(V(12997, 0, -1), 3, 9.5, t)
  return OSCam.push("A20", { sub = kid, size = "wide", yaw = 25, avoid = { dad }, fg = "Crate" }, u, d, T)
end)
add("A21 dust on candle", "home", function(t, u, d, T)
  homePair(t); dust(V(12996.6, 0, -1.3), 1.6, 9.2, t)
  local c = V(12996.6, 4.4, -1.3)
  return move(c + V(2.2, 1.4, 2.8), c + V(1.9, 1.5, 2.4), c + V(0, 0.4, 0), c + V(0, 0.7, 0), u, T), 52, 4
end)
add("A22 shade by day", "underday", function(t, u, d, T)
  local a, b, c = rig("L1"), rig("L2"), rig("L3")
  walk(a, L(-4, -36), L(5, -44), t, { speed = 2.4 }); Act.play(a, "carry", t, { walking = true })
  at(b, L(-9, -46), L(-12.8, -46)); Act.play(b, "knock", t)
  walk(c, L(6, -30), L(-2, -52), t + 0.3, { speed = 3 })
  return OSCam.wide("A22", { center = V(12000, 0.4, -42), yaw = 20, dist = 20, lens = 2.2, people = { a, b, c }, fg = "Crate" }, u, d, T)
end)
add("A23 covers ears", "home", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, HM(2.6, 1.4), HM(1.6, 7)); clip(kid, "breathing_idle", t)
  bothArms(kid, 150, -32); head(kid, -10 + 4 * math.sin(t * 7), 0); solve(kid)
  dust(V(13002, 0, 0), 3, 9.5, t)
  return OSCam.push("A23", { sub = kid, size = "full", yaw = 15, roll = 2, push = 0.35, pan = 0.2 }, u, d, T)
end, SC)
add("A24 trash rains", "under", function(t, u, d, T)
  local kid = rig("Kid"); walk(kid, L(3.6, 5), L(5.2, 8), t, { speed = 1.4, lookAt = L(0, 0) }); head(kid, 30, 0); solve(kid)
  trash(V(12000, 0, 0), 3.4, t, 27, 0.6)
  return OSCam.push("A24", { sub = kid, size = "full", yaw = 25 }, u, d, T)
end, SC)
add("A25 gap sign", "under", function(t, u, d, T)
  local s = near(UN, "GapSign", V(12007.6, 37, -7.6)).CFrame
  return move((s * CFrame.new(1.4, -0.6, -14)).Position, (s * CFrame.new(0.6, -0.4, -12.4)).Position, s.Position, s.Position + V(0, 0.1, 0), u, T), 60, 11
end)
---------------------------------------------------------------- L9-L10 the Gap; sweeping under it
add("A26 gap from below", "under", function(t, u, d, T)
  return move(V(12005, 1.8, -13), V(12002.5, 2.6, -9.5), V(12000, 24, 0), V(12000, 30, 1), u, T), 60, 26
end)
add("A27 mayor round rail", "mayor", function(t, u, d, T)
  local m = rig("Mayor"); local a, b = MR(-3.5, -7.6), MR(4, -7.6)
  walk(m, a, b, t, { speed = 2.2, lookAt = MR(6, -7.2) }); head(m, -14, -20); solve(m)
  local s = m:GetScale(); local y = 31.4 + 3 * s
  local pa, pb = pace(a, b, 2.2, m, d, y)
  return shotM(OSCam.travel("A27", { a = pa, b = pb, scale = s, side = 40 }, u, d, T))
end)
local function sweep(kid, t, pos, face, look)
  at(kid, pos, face); clip(kid, "breathing_idle", t)
  local sw = look and 0 or math.sin(t * 6)
  bend(kid, look and 0 or 18); bothArms(kid, look and 30 or 45 + 8 * sw, 4); head(kid, look and 38 or -10, 0); solve(kid)
  -- broom pivot = top of the handle at the hands; tilt it FORWARD until the bristles reach the floor ahead of the feet
  -- (the old -25 deg tilt sent them backward between the legs: zaiyh 2026-12-14), and sweep side to side
  local hr, hp = kid.HumanoidRootPart.CFrame, Act.handsCF(kid).Position
  local lift = hp.Y - (hr.Y - 3 * kid:GetScale())
  prop(P.Broom, CFrame.new(hp) * (hr - hr.Position) * CFrame.Angles(0, rad(16 * sw), 0)
    * CFrame.Angles(math.acos(math.clamp(lift / 4.95, 0, 1)), 0, 0))
end
local function emptySquare(k, t, u, d, T)
  local kid = rig("Kid"); sweep(kid, t, L(-9, 10), L(-6, 12), false)
  local c = hrp(kid).Position
  local p0 = k == 1 and c + V(22, 1.4, 18) or c + V(12, 0.8, 11)
  local p1 = k == 1 and c + V(17, 1.8, 20) or c + V(8.5, 1.1, 12)
  return move(p0, p1, c + V(0, 2, 0), c + V(-1, 2.4, 1), u, T), 56, (p0 - c).Magnitude
end
add("A28 empty square", "under", function(t, u, d, T) return emptySquare(1, t, u, d, T) end)
add("A29 kid alone", "under", function(t, u, d, T) return emptySquare(2, t + 1.1, u, d, T) end)
add("A30 sweeps pile", "under", function(t, u, d, T)
  local kid = rig("Kid"); sweep(kid, t, L(-6.6, 4.2), L(-2, 3), false)
  return OSCam.push("A30", { sub = kid, size = "wide", yaw = 35, fg = "Barrel" }, u, d, T)
end)
local function lands(piece, at2, u, lu, roll)
  local p = P.Trash[piece]; local k = clamp(u / lu)
  local pos = at2 + V(0, 9 * (1 - k * k), 0) + (roll and V(roll * clamp((u - lu) / (1 - lu)), 0, 0) or V())
  p.CFrame = CFrame.new(pos) * CFrame.Angles(0, 0, roll and -clamp((u - lu) / (1 - lu)) * 4 or 0) * CFrame.Angles(0, u * 2, k < 1 and u * 9 or 0)
  for _, q in P.Trash:GetChildren() do if q ~= p and q:IsA("BasePart") then q.CFrame = CFrame.new(0, -900, 0) end end
  used[P.Trash] = true
end
add("A31 peel", "under", function(t, u, d, T)
  local g = V(11995.5, 0.55, -1); lands("Peel", g, u, 0.45)
  return move(g + V(2.2, 1.0, 1.8), g + V(2.0, 0.9, 1.6), g + V(0, 0.6, 0), g + V(0, 0.5, 0), u, T), 50, 3
end)
add("A32 bottle", "under", function(t, u, d, T)
  local g = V(11996, 0.6, -3); lands("Bottle", g, u, 0.35, 1.6)
  return move(g + V(1.0, 1.0, 2.6), g + V(1.4, 0.9, 2.3), g + V(0.6, 0.4, 0), g + V(1.0, 0.4, 0), u, T), 50, 3
end)
add("A33 toy in bin", "under", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, L(5, 4.6), L(7.5, 6.5)); clip(kid, "breathing_idle", t)
  local k = ease(u * 1.6); arm(kid, "R", 40 + 70 * k, 10 - 20 * k); head(kid, -14, 0); solve(kid)
  local hand = limbCF(kid, "Right Arm") * CFrame.new(0, -1.1 * kid:GetScale(), 0)
  local toy = P.Trash.Toy; local bin = V(12007.5, 3.3, 6.5)
  toy.CFrame = u < 0.62 and hand or CFrame.new(hand.Position:Lerp(bin, clamp((u - 0.62) / 0.3))) * CFrame.Angles(u * 9, 0, 0)
  used[P.Trash] = true
  return OSCam.push("A33", { sub = kid, size = "full", yaw = 30 }, u, d, T)
end)
---------------------------------------------------------------- L11 Dad used to light the lamps (memory, warm)
local LAMPZ = 48
local function ladderDad(t)
  local dad, kid = rig("Dad"), rig("Kid")
  prop(P.Ladder, CFrame.lookAt(V(11991, 0.4, LAMPZ), V(11980, 0.4, LAMPZ)))
  at(dad, L(-8.1, LAMPZ), L(-12, LAMPZ), { dy = 3.2 }); clip(dad, "breathing_idle", t); dad:SetAttribute("QA_Air", true)
  arm(dad, "R", 150 + 6 * math.sin(t * 3), 8); arm(dad, "L", 110, 10); head(dad, 24, 0); solve(dad)
  at(kid, L(-6.6, LAMPZ + 1.4), L(-9, LAMPZ)); clip(kid, "breathing_idle", t); bothArms(kid, 85, -6); head(kid, 30, 0); solve(kid)
  return dad, kid
end
add("A34 dad lights lamp", "under", function(t, u, d, T)
  ladderDad(t)
  return move(V(12003, 2.2, LAMPZ + 16), V(12002, 2.4, LAMPZ + 14.8), V(11991, 7.6, LAMPZ), V(11991, 8, LAMPZ), u, T), 64, 9   -- reviewer r2: Dad on the ladder was off the top
end)
add("A35 lamp flares", "under", function(t, u, d, T)
  ladderDad(t)
  local g = near(UN, "LampGlass", V(11990, 8.9, LAMPZ)); local c = g.Position
  burst(CFrame.new(c), clamp(u * 1.4), 0.12)
  return move(c + V(5.5, -2.4, 5.0), c + V(4.8, -2.1, 4.4), c - V(0, 0.6, 0), c - V(0, 0.5, 0), u, T), 54, 7
end)
---------------------------------------------------------------- L12-L14 the window: "Count the stars for me, kid."
add("A36 leads dad", "home", function(t, u, d, T)
  local kid, dad = rig("Kid"), rig("Dad"); local a, b = HM(-5, 3.2), HM(3, -4.6)
  local pk = walk(kid, a, b, t, { speed = 2.2 }); Act.play(kid, "pull", t, { walking = true })
  local dir = (b - a).Unit; walk(dad, a - dir * 2.4, b - dir * 2.4, t, { speed = 2.2 / 1.04 }); Act.play(dad, "pulled", t, { walking = true })
  local s = kid:GetScale(); local y = 3 * s
  local pa, pb = pace(a, b, 2.2, kid, d, y)
  return OSCam.travel("A36", { a = pa, b = pb, scale = s, side = -90, avoid = { dad } }, u, d, T)   -- side-on: both faces in profile (was 35, backs for 1.5 s)
end)
local SEAT = HM(1, -6.6)   -- sideways under the window (facing +X): the window behind him in profile
local function dadSat(t, k)
  local dad = rig("Dad"); sitAt(dad, SEAT.X, SEAT.Y, SEAT.X + 4, SEAT.Y, t, k); return dad
end
add("A37 helps dad sit", "home", function(t, u, d, T)
  local dad = dadSat(t, ease(u * 1.3)); local kid = rig("Kid"); at(kid, HM(2.6, -4.6), SEAT); clip(kid, "breathing_idle", t)
  arm(kid, "L", 70, -10); head(kid, -12, 0); solve(kid)
  return OSCam.push("A37", { sub = dad, size = "full", yaw = 40, avoid = { kid }, fg = "Crate" }, u, d, T)
end)
add("A38 face to window", "home", function(t, u, d, T)
  local dad = dadSat(t, 1); local k = ease(u * 2); head(dad, 24 * k, 45 * k); solve(dad)
  return OSCam.push("A38", { sub = dad, size = "waist", yaw = 15, dist = 7 }, u, d, T)
end)
local function windowPair(t)
  local dad = dadSat(t, 1); local kid = rig("Kid"); at(kid, HM(3.6, -5.2), SEAT); clip(kid, "breathing_idle", t)
  return dad, kid
end
add("A39 count the stars", "home", function(t, u, d, T)
  local dad, kid = windowPair(t); head(dad, 4, -30); flap(dad, T); solve(dad)
  return OSCam.push("A39", { sub = dad, size = "waist", yaw = 25, dist = 7, avoid = { kid } }, u, d, T)
end)
add("A40 kid nods", "home", function(t, u, d, T)
  local dad, kid = windowPair(t); Act.play(kid, "nod", t)
  return OSCam.push("A40", { sub = kid, size = "waist", yaw = 20, avoid = { dad } }, u, d, T)
end)
add("A41 kid counts", "home", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, HM(6, -7.4), HM(6.6, -12)); clip(kid, "breathing_idle", t)
  arm(kid, "R", 150 + 6 * math.sin(t * 8), 6); head(kid, 32, 0); solve(kid)
  return move(V(13002.6, 4.4, -1.4), V(13003, 4.6, -2.0), V(13006.2, 4.4, -8), V(13006.2, 4.6, -8), u, T), 58, 6
end)
add("A42 star through window", "home", function(t, u, d, T)
  local a, b = V(12992, 44, -60), V(13022, 30, -56)
  comet(P.Comet, a:Lerp(b, u), (b - a).Unit, 14)
  return move(V(13006, 3.4, -1.5), V(13006, 3.6, -2.6), V(13006, 9, -20), V(13006, 9.5, -20), u, T), 52, 9
end)
add("A43 chalks tally", "home", function(t, u, d, T)
  tally(6)
  local kid = rig("Kid"); at(kid, HM(-12.3, 1.6), HM(-16, 1.6)); clip(kid, "breathing_idle", t)
  arm(kid, "R", 100 + 8 * math.sin(t * 10), 0); head(kid, 6, 0); solve(kid)
  return OSCam.push("A43", { sub = hrp(kid), size = "full", yaw = 150, aim = 3.2 }, u, d, T)   -- sub as a CFrame: 3/4 behind him, the chalk and the wall
end)
add("A44 chalk wall", "home", function(t, u, d, T)
  tally(7)
  local c = V(12986.6, 6.4, 1.0)
  return move(c + V(5.2, -0.4, 1.4), c + V(4.4, -0.3, 1.1), c, c + V(0, 0, -0.2), u, T), 52, 5
end)
---------------------------------------------------------------- L15-L18 every morning after a star
add("A45 morning door", "underday", function(t, u, d, T)
  local kid = rig("Kid"); walk(kid, L(-8.6, 30), L(-4.4, 30), t, { speed = 2.4, y0 = 6 })   -- y0: the ground ray started above a lamp and stood him on it; head(kid, 4, 40 * math.sin(clamp(t - 1) * 3)); solve(kid)
  return move(V(12001.8, 2.4, 36.1), V(12001.2, 2.5, 35.6), V(11991, 3.4, 30), V(11991.5, 3.4, 30), u, T), 58, 12   -- the kit's angles put a stilt in front: V2 line, 1.35x back
end, SC)
add("A46 neighbours point", "underday", function(t, u, d, T)
  local f = L(-12.8, 42)
  for i, n in { "L1", "L2", "L3" } do local r = rig(n); at(r, L(-3 + i * 1.8, 36 - i * 0.6), f); if i == 2 then Act.play(r, "point", t) else clip(r, "breathing_idle", t) end end
  return move(V(12009.6, 7.5, 24.8), V(12009, 7.6, 25.6), V(11990, 5, 43), V(11990, 5.2, 43), u, T), 58, 26   -- 1.4x further back than V2: the street reads
end)
local function tallyJump(k, t, u, d, T)
  tally(7 + k)
  local c = V(12986.6, 6.4, 1.0); local dd = ({ 4.8, 4.0, 3.4 })[k]
  return move(c + V(dd, -0.2, 0.6), c + V(dd * 0.9, -0.2, 0.5), c, c, u, T), 50, dd
end
add("A47 tally 1", "home", function(t, u, d, T) return tallyJump(1, t, u, d, T) end)
add("A48 bakery burned", "underday", function(t, u, d, T)
  local b = rig("L2"); at(b, L(-8.4, 40), L(-12.8, 40)); Act.play(b, "kneel", t); head(b, 10, 0); solve(b)
  dust(V(11984, 14, 40), 3, 14, t, true)
  return move(V(12002.3, 1.4, 49), V(12001.6, 1.6, 48.4), V(11989.5, 4, 40), V(11989.5, 4.4, 40), u, T), 60, 15   -- 1.5x further back than V2: the whole burned bakery
end)
add("A49 tally 2", "home", function(t, u, d, T) return tallyJump(2, t, u, d, T) end)
add("A50 river brown", "underday", function(t, u, d, T)
  local w = rig("L1"); at(w, L(-9, 65.4), L(-9, 70)); Act.play(w, "startled", t); bothArms(w, 70, -12); solve(w)
  return OSCam.push("A50", { sub = w, size = "wide", yaw = 30, fg = "Bush" }, u, d, T)
end)
add("A51 tally 3", "home", function(t, u, d, T) return tallyJump(3, t, u, d, T) end)
local function mother(t)
  local m = rig("L3"); at(m, L(11.4, 20), L(0, 20)); clip(m, "breathing_idle", t)
  local w = math.sin(t * 4); bend(m, 6); bothArms(m, 62, -24); head(m, -24, 8 * w); solve(m)
  prop(P.Baby, Act.handsCF(m, 0.2) * CFrame.Angles(0, 0, rad(10 * w)))
  return m
end
add("A52 baby cough", "underday", function(t, u, d, T)
  local m = mother(t); local h = hrp(m)
  fill((h * CFrame.new(1.5, 3.5, -4)).Position, 1.6, 14)   -- from the camera side, above her head
  return move((h * CFrame.new(2.0, 0.8, -9.5)).Position, (h * CFrame.new(1.8, 0.8, -8.5)).Position, h.Position + V(0, 2.0, 0), h.Position + V(0, 2.2, 0), u, T), 56, 8
end)
add("A53 kid watches", "underday", function(t, u, d, T)
  mother(t); local kid = rig("Kid"); at(kid, L(-9, 21), L(11, 20)); clip(kid, "breathing_idle", t); head(kid, -4, 0); solve(kid)
  return OSCam.push("A53", { sub = kid, size = "waist", yaw = 25, push = 0.15, pan = 0.25 }, u, d, T)
end, SC)
---------------------------------------------------------------- L19 up there: fountain, ballroom, pony
add("A54 new fountain", "upper", function(t, u, d, T)
  local ppl = {}
  for i, n in { "RichMan", "Butler", "Daughter" } do
    local r = rig(n); local q = ({ U(-9, -17.5), U(-6.5, -18.6), U(7, -18) })[i]; at(r, q, U(0, -26)); clip(r, "breathing_idle", t + i)
    bothArms(r, 82, -18 + 16 * math.sin(t * 14 + i)); head(r, 10, 0); solve(r); ppl[#ppl + 1] = r
  end
  twinkle(V(12000, 37.5, -26), 3.6, u)
  return OSCam.wide("A54", { center = V(12000, 31.3, -20), yaw = 180, dist = 26, lens = 3.6, people = ppl }, u, d, T)
end)
add("A55 new ballroom", "upper", function(t, u, d, T)   -- couples spin under the festoons (no ballroom set: lawn dance)
  local ppl = {}
  for i, pr in { { "RichMan", "Daughter", U(-4, 40) }, { "Butler", "Gardener", U(4, 43) } } do
    local a = t * 2.2 + i
    for j = 1, 2 do
      local r = rig(pr[j]); local s = (j == 1) and 1 or -1
      at(r, pr[3] + Vector2.new(math.cos(a) * 1.1 * s, math.sin(a) * 1.1 * s), pr[3]); clip(r, "breathing_idle", t)
      arm(r, "R", 80, -30); arm(r, "L", 120, 10); solve(r); ppl[#ppl + 1] = r
    end
  end
  return OSCam.wide("A55", { center = V(12000, 31.3, 41.5), yaw = 15, dist = 15, lens = 2.6, roll = 2, people = ppl, fg = "Bush" }, u, d, T)
end)
add("A56 pony ride", "upper", function(t, u, d, T)
  local g = rig("Daughter"); local a, b = U(-24, 30), U(-10, 30)
  local p = a:Lerp(b, u); local face = p + (b - a).Unit
  P.Pony:ScaleTo(1); prop(P.Pony, CFrame.lookAt(V(p.X, 31.3, p.Y), V(face.X, 31.3, face.Y)) * CFrame.new(0, 0.15 * math.abs(math.sin(t * 9)), 0))
  -- she leads it by the mane, laughing (riding read as a tangle of legs at this scale)
  local side = p + Vector2.new(0, 2.4); put(g, side.X, side.Y, side.X + 1, side.Y); clip(g, "walk_in_place", t); g:SetAttribute("QA_Walk", true)
  arm(g, "L", 70, -20); head(g, 10, 30); mouth(g, 2); solve(g)
  local y = 31.3 + 3 * g:GetScale()
  return OSCam.travel("A56", { a = V(a.X, y, a.Y), b = V(b.X, y, b.Y), scale = 1.4, side = -55, dist = 20 }, u, d, T)
end)
---------------------------------------------------------------- L20-L22 thirty-one stars; Dad laughs
add("A57 full wall", "home", function(t, u, d, T)
  local kid = rig("Kid"); walk(kid, HM(-9, 1.6), HM(-7, 1.6), t, { speed = 1.2, lookAt = HM(-16, 1.4) }); head(kid, 14, 0); solve(kid)
  return OSCam.push("A57", { sub = hrp(kid), size = "full", yaw = 180, aim = 3.2 }, u, d, T)   -- sub as a CFrame: no face rule, the lens sees his back and the whole tally wall
end)
add("A58 worried candle", "home", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, HM(-6.4, 1.6), HM(-3.4, -1.1)); clip(kid, "breathing_idle", t); head(kid, -12, 0); solve(kid)
  local h = H(kid)
  local h = H(kid)   -- front-left of him, clear of the table: the candle light on his face
  return move(V(12993.9, 4.4, -2.3), V(12994.1, 4.4, -1.9), h - V(0, 0.4, 0), h - V(0, 0.35, 0), u, T), 50, 4
end, SC)
local function wallPair(t)
  local dad, kid = rig("Dad"), rig("Kid")
  at(dad, HM(-12, 2.6), HM(-16, 2.6)); clip(dad, "breathing_idle", t)
  at(kid, HM(-11.6, 0.4), HM(-13, 2.6)); clip(kid, "breathing_idle", t)
  return dad, kid
end
add("A59 hand on chalk", "home", function(t, u, d, T)
  local dad, kid = wallPair(t); arm(dad, "R", 92, 4 + 10 * math.sin(t * 2.4)); head(dad, 4, 0); solve(dad)
  arm(kid, "L", 88, -18); head(kid, 0, -30); solve(kid)
  return move(V(12992, 4, 5.5), V(12991.4, 4.2, 4.8), V(12986.8, 5, 2), V(12986.8, 5.2, 2), u, T), 54, 7
end)
add("A60 dad laughs", "home", function(t, u, d, T)
  local dad = wallPair(t); at(dad, HM(-12, 2.6), HM(-8, 4)); laugh(dad, t); head(dad, 24, 0); solve(dad)
  return OSCam.push("A60", { sub = dad, size = "waist", yaw = -20 }, u, d, T)
end)
local function talkPair(t)
  local dad, kid = rig("Dad"), rig("Kid"); at(dad, HM(-10, 1.6), HM(-8, 3)); at(kid, HM(-8, 3), HM(-10, 1.6))
  clip(dad, "breathing_idle", t); clip(kid, "breathing_idle", t); return dad, kid
end
add("A61 not a curse", "home", function(t, u, d, T)
  local dad, kid = talkPair(t); flap(dad, T); head(dad, -6, 0); solve(dad)
  return OSCam.push("A61", { sub = dad, size = "waist", yaw = 30, dist = 7, avoid = { kid } }, u, d, T)
end)
add("A62 just being poor", "home", function(t, u, d, T)
  local dad, kid = talkPair(t); arm(dad, "R", 72, -8); flap(dad, T); solve(dad); head(kid, -10, 0); solve(kid)
  return OSCam.push("A62", { sub = dad, size = "waist", yaw = -30, dist = 8, avoid = { kid } }, u, d, T)
end)
---------------------------------------------------------------- L23-L27 the Long Night
local function rainStars(t, u, seed)
  local ms = { P.Comet3, P.Comet4, P.Comet5, P.Comet6 }   -- drawn 3x thick: a star at 250 studs read as a dot
  for i, m in ms do
    local k = (u * 1.1 + hash(seed .. i)) % 1
    local a = V(11962 + 70 * hash(seed .. "x" .. i), 58 + 24 * hash(seed .. "y" .. i), 62 + 40 * hash(seed .. "z" .. i))   -- reviewer r2: at y 30-50 the Upper Town bridge hid them (A63 showed no streaks)
    local b = a + V(22, -16, 8)
    m.Head.Size = V(3.4, 3.4, 3.4); for j = 1, 3 do local tl = m["Tail" .. j]; tl.Size = V(({ 1.9, 1.3, 0.7 })[j], ({ 1.9, 1.3, 0.7 })[j], tl.Size.Z) end
    comet(m, a:Lerp(b, k), (b - a).Unit, 60)
  end
end
add("A63 long night", "reveal", function(t, u, d, T)
  rainStars(t, u, "ln"); local kid = rig("Kid"); at(kid, L(1.5, 168), L(0, 60)); clip(kid, "breathing_idle", t); head(kid, 40, 0); solve(kid)   -- reviewer r2: the kid was out of frame
  return move(V(12001, 6, 184), V(11998, 7, 172), V(12000, 40, 40), V(11997, 44, 40), u, T), 64, 20   -- V2 passed under a clothesline: a shirt swept the top of frame (pop 1958)
end)
add("A64 starlight on face", "under", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, L(0, 42), L(0, 50)); clip(kid, "breathing_idle", t); head(kid, 40, 10 * math.sin(t)); solve(kid)
  star(P.Star2, CFrame.new(H(kid) + V(-6 + 10 * u, 9, 8)), 3 + 2 * math.sin(T * 20))
  return OSCam.push("A64", { sub = kid, size = "full", yaw = 20, push = -0.25 }, u, d, T)
end)
local TER = Vector2.new(11944, -63)   -- the NW mansion's roof terrace (front half; the floor found by a ray from above)
local function party(t, arms)
  local ppl = {}
  for i, n in { "RichMan", "Butler", "Gardener", "Daughter" } do
    local r = rig(n); local p = TER + Vector2.new(-6 + i * 2.6, (i % 2) * 1.4)
    at(r, p, p + Vector2.new(0, 6), { y0 = 75 }); clip(r, "breathing_idle", t + i)
    local w = math.sin(t * 7 + i)
    if arms then bothArms(r, 165, 14) else bend(r, 6 * w, 0); arm(r, "R", 90 + 40 * w, 20); arm(r, "L", 90 - 40 * w, 20) end
    head(r, arms and 28 or 6, 0); solve(r); ppl[#ppl + 1] = r
  end
  return ppl
end
add("A65 roof party", "upper", function(t, u, d, T)
  local ppl = party(t, false); local c = hrp(ppl[2]).Position
  return move(c + V(10, 5, 24), c + V(9, 4.6, 21), c + V(0, -0.5, 0), c + V(0, 0, 0), u, T), 58, 24
end)
add("A66 trumpet", "upper", function(t, u, d, T)
  local ppl = party(t, false); local b = rig("Butler"); bothArms(b, 95, -22); head(b, 16, 0); bend(b, -8); solve(b)
  return OSCam.push("A66", { sub = b, size = "waist", yaw = 15, dist = 7, avoid = ppl }, u, d, T)
end)
add("A67 fireworks", "upper", function(t, u, d, T)
  local ppl = party(t, true); local g = rig("Daughter")
  burst(CFrame.new(hrp(g).Position + V(-4, 18, -30)), clamp(u * 1.2), 7)
  twinkle(hrp(g).Position + V(6, 14, -26), 8, u)
  local lv = hrp(g).LookVector
  return OSCam.wide("A67", { center = hrp(g).Position - V(0, 3 * g:GetScale(), 0), yaw = math.deg(math.atan2(lv.X, lv.Z)), dist = 20, lens = 6.5, aim = 4, avoid = ppl }, u, d, T)   -- the party wide, fireworks above (a guest's robe filled the push)
end)
local function netMen(t, k, missed)
  local a, b = rig("RichMan"), rig("Gardener")
  at(a, U(26, -12), U(26, -20)); at(b, U(32, -10), U(32, -20))
  for i, r in { a, b } do
    clip(r, "breathing_idle", t); bend(r, (missed and 30 or 0) * k); bothArms(r, 150 - (missed and 50 or 20) * k, 6); head(r, 30, 0); solve(r)
  end
  prop(P.Net, netCF(a)); prop(P.Net2, netCF(b))
  return a, b
end
add("A68 silver nets", "upper", function(t, u, d, T)
  local a, b = netMen(t, u, false); local hoop = (netCF(a) * CFrame.new(0, 6.8, 0)).Position
  local k = math.min(1, u / 0.6); local from = hoop + V(14, 26, -30)
  if k < 1 then comet(P.Comet, from:Lerp(hoop, ease(k)), (hoop - from).Unit, 24 * (1 - k) + 4) else   -- the comet's light and glow fade out as the star's fades in: switching them in one frame popped the lawn (2153)
    local fk = clamp((u - 0.6) / 0.15); star(P.Star, CFrame.new(hoop - V(0, 0.9, 0)), 3 * fk)
    if fk < 1 then comet(P.Comet, hoop, (hoop - from).Unit, 4 * (1 - fk)); P.Comet.Head.PointLight.Brightness = 4 * (1 - fk); P.Comet.Head.BillboardGui.ImageLabel.ImageTransparency = fk end
  end
  local h = hrp(a)
  return move((h * CFrame.new(-9, -1.4, -14)).Position, (h * CFrame.new(-5, -1.2, -13)).Position, h.Position + V(2, 4.5, 0), h.Position + V(2.5, 5, 0), u, T), 64, 14
end)
add("A69 doors slam", "under", function(t, u, d, T)
  local r = rig("L2"); at(r, L(-11.2, -28.5), L(-14, -28.5)); Act.play(r, "pull", t); solve(r)
  return OSCam.push("A69", { sub = r, size = "wide", yaw = 15, fg = "Barrel" }, u, d, T)
end)
add("A70 bolt", "under", function(t, u, d, T)
  -- (the bolt insert read as a flat wall: a closer angle on the door shutting instead)
  local r = rig("L2"); at(r, L(-11.2, -28.5), L(-14, -28.5)); Act.play(r, "pull", 0.9 + t); solve(r)
  return OSCam.push("A70", { sub = r, size = "waist", yaw = 70, dist = 6 }, u, d, T)
end)
add("A71 except me", "under", function(t, u, d, T)
  local kid = rig("Kid"); sweep(kid, t, L(0.8, 1.6), L(3, 5), false)
  return OSCam.wide("A71", { center = V(12000, 0.4, 0), yaw = 200, dist = 18, lens = 2, fov = 64, people = { kid }, fg = "Barrel" }, u, d, T)
end)
add("A72 sweeps under gap", "under", function(t, u, d, T)
  local kid = rig("Kid"); sweep(kid, t, L(1.4, 2.2), L(4, 5), u > 0.55)
  return OSCam.push("A72", { sub = kid, size = "wide", yaw = 30, fg = "Barrel" }, u, d, T)
end)
local function whiteSky(k, t, u, d, T)
  local kid = rig("Kid"); at(kid, L(2.4, -1.4), L(2.4, 6)); Act.play(kid, "startled", t); arm(kid, "R", 125, 14); head(kid, 30, 0); solve(kid)
  star(P.Star2, CFrame.new(H(kid) + V(0, 12 - 4 * u, 3)), 6 + 6 * u)
  return OSCam.jump("A73", { sub = kid, size = "waist", yaw = 15 }, k, 2, u, d, T)
end
add("A73 sky white", "under", function(t, u, d, T) return whiteSky(1, t, u, d, T) end, SC)
add("A74 went white", "under", function(t, u, d, T) return whiteSky(2, t + 0.7, u, d, T) end, SC)
---------------------------------------------------------------- L28-L30 the star's fall
add("A75 nets miss", "upper", function(t, u, d, T)
  local a, b = netMen(t, u, true)
  local from, to = V(11990, 70, -40), V(12060, 38, 10); comet(P.Comet, from:Lerp(to, u), (to - from).Unit, 30); P.Comet.Head.PointLight.Brightness = 2   -- dimmer: its light swept the mansion (pop 2352)
  local h = hrp(a)
  return move((h * CFrame.new(-11, -1, -12)).Position, (h * CFrame.new(-4, -1, -14)).Position, h.Position + V(3, 4, 0), h.Position + V(5, 4.5, 0), u, T, 3), 64, 14
end)
add("A76 falls on face", "upper", function(t, u, d, T)
  local r = rig("RichMan"); local k = ease(clamp(u * 1.5 - 0.2))
  at(r, U(-10, 40), U(-10, 34), { tilt = CFrame.Angles(rad(-80 * k), 0, 0), dy = -1.6 * k * r:GetScale() }); clip(r, "breathing_idle", t)
  bothArms(r, 150 - 40 * k, 10); head(r, 20, 0); solve(r); r:SetAttribute("QA_Air", true)
  prop(P.Net, netCF(r))
  return OSCam.push("A76", { sub = r, size = "full", yaw = 60, fg = "Bush" }, u, d, T)
end)
local ROOF
add("A77 roof bounce", "upper", function(t, u, d, T)
  ROOF = ROOF or V(12056, ground(12056, 4, 95), 4)
  local from, hit, out = ROOF + V(-14, 14, -6), ROOF + V(0, 0.6, 0), ROOF + V(3, 3, -6)   -- bounces away from the lens: flying at it, its glow filled the frame (pops 2415-2427)
  local p
  if u < 0.45 then p = from:Lerp(hit, u / 0.45) else local k = (u - 0.45) / 0.55; p = hit:Lerp(out, k) + V(0, 3 * math.sin(k * math.pi), 0) end
  comet(P.Comet, p, (u < 0.45 and (hit - from) or (out - hit)).Unit, 6); P.Comet.Head.PointLight.Brightness = 0   -- the gold roof flickered with any moving light (pops 2415-2427); the glow image stays
  if u > 0.45 then local bk = clamp((u - 0.45) * 2.5); burst(CFrame.new(hit), bk, 1.2 * clamp(bk * 1.5)); P.Burst.BurstCore.PointLight.Brightness = 0 end   -- grows in: it lit the gold roof in one frame (pops 2415-2418)
  return move(ROOF + V(9, 3, 10), ROOF + V(8, 3.2, 8.6), ROOF + V(0, 1, 0), ROOF + V(1, 1.4, 0), u, T, 3), 56, 12
end)
local function mayorBed(t)
  local m = rig("Mayor"); local s = m:GetScale()
  put(m, 11990, -1.4, 11990, 6, { y = 33.8, dy = -1.5 * s }); clip(m, "breathing_idle", t); hips(m, 90); m:SetAttribute("QA_Air", true)
  return m
end
add("A78 star rolls", "mayor", function(t, u, d, T)
  local m = mayorBed(t); Act.play(m, "startled", t); hips(m, 90); head(m, -10, -40); solve(m)
  local a, b = V(11993, 32.7, 7), V(11999, 32.7, 1); star(P.Star, CFrame.new(a:Lerp(b, u)) * CFrame.Angles(0, 0, -u * 12), 3)
  return shotM(OSCam.push("A78", { sub = m, size = "full", yaw = -30 }, u, d, T))   -- reviewer r2: from +30 his body hid the rolling star
end)
add("A79 dives too late", "mayor", function(t, u, d, T)
  local m = rig("Mayor"); local k = ease(u * 1.4)
  at(m, MR(-6.0, 0), MR(0, 0)); clip(m, "breathing_idle", t); bend(m, 34 * k)   -- lunging over the rail: feet stay down
  arm(m, "R", 170, 4); arm(m, "L", 150, 8); head(m, 20, 0); solve(m); m:SetAttribute("QA_Air", true)
  star(P.Star, CFrame.new(V(12000, 31.9 - 6 * clamp(u * 1.3 - 0.2) ^ 2, 0)), 3)
  return shotM(OSCam.push("A79", { sub = m, size = "full", yaw = 40 }, u, d, T))
end)
add("A80 star down the shaft", "under", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, L(2.4, -1.4), L(10, -1)); clip(kid, "breathing_idle", t); head(kid, 55, 0); bothArms(kid, 120 * u, 4); solve(kid)
  local top, bot = V(12000, 30, 0), H(kid) + V(0, 2.4, 0.4); star(P.Star, CFrame.new(top:Lerp(bot, u ^ 1.6)), 4)
  return move(V(12008, 1.6, 11.5), V(12007.4, 1.7, 10.8), V(12000.5, 9, 0), V(12000.5, 8, 0), u, T), 68, 9
end)
---------------------------------------------------------------- L30-L33 the wish
local function holding(t, up, dy)
  local kid = rig("Kid"); at(kid, L(2.4, -1.4), L(10, -1)); clip(kid, "breathing_idle", t); bothArms(kid, up or 70, -6); return kid
end
add("A81 catches", "under", function(t, u, d, T)
  local kid = holding(t, 70); head(kid, -8, 0); solve(kid)
  local hc = Act.handsCF(kid, -0.3); star(P.Star, hc, 3.2 - 1.4 * u); burst(CFrame.new(hc.Position), u, 0.5)
  return OSCam.push("A81", { sub = kid, size = "full", yaw = 20 }, u, d, T)   -- was waist: the catch flash filled the lens
end)
add("A82 warm star", "under", function(t, u, d, T)
  local kid = holding(t, 62); head(kid, -20, 0); solve(kid)
  local hc = Act.handsCF(kid, -0.3); star(P.Star, hc * CFrame.Angles(0, t, 0), 1.9 + 0.6 * math.sin(T * 6))
  local h = hrp(kid)
  return move((h * CFrame.new(0.8, 0.6, -3.2)).Position, (h * CFrame.new(0.7, 0.55, -2.7)).Position, hc.Position, hc.Position, u, T), 48, 3
end)
add("A83 it hummed", "under", function(t, u, d, T)
  local kid = holding(t, 66); head(kid, -14, 0); solve(kid); star(P.Star, Act.handsCF(kid, 0.2), 4 + math.sin(T * 6))
  return OSCam.push("A83", { sub = kid, size = "full", yaw = 20 }, u, d, T)
end)
add("A84 not gold", "under", function(t, u, d, T)
  local kid = holding(t, 50); head(kid, 55, 0); solve(kid); star(P.Star, Act.handsCF(kid, 0.2), 3.5)
  return OSCam.push("A84", { sub = kid, size = "full", yaw = 30, lens = 1.4, fg = "Barrel" }, u, d, T)
end)
add("A85 star to chest", "under", function(t, u, d, T)
  local kid = holding(t, 44); head(kid, -6, 0); solve(kid); star(P.Star, Act.handsCF(kid, 0.6), 4)
  return OSCam.push("A85", { sub = kid, size = "waist", yaw = -15, push = 0.12 }, u, d, T)
end)
local function wish(k, t, u, d, T)
  local kid = holding(t, 50); head(kid, 2, 0); flap(kid, T); solve(kid)
  local hc = Act.handsCF(kid, 0.4)
  if k == 2 and u > 0.45 then local f = (u - 0.45) / 0.55; burst(CFrame.new(hc.Position), f, 0.7); star(P.Star, CFrame.new(hc.Position + V(0, 14 * f * f, 0)), 6)
  else star(P.Star, hc, 4) end
  -- A87 full figure: the star rises 14 studs past his face, a waist shot had its points filling the lens (V2 pops 2750-52)
  return OSCam.jump("A86", { sub = kid, size = k == 2 and "full" or "waist", yaw = 10 }, k, 2, u, d, T)
end
add("A86 I want my dad", "under", function(t, u, d, T) return wish(1, t, u, d, T) end)
add("A87 to see again", "under", function(t, u, d, T) return wish(2, t + 1, u, d, T) end)
---------------------------------------------------------------- L34-L37 the morning; the ceiling comes down
add("A88 morning door", "homeday", function(t, u, d, T)
  local kid = rig("Kid"); walk(kid, HM(-9, -8.8), HM(-9, -5.6), t, { speed = 2.6 }); head(kid, 6, 0); solve(kid)
  return OSCam.push("A88", { sub = kid, size = "wide", yaw = -30, fg = "Crate" }, u, d, T)
end)
local function dadTurns(t, k)
  local dad = rig("Dad"); local f = HM(6, -12):Lerp(HM(-6, -3), k); at(dad, HM(6, -6.6), f); clip(dad, "breathing_idle", t); return dad
end
add("A89 dad turns", "homeday", function(t, u, d, T)
  local dad = dadTurns(t, ease(u * 1.3)); head(dad, 2, 0); solve(dad)
  local h = H(dad)
  return move(V(13001.6, 3.6, -1.4), V(13002.2, 3.7, -2.0), h - V(0, 1.6, 0), h - V(0, 1.4, 0), u, T), 58, 7
end)
add("A90 clear eyes", "homeday", function(t, u, d, T)
  local dad = dadTurns(t, 1); head(dad, 0, 0); solve(dad)
  local fd = dad.Head:FindFirstChildOfClass("Decal")
  if fd then swapped = { fd, fd.Texture }; fd.Texture = "rbxassetid://106784400879270" end
  return OSCam.push("A90", { sub = dad, size = "close", yaw = 8 }, u, d, T)
end)
local function hugPair(t)
  local dad, kid = rig("Dad"), rig("Kid"); at(dad, HM(1, -4.2), HM(1, 0)); at(kid, HM(1, -2.6), HM(1, -8)); return dad, kid
end
add("A91 you got tall", "homeday", function(t, u, d, T)
  local dad, kid = hugPair(t)
  if u < 0.55 then Act.play(dad, "hug", 0); flap(dad, T); head(dad, -14, 0); solve(dad); Act.play(kid, "hug", 0); head(kid, 20, 0); solve(kid)   -- hold the hug's first pose: V2 snapped into it (pop 2889)
  else local h = (u - 0.55) * d; Act.play(dad, "hug", h); Act.play(kid, "hug", h) end
  return OSCam.push("A91", { sub = dad, size = "waist", yaw = 70, dist = 8, avoid = { kid } }, u, d, T)
end)
add("A92 above us", "homeday", function(t, u, d, T)
  local dad, kid = hugPair(t); Act.play(dad, "hug", 1 + t); Act.play(kid, "hug", 1 + t)
  local k = ease(u * 2); head(dad, 30 * k, 0); head(kid, 40 * k, 0); solve(dad); solve(kid)
  local c = (H(dad) + H(kid)) / 2
  return move(c + V(5, -0.6, 2.4), c + V(4.4, -0.5, 2.1), c + V(0, -0.2, 0), c, u, T), 52, 5
end)
add("A93 crack", "homeday", function(t, u, d, T)
  hugPair(t); dust(V(12997, 0, -2), 5, 9.6, t * 2)
  return shake(dolly(V(12998, 4.4, 5), V(12998, 4.2, 4.6), V(12997, 10, -2), V(12997, 10, -2), u, LIN), T, 0.5), 60, 8
end)
add("A94 ceiling falls", "mayor", function(t, u, d, T)
  local cu = clamp(u * 1.2); cave(cu * cu * (3 - 2 * cu))   -- smooth start: the V2 crash jumped (pop 2970)
  local m = rig("Mayor"); local k = clamp(u * 1.4 - 0.3)
  at(m, MR(-3.4 + 1.6 * k, 1.6), MR(4, 2.4), { tilt = CFrame.Angles(rad(-75), 0, 0), dy = -1.8 * m:GetScale() }); clip(m, "breathing_idle", t)
  local w = math.sin(t * 8); arm(m, "R", 150 + 20 * w, 10); arm(m, "L", 150 - 20 * w, 10); head(m, 50, 0); solve(m); m:SetAttribute("QA_Air", true)
  return shotM(move(V(12004.5, 33.4, 4.5), V(12004, 33.35, 4.2), H(m), H(m) + V(0, 0.1, 0), u, T, 3), 58, 10)   -- in front of him as he crawls out (was aimed at the rubble: no face 1.5 s)
end)
add("A95 on his bed", "mayor", function(t, u, d, T)
  cave(1)
  local m = rig("Mayor"); at(m, MR(-4.6, 4.6), MR(-9, 2)); clip(m, "breathing_idle", t)
  local w = math.sin(t * 11); bend(m, 26 + 6 * w); head(m, -10 + 8 * w, 0); arm(m, "R", 90, -30); solve(m)
  return shotM(move(V(12011, 37.2, 9.8), V(12010, 37, 9.2), V(11991, 33.4, 0), V(11991, 33.4, 0.4), u, T), 64, 20)
end)
---------------------------------------------------------------- L38-L41 thirty-one lines: it takes it
add("A96 turns to wall", "homeday", function(t, u, d, T)
  local kid = rig("Kid"); local f = HM(-7, 8):Lerp(HM(-16, 1.4), ease(u * 1.4)); at(kid, HM(-7, 1.4), f); clip(kid, "breathing_idle", t); head(kid, 6, 0); solve(kid)
  return OSCam.push("A96", { sub = kid, size = "full", yaw = 40, fg = "Crate" }, u, d, T)
end)
add("A97 thirty-one lines", "homeday", function(t, u, d, T)
  local c = V(12986.6, 6.4, 1.0)
  return move(c + V(4.6, -0.2, -2.6), c + V(4.0, -0.1, 2.4), c + V(0, 0, -1.4), c + V(0, 0, 1.6), u, T), 46, 4.6
end)
local function realise(k, t, u, d, T)
  local kid = rig("Kid"); at(kid, HM(-6.4, 1.8), HM(-3, -1)); clip(kid, "breathing_idle", t); head(kid, -4, 0); solve(kid)
  return OSCam.jump("A98", { sub = kid, size = "waist", yaw = 12, dist = 6.5 }, k, 2, u, d, T)
end
add("A98 wish doesn't make luck", "homeday", function(t, u, d, T) return realise(1, t, u, d, T) end, SC)
add("A99 underside over roof", "homeday", function(t, u, d, T)
  fill(V(13006, 7, -10), 2.2, 18)   -- between the lens and the underside it looks up at
  return move(V(13006, 3.2, -3.4), V(13006.4, 3.2, -4.4), V(13006, 10, -16), V(13006, 10.5, -16), u, T), 54, 12
end)
add("A100 from whoever is closest", "homeday", function(t, u, d, T) return realise(2, t + 2, u, d, T) end, SC)
add("A101 garden callback", "upper", function(t, u, d, T) return gardenWide("A101", t, u, d, T) end)
add("A101b gardener alone", "upper", function(t, u, d, T)   -- A101 ran 3.3 s (over 3): a second angle on the same line
  local g = rig("Gardener"); at(g, U(35, 6), U(39, 6)); clip(g, "breathing_idle", t)
  local w = math.sin(t * 9); bothArms(g, 70 + 10 * w, 4 - 14 * w); head(g, -8, 0); solve(g)
  return OSCam.push("A101b", { sub = g, size = "full", yaw = -40, fg = "Bush" }, u, d, T)
end)
add("A102 except us", "reveal", function(t, u, d, T)
  local kid = rig("Kid"); at(kid, L(4, 88), L(4, 80)); clip(kid, "breathing_idle", t); head(kid, 40, 0); solve(kid)
  local h = hrp(kid).Position
  return move(h + V(2, 1.2, 6), h + V(3.6, 3, 12), h + V(0, 1.2, 0), h + V(0, 12, -2), u, T), 66, 10
end)
add("A103 gate callback", "upper", function(t, u, d, T) return gateWide("A103", t, u, d, T) end)
add("A104 stilts through houses", "under", function(t, u, d, T)
  walk(rig("L1"), L(-34, 36), L(-34, 50), t, { speed = 2.6 }); walk(rig("L3"), L(-38, 52), L(-50, 40), t, { speed = 2.4 })
  walk(rig("L2"), L(-4, 44), L(-4, 58), t, { speed = 2.8 })
  return move(V(12004, 1.8, 30), V(12003, 2.2, 33), V(11983, 15, 60), V(11983, 16, 60), u, T), 64, 30
end)
add("A105 kid walks street", "under", function(t, u, d, T)
  local kid = rig("Kid"); local a, b = L(-1, 24), L(-1, 36)
  walk(kid, a, b, t, { speed = 2.4 }); head(kid, -6, 30 * math.sin(t * 1.6)); solve(kid)
  local f = rig("L2"); at(f, L(9, 30), L(0, 30)); clip(f, "breathing_idle", t)
  local s = kid:GetScale(); local y = 0.4 + 3 * s
  local pa, pb = pace(a, b, 2.4, kid, d, y)
  return OSCam.travel("A105", { a = pa, b = pb, scale = s, side = 35, avoid = { f } }, u, d, T)
end)
add("A106 bakery callback", "under", function(t, u, d, T)
  local b = rig("L2"); at(b, L(-8.4, 40), L(-12.8, 40)); Act.play(b, "kneel", 1 + t); solve(b); dust(V(11984, 14, 40), 3, 14, t, true)
  return move(V(11997, 2.4, 35), V(11996.4, 2.6, 35.8), V(11989.5, 4, 40), V(11989.5, 4.3, 40), u, T), 60, 10
end)
add("A107 river callback", "under", function(t, u, d, T)
  local w = rig("L1"); at(w, L(-9, 65.4), L(-9, 70)); clip(w, "breathing_idle", t); bothArms(w, 40, -8); head(w, -30, 0); solve(w)
  return OSCam.push("A107", { sub = w, size = "full", yaw = -30, fg = "Bush" }, u, d, T)
end)
add("A108 baby callback", "under", function(t, u, d, T)
  local m = mother(t); local h = hrp(m)
  return move((h * CFrame.new(2.4, 0.6, -9)).Position, (h * CFrame.new(2.1, 0.6, -8)).Position, h.Position + V(0, 2.0, 0), h.Position + V(0, 2.2, 0), u, T), 56, 8
end)
add("A109 dad's eyes", "homeday", function(t, u, d, T)
  local dad = rig("Dad"); at(dad, HM(6, -6.6), HM(6, -12)); clip(dad, "breathing_idle", t); head(dad, 14, 0); solve(dad)
  return OSCam.push("A109", { sub = dad, size = "waist", yaw = 40, dist = 7 }, u, d, T)
end)
add("A110 for a pony", "upper", function(t, u, d, T)
  local g = rig("Daughter"); local pc = U(-2.2, 27.6)
  P.Pony:ScaleTo(1); prop(P.Pony, CFrame.lookAt(V(pc.X, 31.3, pc.Y), V(pc.X + 1, 31.3, pc.Y - 1)))
  at(g, U(-2.2, 25.0), U(-2.2, 20)); clip(g, "breathing_idle", t); arm(g, "R", 85, -10 + 18 * math.sin(t * 5)); head(g, -6, 0); mouth(g, 1); solve(g)
  return OSCam.push("A110", { sub = g, size = "wide", yaw = 15 }, u, d, T)
end)
---------------------------------------------------------------- L47-L52 the mayor looks down; where to stand
add("A111 steps under gap", "under", function(t, u, d, T)
  local kid = rig("Kid"); walk(kid, L(4.4, 8.6), L(1.2, 2.2), t, { speed = 2.2 }); head(kid, 40 * clamp(u * 2 - 0.8), 0); solve(kid)
  return OSCam.push("A111", { sub = kid, size = "wide", yaw = 25, fg = "Barrel" }, u, d, T)
end)
local function mayorRail(t)
  local m = rig("Mayor"); at(m, MR(2.5, -5.9), MR(2.5, 0), { y = 31.4 }); clip(m, "breathing_idle", t); bend(m, 50); head(m, -36, 0); solve(m)
  for i, p in P.Dust:GetChildren() do
    local a = hash("pl" .. i) * 6.28; p.Size = V(0.18, 0.12, 0.18); p.Transparency = 0; p.Color = Color3.fromRGB(226, 220, 206)
    p.CFrame = m.Head.CFrame * CFrame.new(math.cos(a) * 0.55 * m:GetScale(), 0.62 * m:GetScale(), math.sin(a) * 0.55 * m:GetScale())
  end
  used[P.Dust] = true
  return m
end
add("A112 mayor looks down", "mayor", function(t, u, d, T)   -- from across the Gap (from below, a deck beam crosses the hole)
  local m = mayorRail(t)
  return shotM(move(V(12004.5, 33.4, 3.4), V(12004.2, 33.6, 2.8), H(m) - V(0, 1.2, 0), H(m) - V(0, 1.0, 0), u, T), 54, 10)
end)
add("A113 scared", "mayor", function(t, u, d, T)
  local m = mayorRail(t)
  local h = H(m)
  return shotM(OSCam.push("A113", { sub = m, size = "waist", yaw = 0 }, u, d, T))   -- reviewer r2: hat filled the frame, face read neutral
end, { Mayor = "scared" })
add("A114 next star", "reveal", function(t, u, d, T)
  star(P.Star, CFrame.new(12002, 17, 128) * CFrame.Angles(0, 0, t), 3 + 1.5 * math.sin(T * 5)); P.Star:ScaleTo(2.5)
  local kid = rig("Kid"); at(kid, L(-3, 160), L(0, 60)); clip(kid, "breathing_idle", t); head(kid, 40, 0); solve(kid)
  return move(V(11992, 3.0, 185), V(11992.8, 3.2, 183.5), V(12002, 15, 128), V(12002.3, 15.6, 128), u, T), 60, 5
end)
add("A115 where to stand", "under", function(t, u, d, T)
  local kid = rig("Kid"); walk(kid, L(4.8, 1.4), L(2.4, -1.4), t, { speed = 1.6 })
  local hp = hrp(kid).Position; if (Vector2.new(hp.X, hp.Z) - Vector2.new(12000, 0)).Magnitude < 6.4 then kid:PivotTo(kid:GetPivot() + V(0, 0.44, 0)) end   -- stand ON the 0.44 Gap disc, not in it
  head(kid, 30 * clamp(u * 2 - 0.6), 0); solve(kid)
  return OSCam.push("A115", { sub = kid, size = "full", yaw = 20, fg = "Barrel" }, u, d, T)
end)
add("A116 so does he", "mayor", function(t, u, d, T)
  local m = rig("Mayor"); walk(m, MR(0, -6.4), MR(0, -10), t, { speed = 1.1, lookAt = MR(0, 0) }); bend(m, 12); head(m, -30, 0); solve(m)
  local h = H(m)
  return shotM(OSCam.push("A116", { sub = hrp(m), size = "full", yaw = 30, aim = 3.2, push = -0.15 }, u, d, T))   -- he walks away: aim at his body
end)
end)()

-- DARK SHOTS (zaiyh 2026-12-14 "fix the dark shots"): look_check on V2 = brightness 0.67x Old Souls, black 37% vs his 18%;
-- 27 of 103 shots were over half black. Lift them in the scene (fill = the warm lamp the driver puts by the lens, exp = EV
-- for that shot only), never the grade. Numbers: % black in V2 (1 frame/s). Sky shots: exposure only (a near lamp lights nothing).
local DARK = {
  A53 = { exp = 1.0, fill = 1.6 },  -- 91%
  A52 = { exp = 0.9, fill = 1.6 },  -- 82%
  A108 = { exp = 0.9, fill = 1.6 }, -- 81%
  A102 = { exp = 0.8 },             -- 84% sky
  A114 = { exp = 0.8 },             -- 84% sky
  A18 = { exp = 0.6, fill = 1.2 },  -- 77%
  A76 = { exp = 0.6, fill = 1.2 },  -- 74%
  A26 = { exp = 0.6 },              -- 74% looking up the Gap
  A63 = { exp = 0.6 },              -- 74% sky
  A8 = { exp = 0.6 },               -- 72% sky
  A13 = { exp = 0.6, fill = 1.2 },  -- 72%
  A99 = { exp = 0.5, fill = 1.0 },  -- 70%
  A42 = { exp = 0.6 },              -- 69% through the window
  A12 = { exp = 0.5 },              -- 68% tower, sky
  A25 = { exp = 0.6, fill = 1.0 },  -- 67% the Gap sign
  A41 = { exp = 0.5, fill = 1.0 },  -- 65%
  A9 = { exp = 0.4, fill = 1.0 },   -- 65%
  A23 = { exp = 0.5, fill = 1.0 },  -- 63%
  -- second tier (V2 black 50-60%): exposure + fill; sky/street wides exposure only
  A15 = { exp = 0.5 }, A68 = { exp = 0.5, fill = 1.0 }, A111 = { exp = 0.5 }, A100 = { exp = 0.5, fill = 1.0 },
  A75 = { exp = 0.5, fill = 1.0 }, A98 = { exp = 0.5, fill = 1.0 }, A113 = { exp = 0.5, fill = 1.0 }, A16 = { exp = 0.5 },
  A104 = { exp = 0.5 },
  -- third tier (40-50%): a small exposure lift
  A115 = { exp = 0.3 }, A65 = { exp = 0.3 }, A103 = { exp = 0.3 }, A14 = { exp = 0.3 }, A10 = { exp = 0.3 }, A4 = { exp = 0.3 },
  A36 = { exp = 0.3 }, A27 = { exp = 0.3 }, A112 = { exp = 0.3 }, A29 = { exp = 0.3 }, A22 = { exp = 0.3 }, A50 = { exp = 0.3 },
  A33 = { exp = 0.3 }, A55 = { exp = 0.3 }, A48 = { exp = 0.3 }, A58 = { exp = 0.3 }, A80 = { exp = 0.3 }, A109 = { exp = 0.3 },
  A34 = { exp = 0.3 },
  -- reviewer r2: blown whites (the burst on her white dress; star light on the pale Gap floor)
  A2 = { exp = -0.3 }, A81 = { exp = -0.3 }, A83 = { exp = -0.3 }, A84 = { exp = -0.3 },
}
for _, s in S do local k = DARK[s.name:match("^(%S+)")]; if k then s.exp = (s.exp or 0) + k.exp; s.fill = k.fill or s.fill end end

-- WIDES THAT SHOW THE SET (zaiyh: "you didn't show the scenery"): shot_mix measured these paper-W shots as full figures
-- (person 0.30-0.53 of frame height). Each camera backs straight out along its view by k so the person is < 0.26 tall.
local WIDEN = { A1=1.62, A6=1.69, A13=1.38, A16=1.42, A20=1.69, A22=2, A29=1.42, A30=1.58, A45=2, A46=1.77, A48=1.3, A50=1.19, A55=1.5, A69=1.15, A72=1.5, A80=1.38, A88=1.5, A104=1.35, A111=1.65,
  A53=1.15, A89=1.15, A106=1.15 }   -- closer than their paper size
for _, s in S do
  local k = WIDEN[s.name:match("^(%S+)")]
  if k then local f = s.fn; s.fn = function(...)
    local cf, fov, focus = f(...); local want = (k - 1) * (focus or 10)
    local hit = workspace:Raycast(cf.Position, -cf.LookVector * (want + 1.5))   -- stop short of a wall behind the lens (A20/A67/A72/A104 backed into one)
    local back = hit and math.max(0, hit.Distance - 1.5) or want
    return cf * CFrame.new(0, 0, back), fov, (focus or 10) + back
  end end
end

-- WHOLE-VIDEO EXPOSURE (test for zaiyh's eye, 2026-12-14): look_check black 33% vs Old Souls 18%, brightness 0.71x
local GLOBAL_EV = 0   -- +0.4 tested (lighting_before_after.jpg), waiting on zaiyh
for _, s in S do s.exp = (s.exp or 0) + GLOBAL_EV end
