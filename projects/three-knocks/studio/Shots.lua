-- The timeline the vault's checks and recorder read. Written by sync.py from shots_head.lua.txt: never edit Shots.lua by hand. The line below changes whenever a scene file does.
-- FILES f4d440bb0811
local SS, M, BUILT = game.ServerStorage, { view = {} }, nil
local LIST = { { "s1", "Rough1", "SET_PORCH", 35 }, { "s2", "Rough1", "SET_PORCH", 61 }, { "s3", "Rough1", "SET_HOME", 33 }, { "s4", "Rough1", "SET_HOME", 13 }, { "s5", "Rough1", "SET_PORCH", 49 }, { "s6", "Rough1", "SET_CLASS", 42 }, { "s7", "Rough1", "SET_CLASS", 34 }, { "s8", "Rough1", "SET_CLASS", 41 }, { "s9", "Rough1", "SET_CLASS", 31 }, { "s10", "Rough1", "SET_HOME", 47 }, { "s11", "Rough1", "SET_HOME", 69 }, { "s12", "Rough1", "SET_HOME", 32 }, { "s13", "Rough1", "SET_HOME", 41 }, { "s14", "Rough1", "SET_HOME", 28 }, { "s15", "Rough1", "SET_ROOMS", 43 }, { "s16", "Rough1", "SET_HOME", 50 }, { "s17", "Rough1", "SET_ROOMS", 19 }, { "s18", "Rough1", "SET_HOME", 45 } }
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
