-- BANK, Mr. Finch's memory: one red hue, a white glow out of the vault behind the runner. Store: vault door 8166287648, alarm 3694601834, cash 9507277429 and 1972824715.
open("BANK")
local STEEL, DARK, TILE = C(150, 146, 150), C(70, 66, 72), C(120, 104, 104)
B("Floor", -18, 18, -.5, 0, -9, 22, TILE, MT.Slate) B("Ceiling", -18, 18, 16, 16.4, -9, 22, DARK)
for i = 0, 6 do B("Seam", -18, 18, 0, .02, -6 + i * 4, -5.92 + i * 4, C(60, 50, 52)) end for i = -3, 2 do B("SeamZ", i * 5 + 2.46, i * 5 + 2.54, .005, .03, -9, 22, C(40, 34, 36), MT.Slate) end
-- the vault wall with its opening, steel frame in two steps
B("WallL", -18, -5, 0, 16, -9.6, -8, DARK, MT.DiamondPlate) B("WallR", 5, 18, 0, 16, -9.6, -8, DARK, MT.DiamondPlate) B("WallT", -5, 5, 11.4, 16, -9.6, -8, DARK, MT.DiamondPlate)
B("FrameL", -5.9, -4.7, 0, 11.9, -8, -7.2, STEEL, MT.Metal) B("FrameR", 4.7, 5.9, 0, 11.9, -8, -7.2, STEEL, MT.Metal) B("FrameT", -5.9, 5.9, 11.1, 12.3, -8, -7.1, STEEL, MT.Metal)
for i = 0, 5 do for _, x in { -5.3, 5.3 } do local b = B("Bolt", x - .22, x + .22, 1 + i * 1.9, 1.44 + i * 1.9, -7.25, -6.95, C(196, 190, 190), MT.Metal) end end
B("SideL", -18.6, -18, 0, 16, -9, 22, C(110, 84, 84), MT.Concrete) B("SideR", 18, 18.6, 0, 16, -9, 22, C(110, 84, 84), MT.Concrete) for i = 0, 3 do for _, x in { -17.4, 17.4 } do B("Pillar", x - .9, x + .9, 0, 16, -5 + i * 6, -3.2 + i * 6, C(140, 110, 110), MT.Marble) end end
-- inside the vault: rows of deposit boxes, cash, a white light
B("InBack", -7, 7, 0, 13, -20, -19.5, STEEL, MT.Metal) B("InL", -7.5, -7, 0, 13, -20, -9.6, STEEL, MT.Metal) B("InR", 7, 7.5, 0, 13, -20, -9.6, STEEL, MT.Metal) B("InFloor", -7, 7, -.5, 0, -20, -9, C(180, 176, 176), MT.Metal) B("InTop", -7, 7, 13, 13.4, -20, -9.6, STEEL, MT.Metal)
for r = 0, 5 do for c = -3, 3 do B("Box", c * 1.9 - .88, c * 1.9 + .88, .8 + r * 1.9, 2.5 + r * 1.9, -19.5, -19.3, C(150, 146, 150), MT.Metal) B("Knob", c * 1.9 - .16, c * 1.9 + .16, 1.5 + r * 1.9, 1.8 + r * 1.9, -19.3, -19.1, C(120, 112, 90), MT.Metal) end end
for i, q in { { -4.6, -15, 20 }, { 4.4, -14, -30 }, { -3.2, -17.6, 70 }, { 3.0, -17.4, 10 } } do put(S["9507277429"], q[1], 0, q[2], q[3], 1.3) end
-- the door, swung open to the left
put(S["8166287648"], -9.6, .1, -4.4, _G.DOOR or 60, .74).Name = "VaultDoor"
put(S["3694601834"], 0, 13.2, -7.4, 90, 1.1, true)
-- light
light("PointLight", "White", 0, 7, -14, 2.1, 32, C(255, 236, 226), true) light("SpotLight", "Beam", 0, 9, -17, 1.5, 44, C(255, 226, 216), true, 64, V(0, 3, 14))
light("PointLight", "Alarm", 0, 12.6, -6, 1.6, 30, C(255, 40, 34), true) light("SpotLight", "FaceKey", 4, 7, 17, 2.2, 34, C(255, 176, 156), false, 60, V(0, 3, 2)) light("PointLight", "Rim", -12, 9, 6, .8, 26, C(255, 60, 50), false)
grade { amb = C(74, 22, 24), tint = C(255, 168, 156), con = .2, sat = .06, exp = .12, bloom = { .5, 26, 1.6 } }
-- the runner: sack over one shoulder, mid stride
local w = _G.RUN or "RobBoy" local k = SS.Outfits[w]:GetScale() local r = stand(w, .4, 3.4, 180, w == "RobBoy" and "happy" or "worried") r.HumanoidRootPart.CFrame = CF(O + V(.4, 3 * k + .25, 3.4)) * A(0, rad(172), 0) * A(rad(-14), 0, 0)
R.j(r, "RL", 52, 0) R.j(r, "LL", -46, 0) R.j(r, "LA", -52, 0) R.j(r, "RA", 150, 20) R.j(r, "NK", 10, 0, 0)
do local h = (r["Right Arm"].CFrame * CF(0, -1.05 * k, 0)).Position - O local m = put(S["15866755322"], h.X - .5, h.Y - 1.0, h.Z - 1.1, 20, 2.3 * k, true) m:PivotTo(m:GetPivot() * A(.5, 0, .35)) for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Color = C(255, 255, 240) end end m.Name = "Sack" end
local rnd = Random.new(4) for i = 1, 14 do local n = B("Note", -.45, .45, 0, .03, -.2, .2, C(196, 214, 184)) n.CFrame = CF(O + V(rnd:NextNumber(-5, 5), rnd:NextNumber(.6, 8), rnd:NextNumber(-7, 5))) * A(rnd:NextNumber(-2, 2), rnd:NextNumber(-3, 3), rnd:NextNumber(-2, 2)) end
return "bank " .. tostring(r.Head.Position - O)
