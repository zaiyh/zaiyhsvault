-- Tern Bay common kit (Memory Shop, 2026-12-25): shared by every stage file; run through run_bay.py.
-- Plan coordinates everywhere: x east, z north, sea south (projects/memory-shop/town-plan.md). Roblox X = -x.
-- Everything is seated on the terrain by raycast (run terrain.luau first, in its own call).
-- Colour rule of this town: RED BELONGS TO THE BIKES. No red door, sign, boat or cloth anywhere.
local O = Vector3.new(60000, 0, 0)
local root = workspace:FindFirstChild("TernBay")
if not root then root = Instance.new("Model"); root.Name = "TernBay"; root.Parent = workspace end
-- @helpers
local A = CFrame.Angles
local F = Enum.Font.GothamBold
local function reset(name) local o = root:FindFirstChild(name); if o then o:Destroy() end; return G(name) end
local function W(x, z, y) return O + V(-x, y or 0, z) end
local _rp = RaycastParams.new(); _rp.FilterType = Enum.RaycastFilterType.Include; _rp.FilterDescendantsInstances = { workspace.Terrain }
_rp.IgnoreWater = true
local function gy(x, z)
  local r = workspace:Raycast(W(x, z, 600), V(0, -900, 0), _rp)
  return r and r.Position.Y or 0, r and r.Material
end
-- a frame standing on the ground at plan (x, z), its FRONT (-Z) turned toward plan point (fx, fz)
local function base(x, z, fx, fz, y)
  local p = W(x, z, y or gy(x, z))
  return CFrame.lookAt(p, W(fx, fz, p.Y))
end
local DIR = { N = { 0, 1 }, S = { 0, -1 }, E = { 1, 0 }, W = { -1, 0 } }
-- the frame of a plot: centre of its footprint on the ground, front turned the way the plot faces
local function plotCF(p, y) local d = DIR[p.face]; return base(p.x, p.z, p.x + d[1], p.z + d[2], y) end
-- boards and trim of the town: white, mint, butter, sky blue; slate roofs; pale stone
local white, mint, butter, sky, cream = C(238, 236, 226), C(186, 216, 196), C(240, 224, 168), C(172, 204, 226), C(226, 218, 196)
local slate, stone, stoneDark, wood, woodDark, iron, brass = C(84, 90, 102), C(186, 180, 168), C(120, 116, 110), C(150, 112, 74), C(84, 60, 42), C(40, 42, 48), C(196, 158, 80)
