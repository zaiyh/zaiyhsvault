-- OVEN, Mr. Finch's own kitchen at night: brick oven behind him is the only strong light. Store: oven 87385077246106, table out of 1458975532, flour 4749580948, pin 5119630531, tools shelf 130330677724044, mug, plates.
open("OVEN")
local BRICK, WOOD, PLANK = C(120, 78, 62), C(94, 56, 38), C(120, 80, 56)
B("Floor", -12, 10, -.5, 0, -9, 12, PLANK, MT.WoodPlanks) B("Ceiling", -12, 10, 11, 11.4, -9, 12, C(84, 60, 48), MT.WoodPlanks) for i = 0, 4 do B("Beam", -12, 10, 10.1, 11, -7 + i * 4.4, -6.2 + i * 4.4, WOOD, MT.Wood) end
B("BackWall", -12, 10, 0, 11, -9.6, -9, C(176, 134, 100)) B("RightWall", 10, 10.6, 0, 11, -9.6, 12, C(176, 134, 100)) B("LeftWall", -12.6, -12, 0, 11, -9.6, 12, C(176, 134, 100)) B("LensWall", -12, 10, 0, 11, 12, 12.6, C(176, 134, 100))
B("PanelB", -12, 10, .5, 3.8, -9, -8.9, C(74, 54, 48), MT.WoodPlanks) B("RailB", -12, 10, 3.8, 4.1, -9, -8.7, WOOD, MT.Wood) B("SkirtB", -12, 10, 0, .5, -9, -8.8, WOOD, MT.Wood) B("Panel", 9.9, 10, .5, 3.8, -8.9, 12, C(74, 54, 48), MT.WoodPlanks) B("Rail", 9.7, 10, 3.8, 4.1, -8.7, 12, WOOD, MT.Wood)
local ov, os = put(S["87385077246106"], -4.6, 0, -6.4, _G.OV or 90, 1.25) ov.Name = "BrickOven"
local set = S["1458975532"]:Clone() local T = Instance.new("Model") T.Name = "Table" T.Parent = K for _, d in set:GetDescendants() do if d:IsA("BasePart") and d.Parent.Name == "Table" then d.Anchored = true d.Parent = T end end set:Destroy()
local tc = T:GetBoundingBox() local top = -1e9 for _, d in T:GetChildren() do top = math.max(top, d.Position.Y) end T.WorldPivot = CF(tc.Position.X, top, tc.Position.Z) local TY = 3.3 T:PivotTo(CF(O + V(.4, TY - .1, 0)))
put(S["12209263235"], .5, TY, .5, 20, .82).Name = "PIE" put(S["5119630531"], 2.4, TY, .9, 40, .8) put(S["2580849802"], -1.5, TY, -.3, 0, .4) put(S["4749580948"], 7.6, 0, -5.6, 80, 1.1) put(S["4749580948"], 7.4, .76, -5.4, 96, 1.05) put(S["4749580948"], 7.7, 1.5, -5.7, 70, 1.0)
do local sh = put(S["130330677724044"], 3.4, 5.6, -8, 19.1, .95) local b = 1e9 for _, d in sh:GetDescendants() do if d:IsA("BasePart") then b = math.min(b, d.Position.Z - d.Size.Z / 2) end end sh:PivotTo(sh:GetPivot() + V(0, 0, O.Z - 8.98 - b)) end
for i, q in { { .2, 1.4, .9 }, { 1.9, -.6, .6 }, { -.6, 1.5, .5 } } do local f = B("Flour", .4 + q[1] - q[3], .4 + q[1] + q[3], TY, TY + .02, q[2] - q[3] * .5, q[2] + q[3] * .5, C(244, 236, 222)) end
light("PointLight", "Fire", -3.4, 2.8, -3.2, 1.3, 22, C(255, 176, 96), true) light("PointLight", "Fire2", -1, 6, -7, .5, 16, C(255, 190, 120), false)
light("SpotLight", "Key", 5, 9, 6, 1.7, 26, C(255, 214, 150), true, 70, V(.6, 3.4, -1)) light("PointLight", "PieGlow", .5, TY + 1.1, .7, .5, 6, C(255, 60, 46), false) light("SpotLight", "Fill", -6, 5, 9, .6, 24, C(255, 214, 170), false, 90, V(0, 4, -2))
grade { amb = C(58, 48, 40), tint = C(255, 236, 196), con = .16, sat = .06, exp = .12 }
-- Mr. Finch bent over the pie, a red thread from his temple into it
local f = stand("Finch", .3, -3.1, 178, "worried") local k = SS.Outfits.Finch:GetScale() f.HumanoidRootPart.CFrame *= A(rad(-20), 0, 0) R.j(f, "RL", -20, 0) R.j(f, "LL", -20, 0) R.reach(f, "RA", O + V(-.9, TY + .3, .2)) R.reach(f, "LA", O + V(1.9, TY + .3, .2)) R.j(f, "NK", 14, 8, 0)
do local a = f.Head.Position + V(-.62 * k, .1, .1) local b = O + V(.4, TY + .55, .5) local c = a + V(-1.3, .9, .9) local last = a for i = 1, 22 do local t = i / 22 local q = a * (1 - t) ^ 2 + c * 2 * t * (1 - t) + b * t * t local n = B("Thread", -.05, .05, -.05, .05, 0, (q - last).Magnitude + .05, C(255, 44, 48), MT.Neon) n.CFrame = CFrame.lookAt((q + last) / 2, q) n.CastShadow = false last = q end end
return "oven " .. tostring(f.Head.Position - O) .. " " .. tostring(os)
