-- Bold faces for this video: each eye (with its brow) and the mouth lies on its own plate on the head's curve (scene-match). F.add(rig, look), F.set(rig, "shock")
local F = {} local RGB, V2, rad = Color3.fromRGB, Vector2.new, math.rad
local INK, WHITE, RED, TONGUE = RGB(44, 26, 22), RGB(255, 255, 255), RGB(120, 24, 28), RGB(226, 92, 92)
local PX, U = 500, 500 / .8                                             -- canvas, and pixels per head width
local function fr(g, x, y, w, h, col, rot, cor, z) local f = Instance.new("Frame") f.AnchorPoint = V2(.5, .5) f.Position = UDim2.fromOffset(x, y) f.Size = UDim2.fromOffset(w, h)
	f.BackgroundColor3 = col f.BorderSizePixel = 0 f.Rotation = rot or 0 f.ZIndex = z or 1 f.Parent = g if cor then local c = Instance.new("UICorner") c.CornerRadius = UDim.new(0, cor) c.Parent = f end return f end
local function line(g, p, th, col, z) for i = 1, #p - 1 do local a, b = p[i], p[i + 1] local dx, dy = b[1] - a[1], b[2] - a[2] fr(g, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, math.sqrt(dx * dx + dy * dy) + th * .96, th, col, math.deg(math.atan2(dy, dx)), th / 2, z) end end
local function arc(g, cx, cy, w, h, th, col, z) local p = {} for i = 0, 12 do local u = i / 12 * 2 - 1 p[i + 1] = { cx + u * w / 2, cy + h * (1 - u * u) } end line(g, p, th, col, z) end
-- eye = {kind, width, height, look x, look y}; brow = {height over the eye, inner end up (deg)}; mouth = {kind, width, height}; all in head widths
F.SETS = {
	calm = { eye = { "dot", .125, .17 }, brow = { .15, 0 }, mouth = { "line", .2, .02 } }, happy = { eye = { "dot", .125, .17 }, brow = { .17, 4 }, mouth = { "line", .28, .09 } },
	blink = { eye = { "shut", .16, .03 }, brow = { .13, 0 }, mouth = { "line", .2, .02 } }, grin = { eye = { "dot", .125, .17 }, brow = { .18, 6 }, mouth = { "open", .36, .17 } },
	laugh = { eye = { "shut", .18, -.06 }, brow = { .17, 6 }, mouth = { "open", .36, .21 } }, shock = { eye = { "wide", .25, .27 }, brow = { .22, 8 }, mouth = { "oh", .15, .19 } },
	guilty = { eye = { "wide", .22, .2, .05, .01 }, brow = { .16, 20 }, mouth = { "teeth", .3, .1 } }, worried = { eye = { "dot", .12, .15 }, brow = { .15, 22 }, mouth = { "line", .22, -.05 } },
	sad = { eye = { "dot", .13, .13 }, brow = { .13, 26 }, mouth = { "line", .24, -.08 } }, angry = { eye = { "dot", .125, .13 }, brow = { .1, -22 }, mouth = { "teeth", .28, .11 } },
	smug = { eye = { "half", .14, .16 }, brow = { .13, -6 }, mouth = { "line", .26, .06 } }, chew = { eye = { "dot", .125, .17 }, brow = { .15, 0 }, mouth = { "oh", .14, .07 } },
}
function F.add(rig, o) o = o or {}
	for _, c in rig:GetChildren() do if c.Name == "FacePlate" then c:Destroy() end end
	local H = rig.Head local W = (o.width or 1.2) * (o.k or 1) local r = W / 2 local hair, up, ex = o.brow or INK, o.up or .02, .145
	local function plate(x, y) local p = Instance.new("Part") p.Name = "FacePlate" p.Size = Vector3.new(.8 * W, .8 * W, .02) p.Transparency = 1 p.CanCollide = false p.CanQuery = false p.Massless = true p.CastShadow = false
		local w = Instance.new("Weld") w.Part0 = H w.Part1 = p w.C0 = CFrame.new(0, y * W, 0) * CFrame.Angles(0, -math.asin(x / .5), 0) * CFrame.new(0, 0, -r - .014) w.Parent = p p.Parent = rig
		return function(n) local g = Instance.new("SurfaceGui") g.Name = n g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = V2(PX, PX) g.LightInfluence = 1 g.ZOffset = .02 g.Enabled = n == "calm" g.Parent = p return g end end
	for _, s in { -1, 1 } do local new = plate(s * ex, up + .06)
		for n, S in F.SETS do local g, e, b = new(n), S.eye, S.brow local w, h, c = e[2] * U, e[3] * U, PX / 2
			if e[1] == "dot" then fr(g, c, c, w, h, INK, 0, w / 2) fr(g, c - w * .16, c - h * .22, w * .3, w * .3, WHITE, 0, w, 2)
			elseif e[1] == "shut" then arc(g, c, c, w, h, .04 * U, INK)
			elseif e[1] == "wide" then fr(g, c, c, w + .035 * U, h + .035 * U, INK, 0, w) fr(g, c, c, w, h, WHITE, 0, w / 2, 2) fr(g, c - (e[4] or 0) * U, c + (e[5] or 0) * U, .075 * U, .09 * U, INK, 0, .04 * U, 3)
			else fr(g, c, c + h * .18, w, h * .64, INK, 0, w * .3) line(g, { { c - w * .72, c - h * .16 }, { c + w * .72, c - h * .16 } }, .035 * U, INK, 2) fr(g, c - w * .16, c + h * .08, w * .26, w * .26, WHITE, 0, w, 3) end
			-- on the plate +x is the viewer's right; the inner end is toward the nose
			local inner, a, L = -s, rad(b[2]), .1 * U local by = c - (b[1] + e[3] * .1) * U line(g, { { c + inner * L * math.cos(a), by - L * math.sin(a) }, { c - inner * L * math.cos(a), by + L * math.sin(a) } }, .05 * U, hair, 4) end end
	local new = plate(0, up - .17)
	for n, S in F.SETS do local g, m, c = new(n), S.mouth, PX / 2 local w, h = m[2] * U, m[3] * U
		if m[1] == "line" then arc(g, c, c - h / 2, w, h, .042 * U, INK)
		elseif m[1] == "oh" then fr(g, c, c, w, h, INK, 0, w / 2) fr(g, c, c + h * .08, w * .66, h * .62, RED, 0, w / 2, 2)
		elseif m[1] == "teeth" then fr(g, c, c, w, h, INK, 0, h * .4) fr(g, c, c, w * .88, h * .66, WHITE, 0, h * .25, 2) for i = -1, 1 do fr(g, c + i * w * .22, c, 5, h * .66, INK, 0, nil, 3) end
		else local q = fr(g, c, c, w, h, INK, 0, h * .5) fr(g, c, c - h * .3, w, h * .4, INK, 0, h * .1) fr(g, c, c - h * .3, w * .84, h * .2, WHITE, 0, h * .08, 2) fr(g, c, c + h * .26, w * .5, h * .3, TONGUE, 0, h * .15, 2) end end
	rig:SetAttribute("Face", "calm") end
function F.set(rig, n) assert(F.SETS[n], "no face called " .. tostring(n)) for _, p in rig:GetChildren() do if p.Name == "FacePlate" then for _, g in p:GetChildren() do if g:IsA("SurfaceGui") then g.Enabled = g.Name == n end end end end rig:SetAttribute("Face", n) end
return F
