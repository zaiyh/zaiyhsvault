-- Wickham: flatten the garden path of number 7 (2026-12-24). A mound of ground 1.2-1.8 studs high sat on the path between
-- the gate and the door (seen in the first V1 test frames: the boy and his mum stood on a hump, the flags were buried).
-- It is the only door in town with one (checked: every DoorMat against the ground 8 studs around it).
-- FillBlock cannot cut it: terrain reads about 2 above a fill's top and a thin tilted fill raised the whole garden. So
-- this copies the ground itself: the strip of the same garden just south of the path (plan z 144..148, even and right)
-- is written over the three 4-stud strips north of it (z 148..160), column for column, then the flags are laid on it.
-- Standalone: run with run_luau.py, no prelude. Last stage of build_all.py.
local T = workspace.Terrain
local X0, X1 = 52004, 52016                       -- plan x -16..-4: the garden and the verge, not the road's crown
local src = Region3.new(Vector3.new(X0, 0, 144), Vector3.new(X1, 20, 148))
local mats, occ = T:ReadVoxels(src, 4)
for z0 = 148, 156, 4 do T:WriteVoxels(Region3.new(Vector3.new(X0, 0, z0), Vector3.new(X1, 20, z0 + 4)), 4, mats, occ) end
task.wait(1.5)
local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { T }
local p7 = workspace.Wickham:FindFirstChild("P7", true); local o = {}
for _, f in p7:GetChildren() do
  if f.Name == "DoorMat" then f.CFrame = f.CFrame.Rotation + Vector3.new(f.Position.X, 8.52, f.Position.Z) end
  if f.Name == "Flag" then
    local r = workspace:Raycast(Vector3.new(f.Position.X, 30, f.Position.Z), Vector3.new(0, -40, 0), rp)
    if r then f.CFrame = f.CFrame.Rotation + Vector3.new(f.Position.X, r.Position.Y + 0.08, f.Position.Z); o[#o + 1] = ("%s y%.2f"):format(f.Name, r.Position.Y) end
  end
end
-- the knob of number 7 goes to the north edge of the door (it was on the south): the door swings in on the south jamb,
-- away from the two coats on their pegs, so the hall can be seen from the gate
for _, d in workspace.Wickham.Buildings.H7_Boy:GetDescendants() do
  if d.Name == "Knob" and d:IsA("BasePart") and math.abs(d.Position.Z - 152.2) < 0.3 and math.abs(52000 - d.Position.X + 15.7) < 0.5 then d.Position = Vector3.new(d.Position.X, d.Position.Y, 154.4) end
end
return "path 7 ground copied from its own garden; laid: " .. table.concat(o, ", ")
