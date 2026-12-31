local W = require(SS.Wear:Clone()) for i = 0, 3 do local b = stand("Brother", -3.6 + i * 2.4, 6 - i * 3, 180, "strain") local t = i * .11 R.run(b, CF(O + V(-3.6 + i * 2.4, 3 * .8, 6 - i * 3)) * A(0, rad(180), 0), t, {}) W.cape(b)(t, { lift = .8, flap = 12 }) end
local w = stand("Wren", 5.3, 2, 200, "worried") W.mittens(w, 1) W.cape(w)(0, {}) local h = stand("Brother", 5.4, 9, 150, "smug") W.cape(h)(0, {})
light("SpotLight", "Fill", 1.5, 7, 20, 1.2, 26, C(210, 220, 255), false, 80, V(0, 3, 3))
