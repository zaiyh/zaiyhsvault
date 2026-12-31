local b = SS.Outfits.Brother:Clone() b.Parent = K b.HumanoidRootPart.CFrame = CF(O + V(-3.55, 2.3 + .8, -2.4)) * A(0, rad(-124), 0) * A(rad(-8), 0, 0) F.set(b, "worried") R.j(b, "RL", 86, 6) R.j(b, "LL", 86, 6) R.j(b, "RA", 66, -16) R.j(b, "LA", 66, -16) R.j(b, "NK", -26, 0, 0) task.wait()
-- the cape heaped over his knees, tag up under his eyes
local h = b.HumanoidRootPart.CFrame * CF(0, -.2, -.42) sculpt("cape_lap", CF(-O) * CF(h.Position) * h.Rotation, .8)
