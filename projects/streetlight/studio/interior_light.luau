-- Wickham interiors for the look gate (2026-12-24): tune_search on the kitchen stills read warmth 0.39 (target 0.08-0.15)
-- and saturation 0.77 (target 0.49-0.62): every lamp inside was deep orange. Each light's colour is pulled toward a warm
-- white, the first colour kept in the attribute Col0 so this is safe to run twice. Rerun after interiors.luau / hall.luau.
local function pull(folder, k)
  local n = 0
  for _, d in folder:GetDescendants() do
    if d:IsA("Light") then
      local c0 = d:GetAttribute("Col0"); if not c0 then c0 = d.Color; d:SetAttribute("Col0", c0) end
      d.Color = c0:Lerp(Color3.fromRGB(255, 240, 222), k); n += 1
    end
  end
  return n
end
local W = workspace.Wickham
return ("interior lights %d, hall lights %d"):format(pull(W.Interiors, 0.7), pull(W.Hall, 0.5))
