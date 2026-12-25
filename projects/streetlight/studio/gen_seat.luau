-- Streetlight: collect the props Studio's AI mesh tool dropped into Workspace (gen_props.py) into ServerStorage.SL_Gen, named, anchored,
-- and stand a copy of each on the grey pad beside the cast lineup (plan x = -1000) for the approval stills.
local SS, C = game.ServerStorage, Color3.fromRGB
local KEYS = { OldSwitch = "electrical power lever", OldSwitchB = "laboratory lever switch", Lunchbox = "old tin lunchbox", Armchair = "wing%-back armchair", PotStove = "pot%-bellied stove", PikeMug = "simple white cup", Broom = "household sweeping broom", DeadFlowers = "glass jam jar" }
local gen = SS:FindFirstChild("SL_Gen") or Instance.new("Folder"); gen.Name = "SL_Gen"; gen.Parent = SS
local rep = {}
for _, m in workspace:GetChildren() do
  if m:IsA("Model") then for name, key in KEYS do if m.Name:find(key) then
    local o = gen:FindFirstChild(name); if o then o:Destroy() end
    m:SetAttribute("Prompt", m.Name); m.Name = name
    for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored = true; d.CanCollide = false; d.CanQuery = false; d.Name = d.Name:gsub("_geom$", "") end end
    m.WorldPivot = m:GetBoundingBox(); m.Parent = gen; rep[#rep + 1] = name; break
  end end end
end
local props = workspace:FindFirstChild("SL_Props"); local old = props:FindFirstChild("GenStand"); if old then old:Destroy() end
local st = Instance.new("Model"); st.Name = "GenStand"; st.Parent = props
local X0, Z0 = 53060, 0
local function slab(n, s, cf) local p = Instance.new("Part"); p.Name = n; p.Anchored = true; p.Size = s; p.CFrame = cf; p.Color = C(128, 128, 132); p.Material = Enum.Material.SmoothPlastic; p.Parent = st end
slab("Pad", Vector3.new(34, 1, 14), CFrame.new(X0, -0.5, Z0)); slab("Back", Vector3.new(34, 12, 1), CFrame.new(X0, 5.5, Z0 + 5))
local x = -9
for _, n in { "OldSwitch", "OldSwitchB", "Lunchbox", "Armchair", "PotStove", "PikeMug", "Broom", "DeadFlowers" } do local m = gen:FindFirstChild(n)
  if m then local c = m:Clone(); c.Parent = st; local _, s = c:GetBoundingBox(); c:PivotTo(CFrame.new(X0 - x, s.Y / 2, Z0)); x += 3.6 end end   -- viewer at -Z: X runs right to left
return "collected: " .. (#rep > 0 and table.concat(rep, ", ") or "nothing new") .. " | in SL_Gen: " .. #gen:GetChildren()
