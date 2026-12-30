-- The run (R6), timed on Gneef's (lab/reports/gneef-camera.md, "His run"). zaiyh, 2026-12-29, on the pie clip that uses it: "This is nice". The run for every video from now on.
-- needs R.j (joint angles) and R.at (root), as in projects/pie/studio/Rig.luau. How to:   local Run = require(...)(R)   Run(rig, groundCFrame, t, { k = 1, RA = { up, out } })
-- groundCFrame faces the way he goes (-Z). Move it 16 studs a second for a body of scale 1 (16 * scale), so the feet grip. RA / LA keep that arm still for carrying something. Cut before it ends: there is no stop yet.
return function(R) local CF, A, rad = CFrame.new, CFrame.Angles, math.rad
R.RUN, R.CYCLE = 16, .4
function R.run(r, cf, t, q) q = q or {} local k, p = r:GetScale(), q.k or 1 local w = t / R.CYCLE * 2 * math.pi
	local function hold(x) local s = math.sin(x) return math.sign(s) * math.abs(s) ^ .62 end local function leg(x) local s = hold(x) return (s > 0 and 42 * s or 74 * s) * p end
	local a, late = hold(w), hold(w - .5) local fly, land = math.abs(math.sin(w)) ^ 1.4, math.abs(math.cos(w)) ^ 3 local lean = 17 * p
	R.at(r, cf * CF(0, (3 - .10 * land * p + .02 * fly * p) * k, 0) * A(0, rad(-9 * a * p), 0) * A(rad(-lean), 0, rad(3 * a * p)))
	R.j(r, "RL", leg(w) + lean * .55, 0) R.j(r, "LL", leg(w + math.pi) + lean * .55, 0) if q.RA then R.j(r, "RA", q.RA[1] + 5 * land, q.RA[2]) else R.j(r, "RA", -78 * late * p + 8, 6) end if q.LA then R.j(r, "LA", q.LA[1] + 5 * land, q.LA[2]) else R.j(r, "LA", 78 * late * p + 8, 6) end
	R.j(r, "NK", lean * .75 - 4 * land, 9 * a * p, -2 * a * p) return a, land end
return R.run end
