-- forehead to forehead: she bends down to him, he looks up. The two heads are put together by measuring, not by guess.
local W = require(SS.Wear:Clone()) local w, b = stand("Wren", -1.5, 0, -90, "worried"), stand("Brother", 1.5, 0, 90, "sad")
local function pose(r, x, yaw, lean, neck) local u = r:GetScale() r.HumanoidRootPart.CFrame = CF(O + V(x, 2 * u, 0)) * A(0, rad(yaw), 0) * A(rad(-lean), 0, 0) * CF(0, u, 0) R.j(r, "LL", lean, 1) R.j(r, "RL", lean, 1) R.j(r, "NK", neck, 0) end
pose(w, -1.6, -112, 32, 4) pose(b, 1.3, 112, 4, 17)
R.j(w, "LA", 34, 8) R.j(w, "RA", 34, 8) R.j(b, "LA", 6, 5) R.j(b, "RA", 6, 5) task.wait()
local gap = b.Head.Position - w.Head.Position local near = .595 + .70 + .06 local dx = math.sqrt(near ^ 2 - gap.Y ^ 2 - gap.Z ^ 2) local move = gap.X - dx w.HumanoidRootPart.CFrame += V(move / 2, 0, 0) b.HumanoidRootPart.CFrame -= V(move / 2, 0, 0) task.wait()
print("HEADS apart " .. (b.Head.Position - w.Head.Position).Magnitude, gap.Y)
W.mittens(w, 1.15) W.frost(w, 1) W.frost(b, .4, true) W.cape(w)(.4, { lift = .5, flap = 9, wind = V(-1, 0, .5) })
slide(22)
light("SpotLight", "Fill", 1.5, 5, 9, 1.5, 18, C(214, 224, 255), false, 70, V(0, 3, 0))
light("PointLight", "TrainGlow", 0, 6.5, -13, 1.9, 44, C(255, 208, 132), false) light("SpotLight", "Rim", 0, 8, -10, 1.7, 24, C(255, 214, 140), true, 60, V(0, 3.4, 0))   -- the engine lights the iron and the edges of their heads from behind
