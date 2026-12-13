-- Look lab: switch a set between our textured look and the Old Souls one, reversibly (lab/old-souls-deep-look.md).
-- Run in the Studio command bar / execute_luau with SET, SMOOTH and WINDOWS set at the top. Originals are kept as
-- attributes (LL_Mat, LL_Col, LL_Tr), so SMOOTH = false / WINDOWS = false puts every part back exactly.
local SET = workspace.WL_Village
local SMOOTH, WINDOWS = true, false
local KEEP = { Grass = true, Ground = true, Pavement = true, Mud = true, Sand = true, Glass = true, Neon = true, ForceField = true }

local function save(p)
  if p:GetAttribute("LL_Mat") == nil then p:SetAttribute("LL_Mat", p.Material.Name); p:SetAttribute("LL_Col", p.Color); p:SetAttribute("LL_Tr", p.Transparency) end
end
local function restore(p)
  if p:GetAttribute("LL_Mat") ~= nil then
    p.Material = Enum.Material[p:GetAttribute("LL_Mat")]; p.Color = p:GetAttribute("LL_Col"); p.Transparency = p:GetAttribute("LL_Tr")
    p:SetAttribute("LL_Mat", nil); p:SetAttribute("LL_Col", nil); p:SetAttribute("LL_Tr", nil)
  end
end
local smoothed, lit = 0, 0
for _, p in SET:GetDescendants() do
  if p:IsA("BasePart") and not p:IsA("Terrain") then
    restore(p)
    local window = p.Name:lower():find("window") ~= nil
    if WINDOWS and window then
      save(p); p.Material = Enum.Material.Neon; p.Color = Color3.fromRGB(255, 176, 96); p.Transparency = 0; lit += 1
    elseif SMOOTH and not KEEP[p.Material.Name] and p.Size.X * p.Size.Z <= 400 then
      -- Old Souls: smooth painted surfaces; texture only on big floors (footprint > 400 studs^2 keeps its material)
      save(p); p.Material = Enum.Material.SmoothPlastic; smoothed += 1
    end
  end
end
return string.format("smoothed %d, lit windows %d", smoothed, lit)
