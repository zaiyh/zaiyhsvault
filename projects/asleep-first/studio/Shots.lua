-- The timeline the vault's checks and recorder read. Written by sync.py; the line below changes whenever a scene file does.
-- FILES b0a424bab416
local SS, M, BUILT = game.ServerStorage, { view = {} }, nil
local LIST = { { "s1", "Rough1", "SET_STREET", 37 }, { "s2", "Rough1", "SET_OTHER", 25 }, { "s3", "Rough1", "SET_STREET", 25 }, { "s4", "Rough1", "SET_OTHER", 35 }, { "s5", "Rough1", "SET_OTHER", 25 }, { "s6", "Rough1", "SET_STREET", 40 }, { "s7", "Rough1", "SET_STREET", 29 }, { "s8", "Rough1", "SET_STREET", 42 }, { "s9", "Rough1", "SET_HOUSE", 27 }, { "s10", "Rough1", "SET_HOUSE", 19 }, { "s11", "Rough1", "SET_HOUSE", 41 }, { "s12", "Rough1", "SET_HOUSE", 42 }, { "s13", "Rough1", "SET_HOUSE", 41 }, { "s14", "Rough1", "SET_HOUSE", 39 }, { "s15", "Rough1", "SET_HOUSE", 38 }, { "s16", "Rough1", "SET_HOUSE", 32 }, { "s17", "Rough1", "SET_HOUSE", 23 }, { "s18", "Rough1", "SET_HOUSE", 47 }, { "s19", "Rough2", "SET_HOUSE", 27 }, { "s20", "Rough2", "SET_HOUSE", 35 }, { "s21", "Rough2", "SET_LOST", 22 }, { "s22", "Rough2", "SET_LOST", 30 }, { "s23", "Rough2", "SET_HOUSE", 61 }, { "s24", "Rough2", "SET_HOUSE", 35 }, { "s25", "Rough2", "SET_HOUSE", 46 }, { "s26", "Rough2", "SET_BATH", 30 }, { "s27", "Rough2", "SET_SCHOOL", 62 }, { "s28", "Rough2", "SET_SCHOOL", 40 }, { "s29", "Rough2", "SET_SCHOOL", 35 }, { "s30", "Rough2", "SET_STREET", 25 }, { "s31", "Rough2", "SET_HOUSE", 45 }, { "s32", "Rough2", "SET_HOUSE", 31 }, { "s33", "Rough2", "SET_HOUSE", 51 }, { "s34", "Rough2", "SET_HOUSE", 61 }, { "s35", "Rough2", "SET_HOUSE", 35 }, { "s36", "Rough2", "SET_HOUSE", 26 }, { "s37", "Rough2", "SET_HOUSE", 33 } }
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
