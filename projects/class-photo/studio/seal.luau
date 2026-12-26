-- Class Photo: the classroom shell's walls and ceiling stand 0.02 stud apart (so they never flicker); from a low lens that showed as a thin line of sky.
-- Covers every joint from outside. Run once after the set is built: run_luau.py projects/class-photo/studio/seal.luau
assert(workspace:GetAttribute("ClassPhoto"))
local sh = workspace.SET_CLASSROOM:FindFirstChild("Shell", true); local wall = sh["door wall"]
for _, d in sh:GetChildren() do if d.Name == "seal" then d:Destroy() end end
local function box(x0, x1, y0, y1, z0, z1) local p = Instance.new("Part"); p.Name = "seal"; p.Anchored = true; p.Color = wall.Color; p.Material = wall.Material; p.CanCollide = false; p.Size = Vector3.new(x1 - x0, z1 - z0, y1 - y0); p.CFrame = CFrame.new((x0 + x1) / 2, (z0 + z1) / 2, -(y0 + y1) / 2); p.Parent = sh end
box(-5, 32.59, -29.2, 22.2, 13.51, 13.95)
box(31.4, 32.58, 21.61, 22.1, 0, 13.4); box(31.4, 32.58, -29.1, -28.61, 0, 13.4); box(-4.9, -3.2, 21.61, 22.1, 0, 13.4); box(-4.9, -3.2, -29.1, -28.61, 0, 13.4)
return "sealed"
