-- frame 0: Mr. Pell stuck mid-swat in his sunny garden, frost blue, the wasp still on his nose, one foot off the ground
local W = require(SS.Wear:Clone()) local p = stand("Pell", -23, 20.6, 180, "shock") local u = p:GetScale() W.belly(p, 1.45, 1.1)
p.HumanoidRootPart.CFrame = CF(O + V(-23, 3 * u + .02, 20.6)) * A(0, rad(168), 0) * A(rad(4), 0, rad(-5))
R.j(p, "RA", 168, 16) R.j(p, "LA", 30, 52) R.j(p, "RL", -8, 4) R.j(p, "LL", 26, 6) R.j(p, "NK", 15, -4, 4) R.ground(p, 0, K, .1) task.wait()
W.frost(p, 1)
local w = W.wasp(.62) w.Parent = K w:PivotTo(p.Head.CFrame * CF(0, .06, -.80 * u) * A(rad(-62), rad(180), 0) * CF(0, .1, 0))
do local c = p["Left Arm"].CFrame * CF(0, -1.0 * u, 0) local x, y, z = c.X - O.X, .1, c.Z - O.Z + 1.2 local can = B("Can", 0, 1.3, 0, 1.15, 0, 1.15, C(86, 150, 150), MT.Metal) can.Shape = Enum.PartType.Cylinder can.CFrame = CF(O + V(x, .72, z)) * A(0, rad(30), 0) local sp = B("Spout", 0, 1.3, 0, .22, 0, .22, C(70, 128, 128), MT.Metal) sp.CFrame = can.CFrame * CF(1.0, .1, 0) * A(0, 0, rad(28)) local r = B("Rose", 0, .16, 0, .5, 0, .5, C(200, 170, 90), MT.Metal) r.Shape = Enum.PartType.Cylinder r.CFrame = sp.CFrame * CF(.68, 0, 0) local pud = B("Puddle", x + .8, x + 3.2, .1, .13, z - 1.6, z + .4, C(96, 128, 140), MT.Glass) pud.Transparency = .3 end
light("SpotLight", "Fill", -20, 6, 31, .9, 20, C(255, 246, 232), false, 70, V(-23, 4, 20.6))
