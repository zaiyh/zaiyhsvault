-- Thumbnail pictures only, never in the film. Loaded by thumbs.py behind lake.luau's helpers as its own module.
O.frames = { tA = 1, tB = 1, tC = 1 }
local WARM, RIM = C(255, 226, 200), C(150, 176, 255)
-- A: the street, Dad crying with his mouth open, the 3 beside his face
function S.tA() begin("STREET") local d = who("Dad", "weepcry") dad3(d, .3) lamp("SpotLight", V(-1.5, 6.4, 7), V(.4, 5, 0), .95, 18, WARM, 60, true) lamp("SpotLight", V(4, 8, -6), V(0, 4.8, 0), 2, 14, RIM, 60) lamp("PointLight", V(1.5, 3.4, 4.5), nil, .2, 9, WARM) local sn = snow(80, 0, 7, -24, -2)
	return function(t) sn(t + 2) at(d, 0, 3.24, 0, 180, 0) R.j(d, "LA", 146, 3) R.j(d, "RA", 4, 5) R.j(d, "NK", -2, 10, 5) cam(V(1.2, 5.0, 5.7), V(.68, 5.0, -1), 56, 0) end end
-- B: on the broken ice, Dad shouting with tears, reaching at the lens with the 3
function S.tB() lake(true) local d = who("Dad", "weepyell") dad3(d, .5) lamp("SpotLight", V(-4.5, 5.5, 4), V(.3, 1.8, -2.4), 1.0, 14, WARM, 44, true) lamp("SpotLight", V(-7, 6, -9), V(0, 1.6, -3), 1.6, 14, RIM, 40) local sn = snow(60, 0, 6, -14, -1)
	return function(t) sn(t + 2) R.at(d, CF(o + V(0, .75, -3.4)) * A(0, pi, 0) * A(-rad(80), 0, 0)) R.j(d, "LA", 222, -6) R.j(d, "RA", 128, 34) R.j(d, "NK", 80, 6, 5) cam(V(-.9, 2.0, 4.0), V(.5, 1.95, -2.2), 50, 0) end end
-- C: Dad and his boy, both crying, the 3 between them
function S.tC() begin("STREET") local d, a = who("Dad", "weep"), who("Alfie", "weepcry") dad3(d, .3) lamp("SpotLight", V(-1.5, 6.4, 7), V(.4, 4.4, 0), .95, 18, WARM, 64, true) lamp("SpotLight", V(4, 8, -6), V(0, 4.4, 0), 2, 14, RIM, 60) lamp("PointLight", V(.8, 3, 5), nil, .2, 9, WARM) local sn = snow(80, 0, 7, -24, -2) local k = a:GetScale()
	return function(t) sn(t + 2) at(d, .1, 3.24, 0, 180, 0) R.j(d, "LA", 146, 3) R.j(d, "RA", 4, 5) R.j(d, "NK", -8, 10, 4) at(a, -.35, 3 * k, 1.9, 184, 0) R.j(a, "NK", 4, 8, -4) R.j(a, "RA", 4, 4) R.j(a, "LA", 4, 4) cam(V(.9, 5.0, 7.6), V(.52, 4.45, 0), 51, 0) end end
