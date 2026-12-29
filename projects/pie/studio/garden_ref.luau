-- GARDEN behind the boy's house, gold spring afternoon. SCENE "step" = s20/s21 (boy and Dad on the back step, car near), "dog" = s19. Store: house 3100582930, car 4128316898, puppy 3934994111, bush, oak, fence.
open("GARDEN")
B("Ground", -160, 160, -1, 0, -160, 90, C(112, 142, 66), MT.Grass) B("Path", -2.4, 2.4, -.9, .05, -7, 14, C(190, 160, 122), MT.Cobblestone)
-- the back wall of the house with door, dog door and steps
local WALL, WOOD = C(222, 194, 148), C(104, 62, 42)
B("Wall", -15, 15, 0, 12, -12, -9.5, WALL, MT.Brick) B("Base", -15.1, 15.1, 0, 1.2, -9.6, -9.2, C(130, 116, 104), MT.Slate) for i = 0, 5 do B("Roof", -16, 16, 11.8 + i * .7, 12.6 + i * .7, -13 - i * 1.3, -8 - i * 1.3, C(112, 66, 54), MT.WoodPlanks) end
B("Door", -1.7, 1.7, 1, 8, -9.5, -9.3, C(58, 98, 84), MT.WoodPlanks) B("JambL", -2.1, -1.7, 1, 8.4, -9.5, -9.1, WOOD, MT.Wood) B("JambR", 1.7, 2.1, 1, 8.4, -9.5, -9.1, WOOD, MT.Wood) B("Lintel", -2.1, 2.1, 8, 8.5, -9.5, -9, WOOD, MT.Wood) B("DogDoor", -.8, .8, 1.1, 2.8, -9.3, -9.2, WOOD, MT.Wood) B("DogFlap", -.62, .62, 1.2, 2.65, -9.2, -9.14, C(48, 44, 44), MT.Fabric) B("Knob", 1.1, 1.35, 4.4, 4.65, -9.3, -9.05, C(220, 180, 90), MT.Metal)
B("Step1", -3.4, 3.4, 0, 1, -9.5, -7.6, C(168, 156, 140), MT.Concrete) B("Step2", -4, 4, 0, .5, -7.6, -6.2, C(176, 164, 148), MT.Concrete)
for _, x in { -8, 8 } do B("Win", x - 1.6, x + 1.6, 3.6, 7.4, -9.5, -9.4, C(255, 224, 150), MT.Neon) B("WinV", x - .1, x + .1, 3.6, 7.4, -9.4, -9.25, WOOD, MT.Wood) B("WinH", x - 1.6, x + 1.6, 5.4, 5.6, -9.4, -9.25, WOOD, MT.Wood) B("WinS", x - 1.9, x + 1.9, 3.2, 3.6, -9.5, -8.9, WOOD, MT.Wood) B("WinT", x - 1.9, x + 1.9, 7.4, 7.7, -9.5, -9.1, WOOD, MT.Wood) end
for i, q in { { -6, -7.6 }, { 6.4, -7.4 }, { 12, -7 }, { -12, -7 } } do put(S["8174229353"], q[1], -.1, q[2], i * 70, .5) end
for i, q in { { -34, -30, 1.3 }, { 34, -34, 1.4 }, { 30, 24, 1.1 }, { 52, -6, 1.2 } } do put(S["15799943463"], q[1], -.2, q[2], i * 77, q[3]) end for z = -8, 20, 2.9 do for _, x in { -18, 18 } do put(S["314111996"], x, 0, z, 90, 1.1) end end
local car = put(S["4128316898"], -11, 0, 2.4, _G.CARY or 65, .92) car.Name = "Car"
if _G.SCENE == "dog" then
	local b = stand("Boy", -1.8, -1, 250, "happy") R.j(b, "RA", 150, 10) R.j(b, "NK", -8, 10, 0) local d = put(S["3934994111"], 1.9, 2.6, -.4, _G.DOGY or 0, .85, true) d.Name = "Biscuit" d:PivotTo(d:GetPivot() * A(rad(-24), 0, 0))
	put(S["12209263235"], -.1, 4.7, -.6, 0, .16, true).Name = "Crust"
else
	local b = who("Boy", -1.2, 1 + 1.5 * .84 - .1, -7.9, 176, "sad") for _, q in { "RL", "LL" } do R.j(b, q, 82, 4) end R.j(b, "RA", 34, 0) R.j(b, "LA", 34, 0) R.j(b, "NK", 10, 6, 0)
	local d = who("Dad", 1.75, 1 + 1.5 * 1.1, -8.3, 180, "sad") for _, q in { "RL", "LL" } do R.j(d, q, 78, 4) end R.reach(d, "RA", b.Torso.Position + V(.75, .55, -.25)) R.j(d, "LA", 30, 0) R.j(d, "NK", 0, -38, 0)
end
grade { clock = _G.CLK or 14.6, lat = _G.LAT or 44, sun = 2.7, sunc = C(255, 200, 116), amb = C(108, 92, 78), out = C(130, 112, 94), env = .3, tint = C(255, 232, 186), con = .14, sat = .08, exp = .08, bloom = { .45, 24, 1.6 } }
return "garden sun " .. tostring(game.Lighting:GetSunDirection())
