local SS = game.ServerStorage local Rig = require(SS.Rig:Clone()) local S = {} local r
function S.build() Rig.stage() r = SS.Cast.Ray:Clone() r.Parent = workspace.Actors r.HumanoidRootPart.Anchored = true require(SS.Faces:Clone()).set(r, "hero") return #r:GetDescendants() end
function S.pose(n, t) require(SS.Mood:Clone()).set("SQUARE") if n == "b" then for _, h in r:GetChildren() do if h.Name == "Hair" then h.Transparency = 1 end end end r.HumanoidRootPart.CFrame = CFrame.new(0, 3, 1000) * CFrame.Angles(0, t, 0) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 26 c.CFrame = CFrame.lookAt(Vector3.new(0, 4.4, 993.2), Vector3.new(0, 4.5, 1000)) end
return S
