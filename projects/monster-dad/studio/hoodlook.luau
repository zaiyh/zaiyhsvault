-- the boy in the suit with the head as a hood: front, three-quarter, side, back
local SS = game.ServerStorage local S = {} local r
function S.build() require(SS.Mood:Clone()).set("SQUARE") require(SS.Rig:Clone()).stage() local U, F = require(SS.Suit:Clone()), require(SS.Faces:Clone()) r = SS.Cast.Boy:Clone() r.Parent = workspace.Actors r.HumanoidRootPart.Anchored = true U.wear(r, false, .82) U.hood(r, .2, .26, 22) local d = SS.Cast.T4:Clone() d.Parent = workspace.Actors d.HumanoidRootPart.Anchored = true d.HumanoidRootPart.CFrame = CFrame.new(-2.9, 3, 1001.5) F.set(r, "shock") return #r:GetDescendants() end
function S.pose(_, t) r.HumanoidRootPart.CFrame = CFrame.new(.6, 2.3, 1000) * CFrame.Angles(0, math.rad(t * 100), 0) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 34 c.CFrame = CFrame.lookAt(Vector3.new(-.6, 3.2, 986), Vector3.new(-.6, 2.8, 1000)) end
return S
