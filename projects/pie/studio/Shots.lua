-- The timeline the vault's checks and recorder read. Written by sync.py; the line below changes whenever a scene file does.
-- FILES 8a5df1cdb4dd
local SS, M, BUILT = game.ServerStorage, { view = {} }, nil
local LIST = { { "s1", "Opening", "SET_KITCHEN", 38 }, { "s2", "Opening", "SET_KITCHEN", 28 }, { "s3", "Opening", "SET_BANK", 31 }, { "s4", "Opening", "SET_KITCHEN", 23 }, { "s5", "Opening", "SET_BANK", 30 }, { "s6", "Opening", "SET_KITCHEN", 28 }, { "s7", "Opening", "SET_OVEN", 52 }, { "s8", "Opening", "SET_OVEN", 27 }, { "s9", "Opening", "SET_KITCHEN", 23 }, { "s10", "Opening", "SET_KITCHEN", 24 }, { "s11", "Opening", "SET_KITCHEN", 56 }, { "s12", "Opening", "SET_LANE", 26 } }
for _, n in { "Actors", "ShotProps" } do local o = workspace:FindFirstChild(n) or Instance.new("Folder") o.Name = n o.Parent = workspace end M.ACTORS, M.PROPS = workspace.Actors, workspace.ShotProps
local N = 0 for _, q in LIST do q[5] = N N += q[4] end
function M.count() return N end
function M.cuts() local o = {} for _, q in LIST do table.insert(o, q[1] .. " " .. q[5]) end return table.concat(o, "\n") end
function M.mids(u) local o = {} for _, q in LIST do table.insert(o, q[5] + math.floor((q[4] - 1) * u)) end return table.concat(o, ",") end
local scene
function M.frame(i) local q for _, x in LIST do if i >= x[5] then q = x end end
	if BUILT ~= q[2] then scene = require(SS[q[2]]:Clone()) scene.build() BUILT = q[2] end scene.pose(q[1], (i - q[5]) / 30)
	M.ACTORS, M.PROPS = workspace.Actors, workspace.ShotProps local c = workspace.CurrentCamera M.view.cf, M.view.vfov = c.CFrame, c.FieldOfView c.CFrame = c.CFrame * CFrame.Angles(0, 0, math.rad(90))
	return i .. " " .. q[1] .. " set=" .. q[3] end
function M.finish() for _, n in { "Actors", "ShotProps" } do local o = workspace:FindFirstChild(n) if o then o:ClearAllChildren() end end BUILT = nil workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed end
return M
