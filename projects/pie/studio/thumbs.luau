-- Thumbnail pictures only, never in the film. Put in front of middle.luau's build by thumbs.py as its own module.
O.frames = { tA = 1, tB = 1, tC = 1 }
-- a scared open mouth: wide, mostly dark, tongue low (a round red one reads as a clown's nose)
local function gape(g) local function b(w, h, y, col, z) local f = Instance.new("Frame") f.AnchorPoint = Vector2.new(.5, .5) f.Position = UDim2.fromOffset(250, 250 + y) f.Size = UDim2.fromOffset(w, h) f.BackgroundColor3 = col f.BorderSizePixel = 0 f.ZIndex = z f.Parent = g local k = Instance.new("UICorner") k.CornerRadius = UDim.new(0, h * .46) k.Parent = f end b(176, 112, 34, C(58, 30, 22), 1) b(112, 38, 62, C(206, 26, 30), 2) end
F.SETS.thumb = { F.SETS.wide[1], gape } F.SETS.thumb2 = { F.SETS.wide[1], F.SETS.scared[2] }
local COOL, WARM = C(150, 180, 255), C(255, 232, 210)
local function face(b, n) F.add(b, { low = .05 }) F.set(b, n) end   -- new faces need new plates
local function lift(b) for _, a in b:GetChildren() do if a:IsA("Accessory") then for _, w in a:GetDescendants() do if w:IsA("Weld") and w.Part1 == b.Head then w.C1 = CF(0, .34, .24) * w.C1 end end end end end   -- fringe up and back, so both eyes show
local function rim() lamp(V(4, 8, -7), V(-.5, 4.9, -3), 2.2, 16, COOL, 60) end
-- A: his face, the bitten slice in his hand
function S.tA() home("night") local b = who("Boy", "wide") face(b, "thumb") lift(b) local sl = slice(b, 1) shade(lamp(V(-3, 6.0, 3), V(-.4, 4.6, -3), 1.3, 20, WARM, 60)) lamp(V(1.5, 4.8, 2.5), V(.7, 4.2, -2), .8, 9, WARM, 50) rim() local g = glow(.9, 4, C(255, 44, 34))
	return function(t) seat(b, 0) R.j(b, "NK", 2, -4) R.j(b, "RA", 26, 0) local m = sl(1.05, true) g.CFrame = CF(m + V(.1, -.9, .7)) cam(V(-2.2, 4.85, 1.6), V(.12, 4.72, -2.8), 44, 0) end end
-- B: the note, held up, his scared eyes over it, the pie below
function S.tB() home("night") local b = who("Boy", "wide") face(b, "thumb2") lift(b) pie("pie_cut", -.4, TY, .5, 180, .95) local n = part("Note", V(2.3, 1.15, .03), AWAY, C(232, 224, 200)) text(n, Enum.NormalId.Back, "Don't eat\nthis one.") redpie(-.4, .5, .35) shade(lamp(V(-3, 6.6, 4), V(-.5, 4.6, -3), 1.1, 20, WARM, 50)) lamp(V(-.4, 7.5, 5), V(-.4, 3.4, .8), 1.15, 9, WARM, 50) rim()
	return function(t) seat(b, 0) R.j(b, "NK", -2, 0) local c = CF(b.Torso.Position + V(0, .5, 1.25)) * A(rad(-8), 0, rad(-4)) n.CFrame = c R.reach(b, "RA", (c * CF(-1.0, -.4, -.18)).Position) R.reach(b, "LA", (c * CF(1.0, -.4, -.18)).Position) cam(V(-.5, 5.6, 4.1), V(-.5, 4.4, -2), 45, 0) end end
-- C: the pie with no name, huge, one slice gone, and him behind it
function S.tC() home("night") local b = who("Boy", "wide") face(b, "thumb") lift(b) pie("pie_cut", -.4, TY, .3, 180, 1.1) local c = kit("pie_card_blank", .6) redpie(-.4, .3, .9) shade(lamp(V(-3, 6.6, 4), V(-.5, 4.6, -3), 1.3, 20, WARM, 60)) lamp(V(-.4, 7.5, 5), V(-.4, 3.4, .8), 1.15, 9, WARM, 50) rim()
	return function(t) seat(b, 6) R.j(b, "NK", -6, 0) R.j(b, "RA", 26, 0) R.j(b, "LA", 26, 0) c:PivotTo(CF(o + V(.2, TY + .62, .2)) * A(0, rad(-12), 0)) cam(V(-.2, 5.5, 4.0), V(-.2, 4.3, -1.5), 50, 0) end end
