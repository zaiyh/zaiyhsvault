-- GARAGE: where Dad and Uncle Ray keep the secret. Back wall +Z (cameras look +Z from the front), house door on the viewer's left (+X), roll-up door on the right (-X). Floor top y = 0 at O.
local O = CFrame.new(0, 0, 400) local V, CF, C, M, A = Vector3.new, CFrame.new, Color3.fromRGB, Enum.Material, CFrame.Angles
local old = workspace:FindFirstChild("GARAGE") if old then old:Destroy() end local R = Instance.new("Folder") R.Name = "GARAGE" R.Parent = workspace
local function P(n, s, cf, col, mat, sh) local p = Instance.new("Part") p.Name = n p.Size = s p.CFrame = O * cf p.Color = col p.Material = mat or M.SmoothPlastic p.Anchored = true p.CanCollide = false p.TopSurface = 0 p.BottomSurface = 0 if sh then p.Shape = sh end p.Parent = R return p end
local CY = Enum.PartType.Cylinder local function cyl(n, d, h, cf, col, mat) return P(n, V(h, d, d), cf * A(0, 0, math.pi / 2), col, mat, CY) end
local TEAL, TEAL2, DARK, WOOD, WOOD2, STEEL = C(58, 104, 108), C(44, 82, 88), C(30, 44, 50), C(150, 104, 66), C(104, 70, 46), C(120, 128, 132) local rnd = Random.new(4)
-- shell
P("Floor", V(26, 1, 22), CF(0, -.5, 0), C(92, 98, 98), M.Concrete) for x = -1, 1 do P("Joint", V(.06, .02, 22), CF(x * 6.5, .012, 0), C(58, 64, 66)) end
P("Stain", V(.02, 3.2, 2.6), CF(-5, .014, -1) * A(0, 0, math.pi / 2), C(62, 66, 66), nil, CY)
for i = 0, 16 do local x = -12.4 + i * 1.55 local v = rnd:NextNumber(-.05, .05) P("Plank", V(1.5, 11, .4), CF(x, 5.5, 9.2), TEAL:Lerp(v > 0 and C(255, 255, 255) or C(0, 0, 0), math.abs(v))) end P("Gap", V(26, 11, .2), CF(0, 5.5, 9.35), DARK)
P("Skirt", V(26, .7, .3), CF(0, .35, 8.9), TEAL2) for _, x in { 12.9, -12.9 } do P("Side", V(.4, 11, 22), CF(x, 5.5, 0), TEAL2) end P("Front", V(26, 11, .4), CF(0, 5.5, -10.9), TEAL2) P("Ceiling", V(26, .4, 22), CF(0, 11.2, 0), DARK)
for z = -8, 8, 4 do P("Beam", V(26, .7, .5), CF(0, 10.6, z), WOOD2, M.Wood) end
for i = 0, 7 do P("Roll", V(.25, 1.12, 13), CF(-12.6, .6 + i * 1.18, -1), C(134, 142, 142)) end
P("DoorFrame", V(.3, 8, 5), CF(12.65, 4, 3), WOOD2, M.Wood) P("Door", V(.3, 7.5, 4.3), CF(12.5, 3.75, 3), C(196, 172, 132)) P("Knob", V(.35, .35, .35), CF(12.2, 3.6, 1.4), C(214, 170, 70), nil, Enum.PartType.Ball) for _, y in { 2, 5.4 } do P("Panel", V(.1, 2.6, 3), CF(12.32, y, 3), C(178, 152, 112)) end
-- workbench under the chart, with what they were just doing: two mugs, purple fur and thread, notes
P("BenchTop", V(9.5, .35, 2.6), CF(-4.2, 3, 7.5), WOOD, M.Wood) for _, x in { -8.6, .2 } do for _, z in { 6.6, 8.4 } do P("Leg", V(.4, 2.9, .4), CF(x, 1.45, z), WOOD2, M.Wood) end end P("Shelf", V(9, .2, 2.2), CF(-4.2, .9, 7.5), WOOD2, M.Wood)
for i, q in { { -7.6, C(176, 60, 48) }, { -5.4, C(210, 160, 60) }, { -2.4, C(70, 110, 130) } } do P("Box", V(1.7, 1.2, 1.5), CF(q[1], 1.6, 7.5) * A(0, i * .13, 0), q[2]) end
for i, q in { { -1.6, C(230, 200, 70) }, { -.7, C(124, 78, 170) } } do cyl("Mug", .5, .55, CF(q[1], 3.45, 6.9), q[2]) P("Handle", V(.1, .32, .24), CF(q[1] - .3, 3.46, 6.9), q[2]) cyl("Tea", .4, .02, CF(q[1], 3.73, 6.9), C(96, 60, 36)) end
P("FurRoll", V(1.9, .8, .8), CF(-7.4, 3.56, 7.6) * A(0, .2, 0), C(112, 66, 160), M.Fabric, CY) P("FurSheet", V(1.7, .06, 1.5), CF(-5.9, 3.21, 7.1) * A(0, .2, 0), C(120, 72, 170), M.Fabric) cyl("Spool", .42, .5, CF(-5, 3.43, 6.8), C(150, 96, 200)) for _, y in { 3.2, 3.66 } do cyl("SpoolEnd", .5, .07, CF(-5, y, 6.8), WOOD) end
-- pegboard with tool shapes, viewer's right of the chart
P("Peg", V(5.6, 3.6, .15), CF(-8.2, 6.3, 8.9), C(172, 134, 92)) for i, q in { { -10, 1.7, STEEL }, { -9.1, 1.3, C(190, 60, 48) }, { -8.2, 1.9, STEEL }, { -7.2, 1.2, C(220, 170, 60) }, { -6.3, 1.6, STEEL } } do P("Tool", V(.16, q[2], .12), CF(q[1], 6.2, 8.75), WOOD2) P("ToolHead", V(.62, .34, .2), CF(q[1], 6.2 + q[2] / 2, 8.72), q[3]) end
-- the chart: WHO WINS
local ch = P("Chart", V(5.2, 4.1, .12), CF(-1.4, 6.5, 8.86), C(196, 186, 160)) P("ChartEdge", V(5.5, 4.4, .08), CF(-1.4, 6.5, 8.9), WOOD2)
local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = Vector2.new(260, 205) g.LightInfluence = 1 g.Parent = ch
local function T(s, x, y, w, h, col, rot) local t = Instance.new("TextLabel") t.BackgroundTransparency = 1 t.AnchorPoint = Vector2.new(.5, .5) t.Position = UDim2.fromOffset(x / 4, y / 4) t.Size = UDim2.fromOffset(w / 4, h / 4) t.Text = s t.TextScaled = true t.Font = Enum.Font.PermanentMarker t.TextColor3 = col t.Rotation = rot or 0 t.Parent = g end
local function B(x, y, w, h, col, rot) local f = Instance.new("Frame") f.AnchorPoint = Vector2.new(.5, .5) f.Position = UDim2.fromOffset(x / 4, y / 4) f.Size = UDim2.fromOffset(w / 4, h / 4) f.BackgroundColor3 = col f.BorderSizePixel = 0 f.Rotation = rot or 0 f.Parent = g end
T("WHO WINS", 520, 105, 900, 190, C(40, 40, 48), -2) B(520, 500, 8, 560, C(60, 60, 66)) B(520, 210, 900, 8, C(60, 60, 66)) T("BOLT", 270, 290, 400, 130, C(206, 146, 0)) T("MONSTER", 780, 290, 440, 130, C(112, 60, 160)) T("41", 270, 560, 440, 420, C(190, 120, 0), 2) T("0", 780, 560, 440, 420, C(112, 60, 160), -3)
-- viewer's left: shelf unit, paint tins, tyre, a crate for the boy, the skateboard he left
for _, y in { 1, 3.6, 6.2 } do P("Rack", V(5, .2, 2), CF(8.6, y, 7.9), STEEL) end for _, x in { 6.2, 11 } do P("RackLeg", V(.2, 7.2, .2), CF(x, 3.6, 7), STEEL) P("RackLeg", V(.2, 7.2, .2), CF(x, 3.6, 8.8), STEEL) end
for i, q in { { 7, 4.25, C(190, 74, 60) }, { 8.1, 4.25, C(226, 214, 190) }, { 9.4, 4.25, C(86, 124, 96) }, { 7.3, 1.6, C(210, 170, 80) }, { 10.2, 1.6, C(90, 96, 110) } } do cyl("Tin", 1, 1.1, CF(q[1], q[2], 7.8), q[3]) cyl("Lid", 1.06, .1, CF(q[1], q[2] + .58, 7.8), STEEL) end P("Carton", V(2, 1.5, 1.6), CF(9.4, 7.05, 7.9) * A(0, .1, 0), C(186, 146, 98)) P("Carton", V(1.5, 1.1, 1.5), CF(7.2, 6.85, 7.9), C(170, 130, 84))
for i = 0, 1 do P("Tyre", V(.8, 2.6, 2.6), CF(5, .4 + i * .82, 7.8) * A(0, 0, math.pi / 2), C(38, 40, 44), nil, CY) P("Rim", V(.84, 1.3, 1.3), CF(5, .4 + i * .82, 7.8) * A(0, 0, math.pi / 2), C(20, 22, 26), nil, CY) end
local sk = Instance.new("Model") sk.Name = "Skateboard" for _, q in { { V(3, .14, .95), CF(0, .46, 0), C(224, 84, 60) }, { V(.55, .14, .95), CF(1.7, .57, 0) * A(0, 0, .4), C(224, 84, 60) }, { V(.55, .14, .95), CF(-1.7, .57, 0) * A(0, 0, -.4), C(224, 84, 60) } } do P("Board", q[1], CF(6.5, 0, 1) * q[2], q[3]).Parent = sk end for _, x in { -1, 1 } do for _, z in { -.36, .36 } do P("Wheel", V(.2, .38, .38), CF(6.5 + x, .2, 1 + z) * A(0, math.pi / 2, 0), C(240, 230, 200), nil, CY).Parent = sk end end sk.Parent = R
-- the hanging work lamp: the one warm source. The key spot sits in its mouth
local LM = Instance.new("Model") LM.Name = "Lamp" LM.Parent = R local LZ = 4.8 P("Cord", V(.07, 3.2, .07), CF(0, 9.4, LZ), C(24, 26, 30)).Parent = LM for i, d in { .7, 1.3, 1.9, 2.4 } do cyl("Shade", d, .24, CF(0, 7.95 - i * .22, LZ), C(206, 88, 48)).Parent = LM end local bulb = P("Bulb", V(.72, .72, .72), CF(0, 6.86, LZ), C(255, 226, 160), M.Neon, Enum.PartType.Ball) bulb.Parent = LM
LM.WorldPivot = O * CF(0, 11, LZ)
local pl = Instance.new("PointLight") pl.Color = C(255, 196, 120) pl.Brightness = 1.5 pl.Range = 17 pl.Shadows = true pl.Parent = bulb
local function spot(n, from, to, b, r, a, col, sh) local p = P(n, V(.2, .2, .2), CF(), DARK) p.Transparency = 1 p.CFrame = CFrame.lookAt(O * from, O * to) local s = Instance.new("SpotLight") s.Face = Enum.NormalId.Front s.Brightness = b s.Range = r s.Angle = a s.Color = col s.Shadows = sh s.Parent = p return p end
spot("Key", V(3.6, 7.6, -7.5), V(0, 3.4, 1), 2.6, 26, 62, C(255, 222, 182), true) spot("WallWarm", V(-1.4, 10.2, 5.4), V(-1.4, 5.6, 9), .45, 14, 82, C(255, 190, 112), false) spot("Fill", V(-6, 4, -8), V(0, 3, 2), .5, 24, 90, C(120, 190, 210), false)
return #R:GetDescendants()
