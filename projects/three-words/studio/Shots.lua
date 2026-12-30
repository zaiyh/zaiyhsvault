-- The timeline the vault's checks and recorder read. Written by sync.py; the line below changes whenever a scene file does.
-- FILES 2b8ed3361f02
local SS, M, BUILT = game.ServerStorage, { view = {} }, nil
local LIST = { { "s1", "Opening", "SET_STREET", 29 }, { "s2", "Opening", "SET_STREET", 35 }, { "s3", "Opening", "SET_STREET", 37 }, { "s4", "Opening", "SET_STREET", 25 }, { "s5", "Opening", "SET_STREET", 34 }, { "s6", "Opening", "SET_STREET", 28 }, { "s7", "Opening", "SET_STREET", 32 }, { "s8", "Opening", "SET_STREET", 34 }, { "s9", "Opening", "SET_KITCHEN", 33 }, { "s10", "Opening", "SET_KITCHEN", 35 }, { "s11", "Opening", "SET_KITCHEN", 55 }, { "s12", "School", "SET_SCHOOL", 46 }, { "s13", "School", "SET_SCHOOL", 28 }, { "s14", "School", "SET_SCHOOL", 25 }, { "s15", "School", "SET_SCHOOL", 25 }, { "s16", "Birthday", "SET_KITCHEN", 26 }, { "s17", "Birthday", "SET_KITCHEN", 26 }, { "s18", "Birthday", "SET_KITCHEN", 39 }, { "s19", "Birthday", "SET_KITCHEN", 40 }, { "s20", "Birthday", "SET_KITCHEN", 24 }, { "s21", "Birthday", "SET_KITCHEN", 40 }, { "s22", "Birthday", "SET_KITCHEN", 39 }, { "s23", "Birthday", "SET_KITCHEN", 31 }, { "s24", "Lake", "SET_LAKE", 40 }, { "s25", "Lake", "SET_LAKE", 48 }, { "s26", "Lake", "SET_LAKE", 67 }, { "s27", "Lake", "SET_LAKE", 34 }, { "s28", "Lake", "SET_LAKE", 26 }, { "s29", "Hospital", "SET_HOSPITAL", 25 }, { "s30", "Hospital", "SET_HOSPITAL", 55 }, { "s31", "Hospital", "SET_HOSPITAL", 42 }, { "s32", "Hospital", "SET_HOSPITAL", 35 }, { "s33", "Hospital", "SET_HOSPITAL", 55 }, { "s34", "Hospital", "SET_HOSPITAL", 60 }, { "s35", "Lake", "SET_LAKE", 42 }, { "s36", "Lake", "SET_LAKE", 24 }, { "s37", "Lake", "SET_LAKE", 55 }, { "s38", "Lake", "SET_LAKE", 28 }, { "s39", "Lake", "SET_LAKE", 47 }, { "s40", "Lake", "SET_LAKE", 45 }, { "s41", "Lake", "SET_LAKE", 55 } }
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
