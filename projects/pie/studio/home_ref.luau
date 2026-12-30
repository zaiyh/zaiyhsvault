-- HOME: a copy of the approved kitchen with its lens side built: mint fridge, hall doorway, stairs, garden door with a dog flap, window. Night and morning shots use it (middle.luau sets the light), so SET_KITCHEN is never touched. x right, z toward the lens wall at 14.
local SS, V, CF, A, C, rad, MT = game.ServerStorage, Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB, math.rad, Enum.Material
local src = workspace:FindFirstChild("SET_KITCHEN") or SS.Worlds.SET_KITCHEN for _, p in { workspace, SS.Worlds } do local x = p:FindFirstChild("SET_HOME") if x then x:Destroy() end end
local K = src:Clone() K.Name = "SET_HOME" local O = V(0, 0, 5000) for _, d in K:GetDescendants() do if d:IsA("BasePart") then d.CFrame += V(0, 0, 2000) end end K.LensWall:Destroy() K.Parent = SS.Worlds
local function B(n, x0, x1, y0, y1, z0, z1, col, mat) local p = Instance.new("Part") p.Name = n p.Anchored = true p.Size = V(x1 - x0, y1 - y0, z1 - z0) p.CFrame = CF(O + V((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) p.Color = col p.Material = mat or MT.SmoothPlastic p.TopSurface = 0 p.BottomSurface = 0 p.Parent = K return p end
local CREAM, TEAL, WOOD, FLOOR, WHITE = C(236, 206, 158), C(46, 92, 84), C(112, 62, 40), C(176, 104, 66), C(250, 232, 198)
-- the wall with its holes
for i, q in { { 1.2, 8 }, { -4, -2.2 }, { -24, -9 } } do B("LW" .. i, q[1], q[2], 0, 11.6, 14, 14.6, CREAM) B("LWp" .. i, q[1], q[2], .6, 4.4, 13.9, 14, TEAL, MT.WoodPlanks) B("LWr" .. i, q[1], q[2], 4.4, 4.75, 13.7, 14, WOOD, MT.Wood) B("LWs" .. i, q[1], q[2], 0, .6, 13.75, 14, WOOD, MT.Wood) end
B("LWh1", -2.2, 1.2, 8, 11.6, 14, 14.6, CREAM) B("LWh2", -9, -4, 9.6, 11.6, 14, 14.6, CREAM) B("LWc", -24, 7.6, 11.1, 11.59, 13.6, 14, WHITE)
for _, q in { { -2.2, 1.2, 8 }, { -9, -4, 9.6 } } do B("JL", q[1] - .4, q[1] + .06, 0, q[3] + .4, 13.6, 14.7, WOOD, MT.Wood) B("JR", q[2] - .06, q[2] + .4, 0, q[3] + .4, 13.6, 14.7, WOOD, MT.Wood) B("JT", q[1] + .06, q[2] - .06, q[3] - .06, q[3] + .39, 13.62, 14.68, WOOD, MT.Wood) end
-- hall
B("HallF", -3, 2, -.5, 0, 14.6, 22, FLOOR, MT.WoodPlanks) B("HallL", -3.4, -3, 0, 9, 14.6, 22, CREAM) B("HallR", 2, 2.4, 0, 9, 14.6, 22, CREAM) B("HallB", -3, 2, 0, 9, 22, 22.4, CREAM) B("HallC", -3.4, 2.4, 9, 9.4, 14.6, 22.4, CREAM) B("HallD", -1.7, .7, 0, 7, 21.8, 22, C(150, 92, 58), MT.Wood)
-- stairs, straight up away from the kitchen, a window on the landing behind whoever comes down
for i = 0, 8 do B("Tread", -9, -4, .75 * i + .6, .75 * i + .75, 12.4 + i, 13.6 + i, C(188, 116, 74), MT.WoodPlanks) B("Riser", -9, -4, .75 * i, .75 * i + .6, 12.5 + i, 13.5 + i, WHITE) end B("Land", -9, -4, 6.4, 6.75, 21.4, 26, C(188, 116, 74), MT.WoodPlanks)
B("SwL", -9.4, -9, 0, 17, 14.6, 26, CREAM) B("SwR", -4, -3.6, 0, 17, 14.6, 26, CREAM) B("SwB", -9, -4, 0, 17, 26, 26.4, CREAM) B("SwC", -9.4, -3.6, 17, 17.4, 14, 26.4, CREAM) B("SwF", -9.4, -3.6, 11.6, 17, 14.1, 14.6, CREAM)
B("SwWin", -8, -5, 9, 14, 25.8, 26, C(255, 240, 200), MT.Neon) B("SwWv", -6.6, -6.4, 9, 14, 25.6, 25.8, WHITE) B("SwWh", -8, -5, 11.4, 11.6, 25.6, 25.8, WHITE) for i = 0, 8 do B("Baluster", -4.45, -4.25, .75 * i + .75, .75 * i + 3.3, 12.9 + i, 13.1 + i, WHITE, MT.Wood) end B("Newel", -4.65, -4.05, 0, 4.3, 12.0, 12.6, WOOD, MT.Wood)
local rail = B("HandRail", 0, .4, 0, .3, 0, 11.3, WOOD, MT.Wood) rail.CFrame = CFrame.lookAt(O + V(-4.35, 3.95, 12.4), O + V(-4.35, 10.7, 21.4)) * CF(0, 0, -5.62)
-- garden door with the dog flap, a window, a mat
B("GDoor", -14.6, -11.4, 0, 7.6, 13.75, 14, C(58, 98, 84), MT.WoodPlanks) B("GJ1", -15, -14.6, 0, 8, 13.6, 14, WOOD, MT.Wood) B("GJ2", -11.4, -11, 0, 8, 13.6, 14, WOOD, MT.Wood) B("GJ3", -15, -11, 7.6, 8, 13.6, 14, WOOD, MT.Wood) B("GPane", -14, -12, 4.7, 6.9, 13.7, 13.76, C(255, 238, 190), MT.Neon) B("GPv", -13.08, -12.92, 4.7, 6.9, 13.62, 13.72, WHITE) B("GKnob", -11.9, -11.65, 3.7, 3.95, 13.5, 13.75, C(220, 180, 90), MT.Metal)
B("FlapRim", -13.9, -12.1, .2, 2.2, 13.66, 13.76, WOOD, MT.Wood) B("DogFlap", -13.7, -12.3, .35, 2.05, 13.6, 13.68, C(48, 44, 44), MT.Fabric) B("Mat", -14.8, -11.2, 0, .08, 10.9, 13.3, C(120, 96, 70), MT.Fabric)
B("MWin", -20.4, -17, 3.9, 8.4, 13.8, 14, C(255, 238, 190), MT.Neon) B("MWv", -18.8, -18.6, 3.9, 8.4, 13.7, 13.8, WHITE) B("MWh", -20.4, -17, 6.05, 6.25, 13.7, 13.8, WHITE) B("MWs", -20.8, -16.6, 3.5, 3.9, 13.3, 14, WHITE)
-- the fridge
local fr = SS.PieKit.mint_fridge:Clone() fr.WorldPivot = CF() fr:ScaleTo(.8) fr.Name = "Fridge" fr.Parent = K fr:PivotTo(CF(O + V(5.0, 0, 12.4)) * A(0, math.pi, 0)) for _, d in fr:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true end end
local s = "" for _, d in fr:GetChildren() do if d:IsA("BasePart") then local p = d.Position - O s ..= string.format("%s %.1f,%.1f,%.1f | ", d.Name, p.X, p.Y, p.Z) end end return s
