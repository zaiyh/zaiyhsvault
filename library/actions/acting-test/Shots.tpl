-- FILES %s
local M, S, BUILT = { view = {} }, nil, false
local LIST = { { "m1", 64 }, { "m2", 23 }, { "m3", 32 }, { "m4", 58 }, { "m5", 29 }, { "m6", 56 } } local N = 0 for _, q in LIST do q[3] = N N += q[2] end
for _, n in { "Actors", "ShotProps" } do local f = workspace:FindFirstChild(n) or Instance.new("Folder") f.Name = n f.Parent = workspace end M.ACTORS, M.PROPS = workspace.Actors, workspace.ShotProps
function M.count() return N end
function M.cuts() local r = {} for _, q in LIST do table.insert(r, q[1] .. " " .. q[3]) end return table.concat(r, "\n") end
function M.mids(u) local r = {} for _, q in LIST do table.insert(r, q[3] + math.floor((q[2] - 1) * u)) end return table.concat(r, ",") end
function M.frame(i, up) local q for _, x in LIST do if i >= x[3] then q = x end end if not BUILT then S = require(game.ServerStorage.ActShots:Clone()) S.build() BUILT = true end S.pose(q[1], (i - q[3]) / 30)
	M.ACTORS, M.PROPS = workspace.Actors, workspace.ShotProps local c = workspace.CurrentCamera M.view.cf, M.view.vfov = c.CFrame, c.FieldOfView if not up then c.CFrame = c.CFrame * CFrame.Angles(0, 0, math.rad(90)) end return i .. " " .. q[1] end
function M.say() local r = {} for k, v in S.say do r[#r + 1] = k .. string.char(32) .. tostring(math.round(v * 100) / 100) end return table.concat(r, ", ") end
function M.finish() for _, n in { "Actors", "ShotProps" } do local f = workspace:FindFirstChild(n) if f then f:ClearAllChildren() end end BUILT = false workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed end
return M
