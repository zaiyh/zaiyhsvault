-- The timeline the vault's checks and recorder read. Written by sync.py; the line below changes whenever a scene file does.
-- FILES 067c0c7bfecf
local SS, M, BUILT = game.ServerStorage, { view = {} }, nil
local LIST = { { "s1", "Opening", "GARAGE", 57 }, { "s2", "Opening", "GARAGE", 40 }, { "s3", "Opening", "GARAGE", 48 }, { "s4", "Show4", "SQUARE", 34 }, { "s5", "Show4", "SQUARE", 31 }, { "s6", "Show4", "SQUARE", 37 }, { "s7", "Show4", "SQUARE", 39 }, { "s8", "Show4", "SQUARE", 20 }, { "s9", "Garage2", "GARAGE", 32 }, { "s10", "Garage2", "GARAGE", 55 },
	{ "s11", "Home", "GARAGE", 20 }, { "s12", "Home", "LIVING", 22 }, { "s13", "Home", "LIVING", 23 }, { "s14", "Home", "LIVING", 30 }, { "s15", "Home", "LIVING", 16 }, { "s16", "Home", "LIVING", 27 }, { "s17", "Giant", "SQUARE", 31 }, { "s18", "Giant", "SQUARE", 31 }, { "s19", "Giant", "SQUARE", 28 }, { "s20", "Giant", "SQUARE", 39 }, { "s21", "Home", "LIVING", 38 }, { "s22", "Home", "LIVING", 38 }, { "s23", "Giant", "SQUARE", 23 }, { "s24", "Giant", "SQUARE", 24 }, { "s25", "Giant", "SQUARE", 38 }, { "s26", "Giant", "SQUARE", 29 }, { "s27", "Giant", "SQUARE", 25 }, { "s28", "Giant", "SQUARE", 31 }, { "s29", "Hilltop", "HILL", 22 }, { "s30", "Hilltop", "HILL", 22 }, { "s31", "Giant", "SQUARE", 39 }, { "s32", "Hilltop", "HILL", 36 }, { "s33", "Hilltop", "HILL", 29 }, { "s34", "Hilltop", "HILL", 51 }, { "s35", "Giant", "SQUARE", 24 }, { "s36", "Giant", "SQUARE", 18 }, { "s37", "Giant", "SQUARE", 24 }, { "s38", "Hilltop", "SQUARE", 40 }, { "s39", "Giant", "SQUARE", 48 }, { "s40", "Home", "LIVING", 38 }, { "s41", "Giant", "SQUARE", 33 }, { "s42", "Home", "LIVING", 51 } }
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
