-- A block boy behind the open box, the torch and the moon edge: to judge the kitchen's light before the cast exists. Not an actor.
local o = workspace:FindFirstChild("STAND_IN"); if o then o:Destroy() end
local r = G("STAND_IN", workspace); local k = 0.75; local base = at(0, 2.35, 1.2)
local function b(x, z, sx, sy, sz, c) return P(r, "b", V(sx * k, sz * k, sy * k), CF(base + V(x * k, (z + sz / 2) * k, 0)), c) end
local SK, PJ, RED = C(240, 200, 168), C(232, 222, 202), C(190, 48, 46)
for _, s in { -1, 1 } do b(s * 0.5, 0, 0.96, 0.96, 2, PJ); b(s * 1.5, 2, 0.94, 0.94, 2, PJ); b(s * 1.5, 1.8, 0.8, 0.8, 0.2, SK) end
b(0, 2, 2, 1, 2, PJ); b(0, 3.8, 1.2, 1.04, 0.22, RED)
local hp = base + V(0, 4.6 * k, -0.1); ball(r, "Head", 0.95, 0.95, 0.95, CF(hp), SK); ball(r, "Hair", 1.08, 0.86, 1.02, CF(hp + V(0, 0.2, -0.14)), C(92, 62, 42))
for _, s in { -1, 1 } do ball(r, "Eye", 0.13, 0.2, 0.08, CF(hp + V(s * 0.18, 0.02, 0.46)), C(30, 26, 26)) end
local props = game.ServerStorage.CA_Props; local box = workspace.SET_KITCHEN:FindFirstChild("ca_box"); if box then box:Destroy() end
local ck = props.ca_cake_holes:Clone(); ck.Parent = r; ck:PivotTo(CF(at(0, 0, 2))); local bl = props.ca_candle_blue:Clone(); bl.Parent = r; bl:PivotTo(CF(at(0, 0, 3.15)))
-- torch: spot from low on the side plus a small near-white fill that dies before the wall; moon: a weak green-grey edge from the window
local t = P(r, "Torch", V(0.3, 0.3, 0.3), CFrame.lookAt(at(-1.9, -1.7, 3.5), at(0, 1.4, 3.9)), DARK); t.Transparency = 1
local s = Instance.new("SpotLight"); s.Face = N.Front; s.Angle = 62; s.Range = 9; s.Brightness = 4.5; s.Color = C(255, 240, 222); s.Shadows = true; s.Parent = t
local f = P(r, "Fill", V(0.2, 0.2, 0.2), CF(at(1.2, -2.2, 3.4)), DARK); f.Transparency = 1; light(f, C(255, 240, 224), 0.6, 6)
local m = P(r, "Moon", V(0.2, 0.2, 0.2), CFrame.lookAt(at(11, 5, 7.6), at(-1, 3, 3)), DARK); m.Transparency = 1
local q = Instance.new("SpotLight"); q.Face = N.Front; q.Angle = 80; q.Range = 26; q.Brightness = 2.6; q.Color = C(200, 218, 204); q.Shadows = true; q.Parent = m
return "stand-in"
