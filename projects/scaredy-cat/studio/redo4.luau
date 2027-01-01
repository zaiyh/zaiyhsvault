-- REDO TEST, the prop change: the BRAVE badge that was on him in s11 is on Wren in s105. Put after rough4.luau by a still script; the uploaded shot is untouched.
local s105_old = S.s105
function S.s105() local up = s105_old() local b = Act:FindFirstChild("Wren") for _, q in b:GetChildren() do if q.Name == "CapeKnot" or q.Name == "CapeTie" then q.Transparency = 1 end end local u = b:GetScale()
	for _, l in require(SS.PaintedMesh:Clone()).build(SS.MeshData.cape_badge, b) do for _, p in l do p.Name = "Badge" p.Anchored = false p.CanCollide = false p.Massless = true p.Size *= u local w = Instance.new("Weld") w.Part0 = b.Torso w.Part1 = p w.C0 = CF((p:GetAttribute("Mid") + V(0, .28, -.5)) * u) w.Parent = p end end
	return up end
