-- Eyes Down: the sun. A BillboardGui in the sky along the street mood's sun direction (lat 10, clock 8), so the model
-- sits exactly where the light comes from. Roblox's own sun is hidden by EDMoods. Layers: glow halo, plain sun, grin
-- (ImageTransparency 1 until "Then, slowly, it smiled"). Tested 2026-12-19: at 1500 studs the haze/draw distance hides
-- it, at 300 it renders. So the SHOT DRIVER moves it every frame: Anchor.Position = camPos + DIR * 300 (a skybox sun,
-- no parallax), and sets SunGui.Grin.ImageTransparency (1 -> 0 over the smile) and SunGui.Size (x Scale for the last
-- line's "never ninety-three million miles away"). Attribute listeners made here die with this script: don't use them.
local IDS = { plain = "rbxassetid://93376688474624", grin = "rbxassetid://91370144538587", glow = "rbxassetid://105477273567094" }
local DIR = Vector3.new(0.8421, 0.4862, -0.2334).Unit   -- Lighting:GetSunDirection() under EDMoods.street
local CENTRE, DIST, DIAM = Vector3.new(32000, 5, 0), 300, 21   -- 21 studs at 300 = 4 deg across
local old = workspace:FindFirstChild("EDSun"); if old then old:Destroy() end
local m = Instance.new("Model"); m.Name = "EDSun"
local a = Instance.new("Part"); a.Name = "Anchor"; a.Size = Vector3.new(1, 1, 1); a.Anchored = true; a.CanCollide = false
a.CanQuery = false; a.CastShadow = false; a.Transparency = 1; a.Position = CENTRE + DIR * DIST; a.Parent = m
local g = Instance.new("BillboardGui"); g.Name = "SunGui"; g.Size = UDim2.new(DIAM * 3, 0, DIAM * 3, 0)
g.LightInfluence = 0; g.Brightness = 1.6; g.AlwaysOnTop = false; g.MaxDistance = 1e6; g.ClipsDescendants = false; g.Parent = a
local function img(name, id, size, round)
  local i = Instance.new("ImageLabel"); i.Name = name; i.Image = id; i.BackgroundTransparency = 1
  i.AnchorPoint = Vector2.new(0.5, 0.5); i.Position = UDim2.fromScale(0.5, 0.5); i.Size = UDim2.fromScale(size, size)
  if round then local u = Instance.new("UICorner"); u.CornerRadius = UDim.new(0.5, 0); u.Parent = i end
  i.Parent = g; return i
end
img("Glow", IDS.glow, 1)
img("Plain", IDS.plain, 1 / 3, true)
local grin = img("Grin", IDS.grin, 1 / 3, true); grin.ImageTransparency = 1
m.Parent = workspace
return "EDSun at " .. tostring(a.Position)
