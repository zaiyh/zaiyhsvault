-- THE ZOO ROCK (s13, s64): late gold sun on a warm ledge, iron bars behind, Wren behind the bars where a parent would stand.
open("ZOO") local rnd = Random.new(6) local W = require(SS.Wear:Clone())
B("Pen", -60, 60, -1, 0, -9, 60, C(222, 180, 122), MT.Sand) B("Path", -60, 60, -1, .1, -20, -9, C(206, 198, 184), MT.Concrete) B("Lawn", -90, 90, -1, 0, -90, -20, C(112, 158, 78), MT.Grass) sculpt("zoo_rock", CF(0, -1.2, 0), 1.15) sculpt("zoo_bits", CF(0, 0, 0))
B("Kerb", -60, 60, 0, .9, -9.4, -8.6, C(176, 166, 150), MT.Concrete) for x = -20, 20, 1.15 do local b = B("Bar", 0, .2, 0, 6.2, 0, .2, C(48, 62, 60), MT.Metal) b.Shape = Enum.PartType.Cylinder b.Size = V(6.2, .2, .2) b.CFrame = CF(O + V(x, 4, -9)) * A(0, 0, rad(90)) end for _, y in { 1.5, 6.7 } do B("RailZ", -20.4, 20.4, y, y + .22, -9.13, -8.87, C(48, 62, 60), MT.Metal) end
for i = 0, 6 do put(SS.Kit.real_bush, -21 + i * 7, -.1, -23 - (i % 2) * 2, i * 67) end for i = 0, 5 do put(SS.Kit.real_oak_far, -30 + i * 12, -.2, -42 - (i % 2) * 7, i * 73) end
--SKY--
grade({ clock = 16.6, lat = 30, sun = 2.5, sunc = C(60, 32, 6), amb = C(92, 84, 88), out = C(112, 100, 98), env = .3, tint = C(255, 247, 234), con = .13, sat = .08, exp = .04, bloom = { .3, 24, 1.9 } })
--ACT--
return "zoo " .. #K:GetDescendants()
