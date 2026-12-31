-- THE SEA (s12, s63): a joke that comes back as proof. The lens is out on the water looking at the beach, so Wren is small behind him, on the sand, where a parent would stand. A row of beach huts, nothing else.
open("SEA") local rnd = Random.new(4) local W = require(SS.Wear:Clone()) local TEAL, DEEP, FOAM, SAND = C(56, 178, 186), C(28, 128, 152), C(240, 252, 252), C(240, 214, 164)
B("Deep", -300, 300, -6, -1.2, -27, 120, DEEP) B("Sea", -300, 300, -1.2, -.62, -27, 120, TEAL:Lerp(DEEP, .5))
-- waves, foam and the churned patch: one painted sheet (library/props/sea_top, scripts/blender/props/scaredy_bits.py); the shots let it drift
sculpt("sea_top", CF(0, .02, 0))
-- beach, wet edge, a row of huts and the dunes
B("Wet", -299.9, 299.9, -.96, .12, -31, -26, C(206, 176, 128), MT.Sand) B("Beach", -300, 300, -1, .3, -80, -30, SAND, MT.Sand) for x = -70, 70, 7 do local f = B("Wash", x, x + 7.4, .1, .24, -27.6 + math.sin(x) * .7, -26.4 + math.sin(x) * .7, FOAM) f.CastShadow = false end
for i, c in { C(246, 196, 84), C(120, 196, 170), C(244, 160, 140), C(130, 170, 220), C(246, 214, 130), C(150, 206, 150), C(240, 176, 190) } do local x = -28 + i * 7 local function s(a, b) for k = 0, 5 do B("Board", x - 2.2 + k * .74, x - 2.2 + (k + 1) * .74, .3, 5.4, a, b, k % 2 == 0 and c or C(250, 246, 236)) end end s(-50, -46) B("HutDoor", x - .8, x + .8, .3, 4, -46, -45.88, c:Lerp(C(40, 50, 60), .35)) for _, e in { -1, 1 } do local r = B("HutRoof", -1.75, 1.75, 0, .22, -2.4, 2.4, C(250, 246, 236)) r.CFrame = CF(O + V(x + e * 1.15, 6.15, -48)) * A(0, 0, rad(-e * 32)) end end
for i = -4, 4 do local d = B("Dune", 0, 60, 0, 26, 0, 30, i % 2 == 0 and C(150, 180, 100) or C(170, 190, 112)) d.Shape = Enum.PartType.Ball d.Size = V(40, 40, 40) d.CFrame = CF(O + V(i * 26, -13 + (i % 3) * 2, -84)) end
--SKY--
--ACT--
return "sea " .. #K:GetDescendants()
