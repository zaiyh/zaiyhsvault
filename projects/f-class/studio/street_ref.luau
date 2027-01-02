-- STREET: the sample for the second city. One house and one piece of street must hold beside R17 and R21 before the town is built. Models: old_town.py, surfaces: surf_paint.py + Surface.luau.
open("STREET") local lib, tmp = {}, Instance.new("Folder") for _, set in { "ot_house", "ot_street" } do for n, l in require(SS.Surface:Clone()).build(SS.MeshData[set], tmp) do lib[n] = l end end
local function M(key, as, cf, k, mat, col) k = k or 1 for _, q in lib[key] or {} do local p = q:Clone() p.Name = as p.Size *= k p.CFrame = CF(O) * cf * CF(q:GetAttribute("Mid") * k) if mat then p.Material = mat end if col then p.Color = col end p.Parent = K end end
B("Field", -200, 200, -4, -.4, -200, 200, C(104, 126, 78), MT.Grass)
for i = -1, 1 do M("street", "STREET_", CF(0, 0, i * 28)) end
for _, s in { -1, 1 } do for i = -1, 1 do local cf = CF(s * 16, .3, i * 17.4) * A(0, rad(s * 90), 0) M("h_a", "HOUSE_", cf) M("h_a_pane", "PANE_", cf, 1, MT.SmoothPlastic, C(96, 120, 150)) end end
local oak = SS:FindFirstChild("Kit") and SS.Kit:FindFirstChild("real_oak_far") if oak then for i = 0, 5 do put(oak, -20 + i * 8, -.4, -52 - (i % 2) * 8, i * 67) end end
grade({ clock = 8.7, lat = 32, sun = 3.1, sunc = C(255, 234, 204), amb = C(78, 86, 108), out = C(104, 116, 146), env = .35, exp = .05, tint = C(255, 248, 238), con = .16, sat = .1, bloom = { .3, 20, 1.8 } })
return "STREET " .. #K:GetChildren()
