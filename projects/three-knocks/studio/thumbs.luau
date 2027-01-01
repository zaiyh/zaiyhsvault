-- THUMBNAILS, posed for a phone-sized picture (thumbs.py). No words, one clear feeling, the crown or the door in it. Never part of the film.
local function wetT(k) local m = SS.Store.WETCROWN.F45 local p = m:Clone() p.Name = "Crown" p.Size = m.Size * (k or 1) p.CFrame = AWAY p.Parent = Pr return function(cf) p.CFrame = cf * A(rad(-36), 0, 0) end end
-- tA: he holds the ruined crown, terrified; behind his shoulder the open door, the storm, and her smile
function S.tA() local f = begin("HOME") away(f, "HallLight") dusk(f, .55) local d, rn = door(f), rain(V(-4, 0, -7), V(4, 9, -1.2), 120) local h, c, k = who("Brother", "dread"), who("Copy", "toowide"), wetT(.95)
	lamp("SpotLight", V(-2.6, 5.2, 9.4), V(-.45, 3.9, 4), 1.05, 14, PEACH, 46, true) lamp("SpotLight", V(2.4, 3, 9), V(-.3, 2.8, 4.4), .35, 12, C(255, 214, 180), 44) lamp("SpotLight", V(2.2, 5.4, -3), V(-.6, 4.2, 3.6), 2.4, 12, C(130, 170, 255), 60) lamp("SpotLight", V(2.6, 3.6, 4.2), V(1.0, 3.3, 1.5), 1.1, 7, C(214, 226, 255), 50)
	return function(t) d(100) rn(.3) at(h, -.72, 3.7, 208, 4) arms(h, 62, -10) head(h, 13, -10, 4) local p = o + V(-.5, 2.5, 4.95) R.reach(h, "RA", p + V(.42, -.02, -.1)) R.reach(h, "LA", p + V(-.42, -.02, -.1)) k(CF(p) * A(rad(22), rad(24), 0)) at(c, 1.06, 1.75, 176) arms(c, 4, 3) head(c, 16, 0, -14)
		shot("tA", t, { c0 = V(-.06, 3.18, 4), a0 = 0, v0 = 1.26, p0 = -19, fov = 40 }) end end
-- tB: the thing at the door, her fist up to knock, the crown in her other hand
function S.tB() local f = begin("HOME") away(f, "HallLight") dusk(f, .6) local d, rn = door(f), rain(V(-4, 0, -7), V(4, 9, -1.4), 140) local c, k = who("Copy", "toowide"), wetT(.9)
	lamp("SpotLight", V(-2.4, 4.6, 5.6), V(0, 3.1, .7), 1.15, 12, PEACH, 44, true) lamp("SpotLight", V(2.6, 4.6, -3), V(0, 3.4, .6), 2.6, 11, C(130, 170, 255), 60) lamp("SpotLight", V(1.6, 1.4, 5), V(0, 2.4, 1), .3, 9, C(190, 206, 255), 50)
	return function(t) d(100) rn(.3) at(c, 0, .7, 180, 4) head(c, 2, 0, -12) R.reach(c, "RA", o + V(-.88, 3.42, 2.0)) local p = o + V(.62, 2.1, 1.9) R.reach(c, "LA", p + V(.1, -.05, -.2)) k(CF(p) * A(rad(20), rad(-20), rad(-8)))
		shot("tB", t, { c0 = V(-.1, 2.98, .9), a0 = 0, v0 = 1.66, p0 = 5, fov = 40 }) end end
-- tC: her smile in the mail slot, the last picture of the film, close and bright
function S.tC() local f = begin("HOME") away(f, "HallLight") dusk(f, .8) local d, c = door(f), who("Copy", "toowide") part("Glow", V(5, 5, .1), CF(o + V(0, 3.4, -4)), C(16, 28, 70), MT.Plaster)
	lamp("SpotLight", V(0, 3.3, 3.4), V(0, 2.9, -.8), 1.25, 8, C(190, 212, 255), 24) lamp("SpotLight", V(-2.8, 5, 4.4), V(0, 3, 0), .8, 10, PEACH, 50)
	return function(t) d(0, 0, 84) at(c, 0, -.95, 180, 8, 0, -.25) head(c, 0, 0, 0) shot("tC", t, { c0 = V(0, 2.85, 0), a0 = 0, v0 = 1.72, p0 = 0, fov = 34 }) end end
