-- Bolt on his own in the square, front, three-quarter and back: for judging the suit
local SS = game.ServerStorage local Rig = require(SS.Rig:Clone()) local Mood = require(SS.Mood:Clone()) local S = {} local r
function S.build() local g = Rig.stage() r = SS.Cast.Ray:Clone() r.Parent = workspace.Actors r.HumanoidRootPart.Anchored = true require(SS.Faces:Clone()).set(r, "grin") for _, f in Mood do if type(f) == "function" then S.f = f end end return #r:GetDescendants() end
function S.pose(_, t) local a = t * math.pi r.HumanoidRootPart.CFrame = CFrame.new(0, 3, 1000) * CFrame.Angles(0, a, 0) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 30 c.CFrame = CFrame.lookAt(Vector3.new(0, 3.4, 987.5), Vector3.new(0, 2.8, 1000)) end
return S
