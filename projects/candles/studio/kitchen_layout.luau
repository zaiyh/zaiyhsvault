-- Candles kitchen, plain blocks (stage 4 step 2). x east, y north, z up; lenses stand south (-y) of the worktop. Door in the south wall, in line with the box.
local r = G("LAYOUT_KITCHEN", workspace)
local W, F, T, O = C(176, 176, 172), C(120, 118, 114), C(150, 150, 146), C(205, 205, 200)
B(r, "floor", 0, 0.5, -0.5, 24, 23, 0.5, F); B(r, "ceiling", 0, 0.5, 11, 24, 23, 0.5, W)
B(r, "back wall", 0, 12, 0, 24, 0.6, 11, W); B(r, "west wall", -12, 0.5, 0, 0.6, 23, 11, W)
B(r, "east wall", 12, -5.5, 0, 0.6, 11, 11, W); B(r, "east wall", 12, 9.5, 0, 0.6, 5, 11, W); B(r, "sill", 12, 3.5, 0, 0.6, 7, 3.6, W); B(r, "window head", 12, 3.5, 9, 0.6, 7, 2, W)
B(r, "south wall", -7.4, -11, 0, 9.2, 0.6, 11, W); B(r, "south wall", 7.4, -11, 0, 9.2, 0.6, 11, W); B(r, "door head", 0, -11, 7.6, 5.6, 0.6, 3.4, W)
B(r, "worktop", 0, 0, 0, 5.2, 3.2, 2, O); B(r, "box", 0, 0, 2, 3, 3, 1.5, C(238, 238, 234)); B(r, "step", 0, 2.75, 0, 2.6, 1.8, 1.2, T)
B(r, "small table", -7.2, 4.4, 0, 3.6, 3.2, 2, O); B(r, "counter", 2.5, 10.6, 0, 15, 2.2, 3, O); B(r, "cooker", -7.6, 10.5, 0, 3.4, 2.4, 3.1, T); B(r, "dresser", -10.9, -3, 0, 1.6, 6, 8, T); B(r, "chair", 3.6, -1.4, 0, 1.5, 1.5, 1.8, T)
local f = G("figure", r); local k = 0.75   -- the boy, three quarters of an R6 body, on the step
local function b(n, x, z, sx, sy, sz, c) B(f, n, x * k, 2.75, 1.2 + z * k, sx * k, sy * k, sz * k, c) end
b("legs", 0, 0, 2, 1, 2, C(110, 100, 96)); b("torso", 0, 2, 2, 1, 2, C(224, 214, 196)); b("arm", -1.5, 2, 1, 1, 2, C(224, 214, 196)); b("arm", 1.5, 2, 1, 1, 2, C(224, 214, 196)); b("head", 0, 4, 1.2, 1.2, 1.2, C(240, 200, 168))
return "kitchen layout " .. #r:GetDescendants()
