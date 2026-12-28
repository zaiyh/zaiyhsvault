-- Posing for R6 in plain angles. j(rig, "RA", forward, out, twist) in degrees, about the joint, in the torso's own axes (forward +, out +); neck = up +, left +, tilt; at(rig, cf) places the root.
local R, A, CF, rad = {}, CFrame.Angles, CFrame.new, math.rad
local N = { RA = "Right Shoulder", LA = "Left Shoulder", RL = "Right Hip", LL = "Left Hip", NK = "Neck" }
function R.j(r, k, f, o, t) local m = r.Torso[N[k]] local b = m:GetAttribute("Base") if not b then b = m.C0 m:SetAttribute("Base", b) end
	local s = (k == "LA" or k == "LL") and -1 or 1 local rot = k == "NK" and A(0, rad(o or 0), 0) * A(rad(f or 0), 0, 0) * A(0, 0, rad(t or 0)) or A(rad(f or 0), 0, 0) * A(0, 0, s * rad(o or 0)) * A(0, rad(t or 0), 0)
	m.C0 = CF(b.Position) * rot * b.Rotation end
function R.at(r, cf) r.HumanoidRootPart.CFrame = cf end
function R.sm(a, b, t) local u = math.clamp((t - a) / (b - a), 0, 1) return u * u * (3 - 2 * u) end
function R.out(a, b, t) return 1 - (1 - math.clamp((t - a) / (b - a), 0, 1)) ^ 3 end
function R.hit(t0, t) if t < t0 then return 0 end local h = t - t0 return math.exp(-5 * h) * math.cos(16 * h) end   -- jolt, overshoot, settle
function R.cam(p, look, fov, roll) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = fov local cf = CFrame.lookAt(p, look) * A(0, 0, rad(roll or 0)) c.CFrame = cf c.Focus = cf * CF(0, 0, -8) end   -- without Focus the edit camera re-aims at the old one and drops the roll
-- people in workspace.Actors, everything else in workspace.ShotProps (where the vault's checks look); R.g finds either by name
function R.stage() local out = {} for _, n in { "Actors", "ShotProps" } do local o = workspace:FindFirstChild(n) or Instance.new("Folder") o.Name = n o:ClearAllChildren() o.Parent = workspace table.insert(out, o) end return out[1], out[2] end
R.g = setmetatable({}, { __index = function(_, k) return workspace.Actors:FindFirstChild(k) or workspace.ShotProps:FindFirstChild(k) end })
return R
