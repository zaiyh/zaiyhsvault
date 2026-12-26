-- The gate stills: the plan's own camera rows, six per set, with the cast in them. SHOT is set by look_gate.py.
local old = workspace:FindFirstChild("Actors"); if old then old:Destroy() end
local A = Instance.new("Model"); A.Name = "Actors"; A.Parent = workspace
local COLS, ROWS, E, X = { 0, 8, 14, 20, 26 }, { 0, -8, -14, -20 }, 32, 200
local ACT = { { RA = { 74, -8 }, LA = { 70, -8 }, HU = -22 }, { RA = { 84, -14 }, LA = { 52, 4 }, HU = -14, HT = 16, BT = 6 }, { RA = { 66, 4 }, LA = { 80, -12 }, HU = -6, HT = -22, BF = 6 }, { RA = { 78, -16 }, LA = { 78, -16 }, HU = -26, BF = 10 }, { RA = { 40, 6 }, LA = { 74, -10 }, HU = 2, HT = 26, BT = -8 }, { RA = { 78, -6 }, LA = { 30, 8 }, HU = -10, HT = -10 } }
local function class(P, junie, hands)
  local n = 0
  for r, y in ROWS do for c, x in COLS do if r == 1 and c == 1 then put(A, "Junie", "Junie", 0, -0.8, y, 0.75, 0, junie or { RA = { 82, -10 }, LA = { 64, 0 }, HU = -20, BF = 8 }, true)
    else n += 1; local p = ACT[(n * 5 + r) % #ACT + 1]; if hands and r <= hands and (n % 3) ~= 0 then p = { RA = { 168, 6 }, LA = { 66, 0 }, HU = 6 } end; put(A, "K" .. n, "K" .. n, 0, x, y, 0.75, 0, p, true) end end end end
local hale = function(P, x, y, f, sit) return put(A, "Hale", "Hale", 0, x, y, sit and 1.75 or 0, f, P, sit) end
local desk = { RA = { 62, -10 }, LA = { 56, -6 }, HU = -10 }
local LENS, mood
local S = {
  s1 = function() class(); hale(desk, 23, 16, 180, true); put(A, "BoyCoat", "Boy", 0, E - 1.75, 11.3, 0, 66, { RA = { 116, 4 }, LA = { 12, 8 }, BF = 8, RL = 16, LL = -18, HT = -6 }); return { 20.2, -6.4, 2.4, 26.4, 11, 3.2, 62 } end,
  s3 = function() class(); hale(desk, 23, 16, 180, true); put(A, "BoyCoat", "Boy", 0, E - 2.4, 10, 0, 222, { RA = { 92, 10 }, LA = { -14, 6 }, RL = -22, LL = 26, BF = 5 }); return { 29, -24.8, 2.8, 24.6, 6, 3.6, 62 } end,
  s6 = function() class(); hale(desk, 23, 16, 180, true); put(A, "BoyCoat", "Boy", 0, 3, 0.7, 0, 268, { RA = { 60, 60 }, LA = { 30, 4 }, BF = 14, RL = -24, LL = 26, HT = 8 }); return { 11.6, -3.6, 2.6, 0.4, 0.4, 3.1, 62 } end,
  s21 = function() class(nil, nil, 4); hale({ LA = { 84, -24 }, RA = { 70, -20 }, HU = -14, RL = 18, LL = -18 }, 26.6, 9.4, 80); put(A, "Boy", "Boy", 0, E - 1.7, 13.2, 0, 262, { RA = { 30, 6 }, LA = { -10, 6 }, RL = 18, LL = -16 }); return { -2.4, 7.6, 2.7, 24, 8.4, 3.5, 56 } end,
  s26 = function() class(nil, { RA = { 128, -6 }, LA = { 128, -6 }, BT = 34, HT = 16, HU = 6 }); put(A, "Boy", "Boy", 0, 5.2, -4, 0, 318, { RA = { -18, 5 }, LA = { 20, 5 }, RL = 20, LL = -20 }); return { 4.6, 6, 2.9, -1, -0.4, 2.9, 50 } end,
  s33 = function() class(nil, { RA = { 20, 8 }, LA = { 58, 0 }, BT = -34, HT = -26, HU = -10, BF = 4 }); return { 13.4, -3.4, 3, 0, 0.2, 3.1, 50 } end,
  s9 = function() for k = 0, 4 do put(A, "K" .. k + 3, "Far" .. k, X, -5 + 3 * k, -9, 0, 90, { RL = 22 * (k % 2 * 2 - 1), LL = -22 * (k % 2 * 2 - 1), RA = { -20 * (k % 2 * 2 - 1), 4 }, LA = { 20 * (k % 2 * 2 - 1), 4 } }) end; put(A, "BoyCoat", "Boy", X, 4.4, 9, 0, 0, { RL = 38, LL = -34, RA = { -42, 6 }, LA = { 48, 4 }, BF = 16, HU = 8, HT = -14 }); return { X + 1.5, 27, 2.5, X + 3.6, 8, 3.5, 62 } end,
  s10 = function() put(A, "BoyCoat", "Boy", X, 5.5, 10.6, 0, 8, { RA = { 84, 42 }, LA = { 14, 10 }, BF = 8, HT = -38, RL = 8, LL = -14 }); return { X + 1.6, 14.4, 3.2, X + 5.5, 10.4, 3.0, 42 } end,
  s12 = function() put(A, "BoyCoat", "Boy", X, 5, 11.6, 0, 0, { RL = 36, LL = -32, RA = { 40, 40 }, LA = { 44, 4 }, BF = 14, HU = 4, HT = -18 }); return { X - 4.6, 12.2, 3, X + 6, 12.2, 3.1, 44 } end,
  s14 = function() put(A, "BoyCoat", "Boy", X, 4.2, 12.8, 0, 58, { RA = { 34, 10 }, LA = { -12, 8 }, RL = -16, LL = 14, HT = 22, BF = -6 }); return { X + 0.6, 7.6, 3, X + 5.4, 13.6, 3.1, 46 } end,
  s16 = function() put(A, "BoyCoat", "Boy", X, 4.7, 17.4, 0, 0, { RA = { 74, -6 }, LA = { 74, -6 }, RL = 24, LL = -24, BF = 4, HU = -6 }); return { X + 4.6, 25.4, 3.3, X + 6.1, 20.2, 3.3, 58 } end,
  s17 = function() put(A, "BoyCoat", "Boy", X, 5.2, 20.6, 0, 14, { RA = { 60, 30 }, LA = { 20, 6 }, BF = 12, HT = -34 }); return { X + 2.2, 24.6, 3.3, X + 5.9, 20.9, 3.1, 40 } end,
  s11 = function() put(A, "BoyCoat", "Boy", X, 5.2, 11.4, 0, 180, { RA = { 30, 5 }, LA = { 88, -6 }, RL = 16, LL = -16, HT = -34, BF = 4 }); return { X + 3.4, 5.6, 3, X + 5.4, 11.4, 3.1, 50 } end,
  s13 = function() put(A, "BoyCoat", "Boy", X, 5, 15.6, 0, 180, { RA = { -12, 8 }, LA = { 72, -10 }, RL = 14, LL = -16, HT = -30, BF = 10 }); return { X + 2.2, 11.6, 2.2, X + 5.6, 15.7, 3.2, 52 } end,
  s15 = function() return { X + 4.3, 21.5, 2.7, X + 7, 21.8, 3.25, 46 } end,
  s18 = function() put(A, "BoyCoat", "Boy", X, 5.4, 23.3, 0, 150, { RA = { 40, 4 }, LA = { 20, 6 }, BF = 6, HT = 20 }); return { X + 2.6, 21.9, 2.9, X + 7, 21.9, 2.8, 62 } end,
  s19 = function() put(A, "BoyCoat", "Boy", X, 4.7, 20.8, 0, 0, { RA = { 26, 6 }, LA = { 20, 6 }, HU = -26, BF = 4 }); return { X + 4.1, 25.6, 3.1, X + 4.8, 20.8, 3.25, 40 } end,
  s20 = function() put(A, "Boy", "Boy", X, 4, 19.4, 0, 0, { RA = { 46, 30 }, LA = { 46, 30 }, HU = -10, BF = -4 }); return { X + 4, 23.4, 2.6, X + 4, 19.4, 2.7, 42 } end,
}
local hall = ({ s9 = 1, s10 = 1, s11 = 1, s12 = 1, s13 = 1, s14 = 1, s15 = 2, s16 = 2, s17 = 2, s18 = 2, s19 = 2, s20 = 2 })[SHOT]
local m = require(game.ServerStorage.CPMoods:Clone()); m.apply(hall == 2 and "halldim" or hall and "hall" or "class")
local L = S[SHOT](); local c = workspace.CurrentCamera; c.CameraType = Enum.CameraType.Scriptable
local p, q = Vector3.new(L[1], L[3], -L[2]), Vector3.new(L[4], L[6], -L[5]); c.CFrame = CFrame.lookAt(p, q) * CFrame.Angles(0, 0, math.rad(90))
c.FieldOfView = math.deg(2 * math.atan(math.tan(math.rad(L[7] / 2)) * 9 / 16))   -- on its side: the window's height is the picture's width
-- Studio sets the camera upright again when a call ends: hold it every frame until look_gate.py lets go (attribute CamHold)
local cf, fov, key = c.CFrame, c.FieldOfView, os.clock(); workspace:SetAttribute("CamHold", key)
task.spawn(function() while workspace:GetAttribute("CamHold") == key and os.clock() - key < 20 do c.CameraType = Enum.CameraType.Scriptable; c.CFrame = cf; c.FieldOfView = fov; for _, a in game:GetService("CoreGui").DraggerUI:GetDescendants() do if a:IsA("HandleAdornment") then a.Visible = false elseif a:IsA("Highlight") then a.Enabled = false end end; game:GetService("RunService").RenderStepped:Wait() end end)
for _, g in workspace:GetDescendants() do if g.Name == "Glare" and g:IsA("SurfaceGui") then g.Enabled = hall ~= 2 end end
-- the strong fill on the character (stage 3): in front of the main person, on the lens side
local who = A:FindFirstChild("Boy") or A:FindFirstChild("Junie"); if not who then return SHOT .. " staged, no people" end
local h = who.Head.Position; local f = Instance.new("Part"); f.Name = "Fill"; f.Anchored = true; f.CanCollide = false; f.CanQuery = false; f.Transparency = 1; f.Size = Vector3.one * 0.2; f.Position = h + (p - h).Unit * 4 + Vector3.new(0, 1.2, 0); f.Parent = A
local l = Instance.new("PointLight"); l.Color = Color3.fromRGB(255, 232, 206); l.Range = 9; l.Brightness = hall and 0.8 or 0.6; l.Shadows = false; l.Parent = f
return SHOT .. " staged, " .. #A:GetChildren() - 1 .. " people"
