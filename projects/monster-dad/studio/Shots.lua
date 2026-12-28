-- The timeline the vault's checks and recorder read. Written by sync.py; the line below changes whenever a scene file does.
-- FILES 45e9e41d02c9
local SS, M, BUILT = game.ServerStorage, { view = {} }, nil
local LIST = { { "s1", "Opening", "GARAGE", 57 }, { "s2", "Opening", "GARAGE", 40 }, { "s3", "Opening", "GARAGE", 48 }, { "s4", "Show4", "SQUARE", 34 }, { "s5", "Show4", "SQUARE", 31 }, { "s6", "Show4", "SQUARE", 37 }, { "s7", "Show4", "SQUARE", 39 }, { "s8", "Show4", "SQUARE", 20 }, { "s9", "Garage2", "GARAGE", 32 }, { "s10", "Garage2", "GARAGE", 55 } }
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
