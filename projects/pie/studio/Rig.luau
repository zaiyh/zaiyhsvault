-- Posing for R6 in plain angles. j(rig, "RA", forward, out, twist) in degrees, about the joint, in the torso's own axes (forward +, out +); neck = up +, left +, tilt; at(rig, cf) places the root.
local R, A, CF, rad = {}, CFrame.Angles, CFrame.new, math.rad
local N = { RA = "Right Shoulder", LA = "Left Shoulder", RL = "Right Hip", LL = "Left Hip", NK = "Neck" }
function R.j(r, k, f, o, t) local m = r.Torso[N[k]] local b = m:GetAttribute("Base") if not b then b = m.C0 m:SetAttribute("Base", b) end
	local s = (k == "LA" or k == "LL") and -1 or 1 local rot = k == "NK" and A(0, rad(o or 0), 0) * A(rad(f or 0), 0, 0) * A(0, 0, rad(t or 0)) or A(rad(f or 0), 0, 0) * A(0, 0, s * rad(o or 0)) * A(0, rad(t or 0), 0)
	m.C0 = CF(b.Position) * rot * b.Rotation end
function R.at(r, cf) r.HumanoidRootPart.CFrame = cf if cf.Position.Y < -500 and r:FindFirstChild("Left Leg") then for _, q in { "RA", "LA", "RL", "LL", "NK" } do R.j(r, q, 0, 0) end end end   -- parked people go back to a plain stance, so no pose leaks from one shot into the next
function R.sm(a, b, t) local u = math.clamp((t - a) / (b - a), 0, 1) return u * u * (3 - 2 * u) end
function R.bump(a, b, c, t) return R.sm(a, b, t) * (1 - R.sm(b, c, t)) end
function R.out(a, b, t) return 1 - (1 - math.clamp((t - a) / (b - a), 0, 1)) ^ 3 end
function R.hit(t0, t) if t < t0 then return 0 end local h = t - t0 return math.exp(-5 * h) * math.cos(16 * h) end   -- jolt, overshoot, settle
function R.cam(p, look, fov, roll) local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = fov local cf = CFrame.lookAt(p, look) * A(0, 0, rad(roll or 0)) c.CFrame = cf c.Focus = cf * CF(0, 0, -8) end   -- without Focus the edit camera re-aims at the old one and drops the roll
-- people in workspace.Actors, everything else in workspace.ShotProps (where the vault's checks look); R.g finds either by name
function R.stage() local out = {} for _, n in { "Actors", "ShotProps" } do local o = workspace:FindFirstChild(n) or Instance.new("Folder") o.Name = n o:ClearAllChildren() o.Parent = workspace table.insert(out, o) end return out[1], out[2] end
R.g = setmetatable({}, { __index = function(_, k) return workspace.Actors:FindFirstChild(k) or workspace.ShotProps:FindFirstChild(k) end })
-- a printed banknote: border, a round seal and a number, on both big faces
function R.print(p) for _, f in { Enum.NormalId.Top, Enum.NormalId.Bottom } do local g = Instance.new("SurfaceGui") g.Face = f g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = Vector2.new(210, 112) g.LightInfluence = 1 g.Parent = p local ink = Color3.fromRGB(38, 84, 52)
	local b = Instance.new("Frame") b.BackgroundTransparency = 1 b.Size = UDim2.new(1, -20, 1, -20) b.Position = UDim2.fromOffset(10, 10) b.Parent = g local s = Instance.new("UIStroke") s.Thickness = 5 s.Color = ink s.Parent = b
	local o = Instance.new("Frame") o.Size = UDim2.fromOffset(66, 66) o.AnchorPoint = Vector2.new(.5, .5) o.Position = UDim2.fromScale(.5, .5) o.BackgroundColor3 = ink o.Parent = g local c = Instance.new("UICorner") c.CornerRadius = UDim.new(1, 0) c.Parent = o
	for i, x in { .5, .16, .84 } do local l = Instance.new("TextLabel") l.BackgroundTransparency = 1 l.AnchorPoint = Vector2.new(.5, .5) l.Size = UDim2.fromOffset(i == 1 and 60 or 44, i == 1 and 60 or 40) l.Position = UDim2.fromScale(x, .5) l.Text = i == 1 and "$" or "10" l.TextScaled = true l.Font = Enum.Font.GothamBlack l.TextColor3 = i == 1 and Color3.fromRGB(206, 232, 190) or ink l.Parent = g end end end
-- put an arm's end on a world point: searches lift and spread, returns the gap in studs and what is still missing. Works on a scaled rig
function R.reach(r, k, p) local s = k == "LA" and -1 or 1 local u = r:GetScale() local root = r.HumanoidRootPart.CFrame local best, bf, bo, be = 1e9, 0, 0, p
	local function try(f, o) local rot = A(rad(f), 0, 0) * A(0, 0, s * rad(o)) local e = root * ((Vector3.new(s, .5, 0) + rot * Vector3.new(s * .5, -1.5, 0)) * u) local d = (e - p).Magnitude if d < best then best, bf, bo, be = d, f, o, e end end
	for f = -20, 180, 10 do for o = -70, 70, 10 do try(f, o) end end for _, st in { 4, 1.5, .5 } do local f0, o0 = bf, bo for i = -3, 3 do for j = -3, 3 do try(f0 + i * st, o0 + j * st) end end end
	R.j(r, k, bf, bo) return best, p - be end
-- ground(rig, hop, set): after posing, the lowest corner of the lower foot goes to hop studs above what is under it in that set. floor = true only lifts a sunk foot, never lowers
function R.ground(r, hop, set, floor) local P = RaycastParams.new() P.FilterType = Enum.RaycastFilterType.Include P.FilterDescendantsInstances = { set } local gap = 1e9 for _, n in { "Left Leg", "Right Leg" } do local l = r[n] local s = l.Size / 2 for _, x in { -1, 1 } do for _, z in { -1, 1 } do local w = (l.CFrame * CFrame.new(s.X * x * .9, -s.Y, s.Z * z * .9)).Position local h = workspace:Raycast(w + Vector3.new(0, 2, 0), Vector3.new(0, -12, 0), P) if h then gap = math.min(gap, w.Y - h.Position.Y) end end end end
	if gap < 1e8 and not (floor and gap >= hop) then r.HumanoidRootPart.CFrame += Vector3.new(0, hop - gap, 0) end end
-- the run (zaiyh 2026-12-29: "more fluid ... kicking his feet"), timed on Gneef's: lab/reports/gneef-camera.md "His run". One left-right cycle is 12 frames; big poses held 2-3 frames, then a snap through the middle;
-- the back leg kicks up almost level, the front knee side reaches less; arms near level and one frame late; the body leans in, drops on the landing, and the wide legs lift the feet between. Ground speed fits the stride, so feet grip.
-- run(rig, ground CFrame facing the way he goes (-Z), t, { k = share of full power, RA / LA = { up, out } keeps that arm for carrying }). R.RUN = studs a second for a scale 1 body
R.RUN, R.CYCLE = 16, .4
function R.run(r, cf, t, q) q = q or {} local k, p = r:GetScale(), q.k or 1 local w = t / R.CYCLE * 2 * math.pi
	local function hold(x) local s = math.sin(x) return math.sign(s) * math.abs(s) ^ .62 end local function leg(x) local s = hold(x) return (s > 0 and 42 * s or 74 * s) * p end
	local a, late = hold(w), hold(w - .5) local fly, land = math.abs(math.sin(w)) ^ 1.4, math.abs(math.cos(w)) ^ 3 local lean = 17 * p
	R.at(r, cf * CF(0, (3 - .10 * land * p + .02 * fly * p) * k, 0) * A(0, rad(-9 * a * p), 0) * A(rad(-lean), 0, rad(3 * a * p)))
	R.j(r, "RL", leg(w) + lean * .55, 0) R.j(r, "LL", leg(w + math.pi) + lean * .55, 0) if q.RA then R.j(r, "RA", q.RA[1] + 5 * land, q.RA[2]) else R.j(r, "RA", -78 * late * p + 8, 6) end if q.LA then R.j(r, "LA", q.LA[1] + 5 * land, q.LA[2]) else R.j(r, "LA", 78 * late * p + 8, 6) end
	R.j(r, "NK", lean * .75 - 4 * land, 9 * a * p, -2 * a * p) return a, land end
return R
