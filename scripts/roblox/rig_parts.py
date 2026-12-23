"""Finish a rigged Blender prop after Studio's File > Import (kit.export_parts, `run.py --parts`).
usage: python scripts/roblox/rig_parts.py <library/props/name/name_parts.json> <ModelNameInWorkspace> <anchorA> <anchorB> [x y z]
The importer leaves one MeshPart per `part__material` inside `<mesh>_Node` wrappers, grey, wherever the camera was.
This groups them into one Model per moving part, sets Roblox material + colour, gives each part Model its pivot
(LookVector = the part's axis, so a spin is `pivot * CFrame.Angles(0, 0, a)`), and moves the prop to x y z if given.
anchorA / anchorB: two parts that have a pivot in the json (their main mesh centre is that pivot); they fix how Blender
axes landed in Studio. Attributes on each part Model keep travel / radius / folded_deg from the json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio
from studio_rec import STUDIO

meta = json.load(open(sys.argv[1], encoding="utf-8")); name, a, b = sys.argv[2:5]
dest = [float(v) for v in sys.argv[5:8]] if len(sys.argv) >= 8 else None
LOOK = {"carglass": {"Transparency": 0.55, "Reflectance": 0.1}, "carteal": {"Reflectance": 0.06}, "chrome": {"Reflectance": 0.22},
        "ringsteel": {"Reflectance": 0.12}, "black": {"Reflectance": 0.02}, "screenglass": {"Reflectance": 0.05}}
luau = """
local HttpService = game:GetService("HttpService")
local meta = HttpService:JSONDecode([==[%s]==])
local look = HttpService:JSONDecode([==[%s]==])
local model = workspace:FindFirstChild("%s", true)
assert(model, "model not found")
local A, B = "%s", "%s"
local dest = %s
local parts = {}
for _, d in ipairs(model:GetDescendants()) do if d:IsA("MeshPart") then parts[d.Name] = d end end
local function main(part)                       -- biggest mesh of a part: its centre is the pivot point
  local best
  for n, p in pairs(parts) do
    if meta.meshes[n] and meta.meshes[n][3] == part and (not best or p.Size.Magnitude > best.Size.Magnitude) then best = p end
  end
  return assert(best, "no mesh for " .. part)
end
local function v3(t) return Vector3.new(t[1], t[2], t[3]) end
local pa, pb = v3(meta.pivots[A].at), v3(meta.pivots[B].at)
local sa, sb = main(A).Position, main(B).Position
local d, s = pb - pa, sb - sa                    -- Blender (x, y, z up)  ->  Studio (sx * x, z, sz * y)
local sx = (math.abs(d.X) > 0.05 and (s.X * d.X < 0) ) and -1 or 1
local sz = (math.abs(d.Y) > 0.05 and (s.Z * d.Y < 0) ) and -1 or 1
local function map(v) return Vector3.new(sx * v.X, v.Z, sz * v.Y) end
local origin = sa - map(pa)
local err = (origin + map(pb) - sb).Magnitude
local groups = {}
for n, p in pairs(parts) do
  local m = meta.meshes[n]
  if m then
    local g = groups[m[3]]
    if not g then g = Instance.new("Model"); g.Name = m[3]; groups[m[3]] = g end
    local mat = string.split(n, "__")[2]
    p.Material = Enum.Material[m[1]]; p.Color = Color3.fromRGB(m[2][1], m[2][2], m[2][3]); p.Anchored = true; p.CanCollide = false
    for k, val in pairs(look[mat] or {}) do p[k] = val end
    p.Parent = g
  end
end
for _, c in ipairs(model:GetChildren()) do if not groups[c.Name] then c:Destroy() end end
local front = map(Vector3.new(0, -1, 0))
for part, g in pairs(groups) do
  g.Parent = model
  local pv = meta.pivots[part]
  if pv then
    local at, ax = origin + map(v3(pv.at)), map(v3(pv.axis)).Unit
    local up = math.abs(ax.Y) > 0.95 and Vector3.new(0, 0, 1) or Vector3.new(0, 1, 0)
    g.WorldPivot = CFrame.lookAt(at, at + ax, up)
    for k, val in pairs(pv) do if type(val) == "number" then g:SetAttribute(k, val) end end
  else
    g.WorldPivot = CFrame.lookAt(origin, origin + front)
  end
end
model.WorldPivot = CFrame.lookAt(origin, origin + front)   -- ground centre; LookVector = the prop's front
if dest then model:PivotTo(CFrame.new(dest[1], dest[2], dest[3])) end
local n = 0; for _ in pairs(groups) do n += 1 end
return string.format("%%s: %%d part models, axes sx=%%d sz=%%d, anchor error %%.3f studs, pivot at %%s", model.Name, n, sx, sz, err, tostring(model:GetPivot().Position))
""" % (json.dumps(meta), json.dumps(LOOK), name, a, b, "{%s, %s, %s}" % tuple(dest) if dest else "nil")
s = Studio(studio_id=STUDIO, timeout=120)
try: print(s.luau(luau))
finally: s.close()
