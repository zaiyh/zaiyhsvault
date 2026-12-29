-- LANE outside the boy's house: a queue with pies on a sunny street. Store: village house 3100582930, oak 15799943463, bush 8174229353, fence 314111996, lamp 11146095708.
open("LANE")
local GRASS, PATH = C(104, 140, 70), C(196, 164, 122)
B("Ground", -160, 160, -1, 0, -160, 90, GRASS, MT.Grass) B("Road", -7, 7, -.9, .06, -14, 90, PATH, MT.Cobblestone) B("KerbL", -7.6, -7, -.5, .35, -14, 90, C(170, 160, 146), MT.Concrete) B("KerbR", 7, 7.6, -.5, .35, -14, 90, C(170, 160, 146), MT.Concrete)
local h, hs = put(S["3100582930"], 0, 0, -36, _G.HY or 0, .9) h.Name = "House"
for i, q in { { -44, -20, 90 }, { 44, -16, -90 }, { -44, 30, 90 }, { 44, 34, -90 } } do put(S["3100582930"], q[1], 0, q[2], (_G.HY or 0) + q[3], .85) end
for i, q in { { -34, 60, 1.05 }, { 36, 66, 1.1 }, { -60, -60, 1.6 }, { 55, -70, 1.6 }, { 74, 10, 1.4 }, { -74, 20, 1.4 } } do put(S["15799943463"], q[1], -.2, q[2], i * 67, q[3]) end
for i, q in { { -10, -14 }, { 10.4, -14 }, { -11, 8 }, { 11.5, 16 }, { -11.6, 34 } } do put(S["8174229353"], q[1], -.2, q[2], i * 80, .62) end
for z = -8, 44, 2.9 do for _, x in { -9.2, 9.2 } do if math.abs(z - 8) > 3 and math.abs(z - 17) > 2.6 then put(S["314111996"], x, 0, z, 90, 1) end end end
do local l = put(S["11146095708"], -8.4, 0, 22, 0, .62) for _, d in l:GetDescendants() do if d:IsA("Beam") or d:IsA("BasePart") and d.Material == MT.Neon then d:Destroy() end end end
-- the queue, each with a pie held in both arms
do local b = stand("Boy", .2, -10.6, 184, "worried") R.j(b, "RA", 60, 0) R.j(b, "LA", 60, 0) end
for i, n in { "Finch", "T1", "T4", "Bell", "T2", "T3", "T5", "T1", "T4" } do local z, x = -9 + i * 4.3, (i % 2 == 0) and .9 or -.7 local r = stand(n, x, z, (i % 3 - 1) * 12, i % 2 == 0 and "worried" or "sad") local k = SS.Outfits[n]:GetScale() R.j(r, "RA", 78, -8) R.j(r, "LA", 78, -8) R.j(r, "NK", 4, (i % 3 - 1) * 16, 0) put(S["12209263235"], x, 2.75 * k, z - 1.75 * k, i * 40, .52) end
light("PointLight", "Door", 0, 6, -18, .8, 18, C(255, 214, 150), false)
grade { clock = _G.CLK or 11, lat = _G.LAT or -20, sun = 2.7, sunc = C(255, 206, 130), amb = C(112, 98, 86), out = C(136, 122, 108), env = .3, tint = C(255, 236, 196), con = .14, sat = .08, exp = .06, bloom = { .4, 24, 1.6 } }
return "lane house " .. tostring(hs)
