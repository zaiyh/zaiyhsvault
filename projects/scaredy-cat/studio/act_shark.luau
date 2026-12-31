-- the leap: nose up out of the water, him on its back with one arm in the air like a cowboy
local J = CF(-.6, 6.3, 0) * A(0, rad(-122), 0) * A(rad(24), 0, 0) sculpt("shark", J, 1)
local b = SS.Outfits.Brother:Clone() b.Parent = K b.HumanoidRootPart.CFrame = CF(O) * J * CF(0, 3.05, .35) * A(rad(-10), 0, 0) F.set(b, "laugh") R.j(b, "RL", 34, 38) R.j(b, "LL", 34, 38) R.j(b, "RA", 172, 16) R.j(b, "LA", 58, -4) R.j(b, "NK", -4, -26, 0) W.cape(b)(.4, { lift = 1, flap = 12, wind = V(-1, .2, -.4) })
sculpt("splash", CF(-4.6, -.1, 2.4), 1) sculpt("splash", CF(-6.4, -.2, 3.6) * A(0, 1.3, 0), .62)   -- the water it tore open
local w = stand("Wren", 5.4, -31.5, 170, "worried") w:PivotTo(w:GetPivot() + V(0, .3, 0)) R.j(w, "LA", 146, -22) R.j(w, "RA", 146, -22) task.wait() W.mittens(w, 1)
