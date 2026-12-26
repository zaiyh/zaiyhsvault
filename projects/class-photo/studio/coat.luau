-- The boy's navy zip coat, modelled so it can open (s20): BoyCoat = Boy + coat pieces that ride his torso and arms.
local SS = game.ServerStorage; local CAST, C = SS.CP_Cast, Color3.fromRGB
local old = CAST:FindFirstChild("BoyCoat"); if old then old:Destroy() end
local r = CAST.Boy:Clone(); r.Name = "BoyCoat"; local SEAM = C(36, 41, 62); local NAVY, DK, LINE, ZIP = C(62, 71, 101), C(13, 14, 19), C(84, 94, 122), C(206, 196, 170)
local function piece(name, ride) local m = Instance.new("Model"); m.Name = name; m:SetAttribute("Leg", ride); m.Parent = r
  return function(n, x, y, z, sx, sy, sz, col, rx) local p = Instance.new("Part"); p.Name = n; p.Anchored = true; p.CanCollide = false; p.Material = Enum.Material.SmoothPlastic; p.Color = col; p.Size = Vector3.new(sx, sy, sz); p.CFrame = r[ride].CFrame * CFrame.new(x, y, z) * CFrame.Angles(rx or 0, 0, 0); p.Parent = m end end
local T, A = r.Torso.Size, r["Right Arm"].Size
local w, d, h = T.X + 0.1, T.Z + 0.16, T.Y + 0.34; local y = -0.17
local b = piece("CoatBack", "Torso"); b("Back", 0, y, d / 2 - 0.04, w, h, 0.09, NAVY); b("Hem back", 0, y - h / 2 + 0.06, d / 2 - 0.03, w + 0.03, 0.12, 0.12, DK); b("Yoke", 0, T.Y / 2 - 0.3, d / 2 - 0.02, w + 0.01, 0.05, 0.1, LINE)
for i = 1, 2 do b("Quilt", 0, y - h / 2 + i * h / 3.2, d / 2 + 0.005, w - 0.04, 0.03, 0.02, SEAM) end
b("Hood", 0, T.Y / 2 - 0.02, d / 2 + 0.08, w * 0.62, 0.34, 0.26, DK); b("Belt", 0, y - 0.18, d / 2 + 0.01, w * 0.6, 0.16, 0.06, DK); for _, s in { -1, 1 } do b("Belt button", s * w * 0.24, y - 0.18, d / 2 + 0.05, 0.09, 0.09, 0.04, ZIP) end
b("Collar back", 0, T.Y / 2 + 0.07, d / 2 - 0.12, w * 0.6, 0.2, 0.12, NAVY)
for _, s in { -1, 1 } do local f = piece(s < 0 and "CoatFrontL" or "CoatFrontR", "Torso")   -- one half each: they swing open at s20
  f("Front", s * w / 4, y, -d / 2 + 0.04, w / 2, h, 0.09, NAVY); f("Side", s * (w / 2 - 0.03), y, 0, 0.07, h, d, NAVY); f("Hem", s * w / 4, y - h / 2 + 0.06, -d / 2 + 0.03, w / 2, 0.12, 0.12, DK)
  f("Zip", s * 0.03, y + 0.04, -d / 2 - 0.02, 0.045, h - 0.02, 0.04, ZIP); f("Placket", s * 0.1, y, -d / 2 - 0.01, 0.05, h, 0.04, DK); f("Pocket", s * w * 0.3, y - 0.42, -d / 2 - 0.02, w * 0.28, 0.32, 0.05, DK); f("Pocket flap", s * w * 0.3, y - 0.26, -d / 2 - 0.04, w * 0.3, 0.1, 0.05, LINE)
  for i = 1, 2 do f("Quilt", s * (w / 4 + 0.05), y - h / 2 + i * h / 3.2, -d / 2 - 0.004, w / 2 - 0.12, 0.03, 0.02, SEAM); f("Quilt side", s * (w / 2 + 0.006), y - h / 2 + i * h / 3.2, 0, 0.02, 0.03, d - 0.06, SEAM) end
  f("Collar", s * w * 0.17, T.Y / 2 + 0.06, -d / 2 + 0.1, w * 0.34, 0.26, 0.13, DK); f("Collar side", s * w * 0.31, T.Y / 2 + 0.05, 0, 0.12, 0.24, d * 0.86, DK); f("Shoulder", s * w * 0.42, T.Y / 2 + 0.02, 0, w * 0.17, 0.07, d, NAVY) end
for _, n in { "Left Arm", "Right Arm" } do local a = piece("Sleeve " .. n, n); a("Sleeve", 0, 0.09, 0, A.X + 0.11, A.Y - 0.14, A.Z + 0.11, NAVY); a("Cuff", 0, -A.Y / 2 + 0.17, 0, A.X + 0.15, 0.14, A.Z + 0.15, DK); for i = 1, 2 do a("Quilt", 0, -A.Y / 2 + 0.24 + i * (A.Y - 0.4) / 3, 0, A.X + 0.125, 0.03, A.Z + 0.125, SEAM) end; a("Shoulder seam", 0, A.Y / 2 - 0.2, 0, A.X + 0.13, 0.05, A.Z + 0.13, LINE) end
-- brass snaps: two on each pocket flap, two on each cuff
local SNAP = C(252, 232, 176)
for _, s in { -1, 1 } do local f = piece("Snaps" .. (s < 0 and "L" or "R"), "Torso"); for _, k in { -1, 1 } do f("Snap", s * w * 0.3 + k * w * 0.09, y - 0.21, -d / 2 - 0.08, 0.075, 0.075, 0.04, SNAP) end end
for _, n in { "Left Arm", "Right Arm" } do local a = piece("Snaps " .. n, n); for _, e in { -1, 1 } do for _, k in { -1, 1 } do a("Snap", k * A.X * 0.2, -A.Y / 2 + 0.17, e * (A.Z / 2 + 0.09), 0.075, 0.075, 0.04, SNAP); a("Snap", e * (A.X / 2 + 0.09), -A.Y / 2 + 0.17, k * A.Z * 0.2, 0.04, 0.075, 0.075, SNAP) end end end
r.Parent = CAST
return "BoyCoat made"
