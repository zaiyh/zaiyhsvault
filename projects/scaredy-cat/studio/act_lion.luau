-- the lion asleep, him sprawled up over the mane with his chin on top, so the two sleeping faces stack in one picture
local L = CF(.4, 1.62, .4) * A(0, rad(226), 0) sculpt("lion", L, 1)
local b = SS.Outfits.Brother:Clone() b.Parent = K b.HumanoidRootPart.CFrame = CF(O) * L * CF(0, 4.85, .7) * A(rad(27), 0, 0) * A(rad(-90), 0, 0) F.set(b, "sleep")
R.j(b, "RA", 60, 58) R.j(b, "LA", 60, 58) R.j(b, "RL", -10, 22) R.j(b, "LL", -10, 22) R.j(b, "NK", 74, 0, 0) W.cape(b)(.4, { lift = 0, flap = 2, wind = V(0, -1, 0) })
local w = stand("Wren", -6.2, -10.7, 200, "dread") w:PivotTo(w:GetPivot() + V(0, .1, 0)) R.j(w, "LA", 50, -14) R.j(w, "RA", 50, -14) task.wait() W.mittens(w, 1)
