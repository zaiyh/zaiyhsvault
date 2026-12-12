-- Name Bell: dress and light the belfry like a place twelve kids have lived in for years (v2, 2026-12-12).
-- Run after square.luau (rebuilds its own "Dress" folder, so it can run again). Warm lanterns carry the light:
-- v1's night belfry was black behind every face (zaiyh: Old Souls stays bright and warm at night).
local B = workspace.NB_Square.Belfry
local old = B:FindFirstChild("Dress"); if old then old:Destroy() end
local D = Instance.new("Folder"); D.Name = "Dress"
local V, CF, C = Vector3.new, CFrame.new, Color3.fromRGB
local piers = {}
for _, p in B:GetChildren() do if p.Name == "Pier" then table.insert(piers, p) end end
assert(#piers == 4, "expected 4 piers, found " .. #piers)
local c = V(0, 0, 0); for _, p in piers do c += p.Position end; c /= 4
local BY = piers[1].Position.Y - piers[1].Size.Y / 2   -- belfry floor top
local function P(name, size, cf, col, mat, shape)
	local p = Instance.new("Part"); p.Name = name; p.Size = size; p.CFrame = cf; p.Color = col; p.Material = mat
	p.Anchored = true; p.CanCollide = false; p.CastShadow = mat ~= Enum.Material.Neon
	if shape then p.Shape = shape end
	p.Parent = D; return p
end
local M = Enum.Material
for i, p in piers do
	local out = V(p.Position.X - c.X, 0, p.Position.Z - c.Z).Unit
	-- lantern on an iron arm off the pier's inner corner, at head height
	local lp = V(p.Position.X, BY + 6.2, p.Position.Z) - out * 2.4
	P("LanternArm", V(0.18, 0.18, 0.9), CF(lp + V(0, 0.9, 0), lp + V(0, 0.9, 0) + out), C(40, 38, 36), M.Metal)
	P("LanternCap", V(0.8, 0.28, 0.8), CF(lp + V(0, 0.55, 0)), C(40, 38, 36), M.Metal)
	local g = P("LanternGlass", V(0.62, 0.8, 0.62), CF(lp), C(255, 206, 120), M.Neon)
	P("LanternBase", V(0.8, 0.18, 0.8), CF(lp - V(0, 0.48, 0)), C(40, 38, 36), M.Metal)
	local l = Instance.new("PointLight"); l.Color = C(255, 200, 130); l.Brightness = 1.3; l.Range = 26; l.Shadows = true; l.Parent = g   -- wide and soft: light the walls, not just the nearest face
	if i == 1 then
		-- eleven years of tally marks scratched on the pier face (groups of five), chalk-white
		local face = p.Position - out * (p.Size.X / 2 + 0.02)
		local side = V(-out.Z, 0, out.X)
		for k = 0, 10 do
			local grp, n = k // 5, k % 5
			local base = V(face.X, BY + 3.2 - grp * 0.9, face.Z) + side * (n * 0.16 - 0.5)
			if n == 4 then
				local mid = base - side * 0.32   -- the strike through the four
				P("Tally", V(0.05, 0.05, 0.85), CFrame.lookAt(mid, mid + side) * CFrame.Angles(0.6, 0, 0), C(226, 222, 210), M.SmoothPlastic)
			else
				P("Tally", V(0.05, 0.6, 0.05), CF(base), C(226, 222, 210), M.SmoothPlastic)
			end
		end
	end
	-- a blanket hung over the rail beside each pier
	local bp = V(p.Position.X, BY + 2.6, p.Position.Z) - out * 1.3 + V(-out.Z, 0, out.X) * 2.4
	P("Blanket", V(1.8, 1.6, 0.12), CF(bp, bp + out), ({ C(150, 70, 60), C(80, 100, 140), C(140, 120, 70), C(90, 120, 80) })[i], M.Fabric)
end
-- a water pail with cups, and a little pile of drawings, near the bread basket's corner
local corner = (piers[1].Position + c) / 2
local pc = V(corner.X, BY + 0.5, corner.Z)
P("Pail", V(1.0, 0.9, 0.9), CF(pc) * CFrame.Angles(0, 0, math.rad(90)), C(110, 80, 50), M.Wood, Enum.PartType.Cylinder)
P("Water", V(0.05, 0.8, 0.8), CF(pc + V(0, 0.42, 0)) * CFrame.Angles(0, 0, math.rad(90)), C(70, 110, 140), M.Glass, Enum.PartType.Cylinder)
for k = 1, 3 do P("Cup", V(0.35, 0.4, 0.35), CF(pc + V(0.8 + k * 0.4, -0.25, 0.5)), C(200, 190, 170), M.SmoothPlastic) end
for k = 1, 4 do
	P("Drawing", V(0.9, 0.03, 0.7), CF(pc + V(-1.3 + k * 0.08, -0.42 + k * 0.03, -0.9 + k * 0.1)) * CFrame.Angles(0, k * 0.4, 0),
		({ C(240, 232, 210), C(232, 226, 200), C(244, 238, 220), C(236, 228, 206) })[k], M.SmoothPlastic)
end
D.Parent = B
return #D:GetChildren()
