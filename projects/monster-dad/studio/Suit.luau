-- The costume as a module: S.wear(rig, withHead) welds it on an R6 rig; S.head(parent) gives the empty head as a loose model (pivot = middle of the neck hole, front -Z)
local SS = game.ServerStorage local S = {} local PM = require(SS.PaintedMesh:Clone())
local MAP = { head = "Head", torso = "Torso", armL = "Left Arm", armR = "Right Arm", legL = "Left Leg", legR = "Right Leg" }
function S.wear(r, withHead, f)      -- f: size of the costume on a small wearer (the boy: .82 on a .75 body, so it hangs baggy)
	f = f or 1
	for _, n in { "Suit", "Tee", "Sleeve", "Collar", "Shoe", "Sole" } do for _, c in r:GetChildren() do if c.Name == n then c:Destroy() end end end
	for _, c in r:GetChildren() do if c:IsA("Shirt") or c:IsA("Pants") then c:Destroy() end end
	local box = Instance.new("Folder") box.Name = "Costume" box.Parent = r local parts = PM.build(SS.MeshData.suit, box)
	for o, L in parts do local limb = r[MAP[o]] for _, p in L do
		if o == "head" and not withHead then p:Destroy() continue end
		local rest = (o == "head" or o == "torso") and CFrame.new(0, o == "head" and -4.5 or -3, 0) or CFrame.new((o:sub(-1) == "R" and -1 or 1) * (o:sub(1, 3) == "arm" and 1.5 or .5), o:sub(1, 3) == "arm" and -3 or -1, 0)
		p.Material = p.Name:find("cloth") and Enum.Material.Plaster or Enum.Material.SmoothPlastic p.Anchored = false p.CanCollide = false p.Massless = true
		local w = Instance.new("Weld") w.Part0 = limb w.Part1 = p local c = rest * CFrame.new(p:GetAttribute("Mid")) p.Size *= f w.C0 = c.Rotation + c.Position * f w.Parent = p end
		if o ~= "head" then limb.Transparency = 1 end end
	return box end
function S.head(parent) local m = Instance.new("Model") m.Name = "SuitHead" local parts = PM.build(SS.MeshData.suit, m)
	for o, L in parts do for _, p in L do if o ~= "head" then p:Destroy() else p.CFrame = CFrame.new(p:GetAttribute("Mid") - Vector3.new(0, 4, 0)) p.Anchored = true p.CanCollide = false p.Material = p.Name:find("cloth") and Enum.Material.Plaster or Enum.Material.SmoothPlastic end end end
	m.WorldPivot = CFrame.new() m.Parent = parent return m end
-- the boy's version: the jawless head sits back on his hair like a hood, whole face showing. up/back in studs of the unscaled rig, tip in degrees
function S.hood(r, up, back, tip) local hs = r:GetScale() local box = r:FindFirstChild("Costume") or r
	for _, L in PM.build(SS.MeshData.hood, box) do for _, p in L do p.Anchored = false p.CanCollide = false p.Massless = true p.Material = p.Name:find("cloth") and Enum.Material.Plaster or Enum.Material.SmoothPlastic p.Size *= hs
		local w = Instance.new("Weld") w.Part0 = r.Head w.Part1 = p local c = CFrame.new(0, up, back) * CFrame.Angles(math.rad(tip), 0, 0) * CFrame.new(0, -4.5, 0) * CFrame.new(p:GetAttribute("Mid")) w.C0 = c.Rotation + c.Position * hs w.Parent = p p.Name = "Hood" end end end
return S
