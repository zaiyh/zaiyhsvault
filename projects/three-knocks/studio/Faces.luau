-- The Old Souls study's faces (library/scene-match/example/room.luau), which zaiyh asked for by name on 2026-12-28: "we just did a new baby face... I like ones that".
-- Same ink, sizes and curves: solid ovals, one thin curved mouth, ^ ^ for laughing, red open mouth. New feelings use the same marks; a short brow arc only where the feeling needs one.
-- F.add(rig, opts), F.set(rig, "shock"). Each eye and the mouth lies on its own plate on the head's curve.
local F = {} local RGB, V2 = Color3.fromRGB, Vector2.new
local D, RED = RGB(58, 30, 22), RGB(150, 66, 70) local PX, U, c = 500, 500 / .8, 250
local function fr(g, x, y, w, h, col, rot, cor, z) local f = Instance.new("Frame") f.AnchorPoint = V2(.5, .5) f.Position = UDim2.fromOffset(x, y) f.Size = UDim2.fromOffset(w, h) f.BackgroundColor3 = col f.BorderSizePixel = 0 f.Rotation = rot or 0 f.ZIndex = z or 1 f.Parent = g
	if cor then local k = Instance.new("UICorner") k.CornerRadius = UDim.new(0, cor) k.Parent = f end return f end
local function line(g, p, th, z) for i = 1, #p - 1 do local a, b = p[i], p[i + 1] local dx, dy = b[1] - a[1], b[2] - a[2] fr(g, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, math.sqrt(dx * dx + dy * dy) + th * .96, th, D, math.deg(math.atan2(dy, dx)), th / 2, z) end end
local function arc(g, x, y, w, h, th) local p = {} for i = 0, 12 do local u = i / 12 * 2 - 1 p[i + 1] = { x + u * w / 2, y + h * (1 - u * u) } end line(g, p, th) end
-- eyes: draw(g, inner) where inner = the side toward the nose (+1 or -1); sizes in head widths
local function oval(w, h, dx, dy) return function(g) fr(g, c + (dx or 0) * U, c + (dy or 0) * U, w * U, h * U, D, 0, w * U / 2) end end
local function brow(eye, lift, inner_up) return function(g, s) eye(g, s) line(g, { { c + s * .075 * U, c - (lift + inner_up) * U }, { c - s * .075 * U, c - (lift - inner_up) * U } }, .03 * U) end end
local OPEN, BIG, TINY = oval(.125, .17), oval(.15, .205), oval(.085, .1)
local function shut(g) arc(g, c, c, .17 * U, -.06 * U, .036 * U) end local function low(g) arc(g, c, c, .17 * U, .05 * U, .036 * U) end
local function hat(g) line(g, { { c - .1 * U, c + .055 * U }, { c, c - .06 * U }, { c + .1 * U, c + .055 * U } }, .05 * U) end
local function half(g) fr(g, c, c + .03 * U, .13 * U, .1 * U, D, 0, .05 * U) line(g, { { c - .085 * U, c - .025 * U }, { c + .085 * U, c - .025 * U } }, .036 * U) end
-- mouths
local function curve(w, h) return function(g) arc(g, c, c + (h < 0 and .06 or 0) * U, w * U, h * U, .036 * U) end end
local function oh(w, h) return function(g) fr(g, c, c + .03 * U, w * U, h * U, D, 0, math.min(w, h) * U / 2) fr(g, c, c + .035 * U, w * .67 * U, h * .62 * U, RED, 0, math.min(w, h) * .3 * U, 2) end end
local function open(k) return function(g) local function b(col, w, h, z) fr(g, c, c + .03 * U, w * U, h * U, col, 0, h * U * .48, z) fr(g, c, c + (.03 - h * .25) * U, w * U, h * .5 * U, col, 0, h * U * .16, z) end b(D, .34 * k, .19 * k, 1) b(RED, .26 * k, .115 * k, 2) end end
local function wavy(g) local p = {} for i = 0, 16 do p[i + 1] = { c + (i / 16 - .5) * .24 * U, c + .03 * U + math.sin(i / 16 * 4 * math.pi) * .02 * U } end line(g, p, .036 * U) end
-- pie: wide white eyes, dark rings under tired eyes, a mouth opened to bite, cheeks full
local WHITE, RING = RGB(255, 253, 246), RGB(150, 96, 112)
local function wide(k) return function(g) fr(g, c, c, .235 * U, .27 * U, D, 0, .12 * U) fr(g, c, c, .2 * U, .235 * U, WHITE, 0, .1 * U, 2) fr(g, c, c + .005 * U, k * U, k * 1.25 * U, D, 0, k * U / 2, 3) end end
local function ring(eye, y) return function(g, s) eye(g, s) for i = 0, 8 do local u = i / 8 * 2 - 1 fr(g, c + u * .085 * U, c + (y or .125) * U + .03 * U * (1 - u * u), .036 * U, .026 * U, RING, 0, .013 * U) end end end
local function yell(w, h) return function(g) fr(g, c, c + .05 * U, w * U, h * U, D, 0, math.min(w, h) * U * .46) fr(g, c, c + .075 * U, w * .72 * U, h * .6 * U, RED, 0, math.min(w, h) * .28 * U, 2) end end
local function cheeks(k, m) return function(g) m(g) for _, s in { -1, 1 } do local p = {} for i = 0, 8 do local a = (i / 8 - .5) * 2.2 p[i + 1] = { c + s * (.13 + k + .05 * math.cos(a)) * U, c + (.02 + .085 * math.sin(a)) * U } end line(g, p, .028 * U) end end end
local full = cheeks(0, function(g) arc(g, c, c + .02 * U, .12 * U, .025 * U, .036 * U) end)
-- the robber: a black mask strip under white eyes, the two plates meet over the nose
local MASK = RGB(26, 22, 28) local function mask(k) return function(g, s) fr(g, c - s * .1 * U, c + .005 * U, .52 * U, .31 * U, MASK, 0, .09 * U) fr(g, c, c, .2 * U, .235 * U, WHITE, 0, .1 * U, 2) fr(g, c, c + .005 * U, k * U, k * 1.25 * U, D, 0, k * U / 2, 3) end end
-- three words: a full cry-out (Dad's last words, Mum's scream), brows up in fear, teeth, a deep mouth; cry = the same at half size for the frames between
local function cryout(w, h) return function(g) fr(g, c, c + .07 * U, w * U, h * U, D, 0, w * U * .46) fr(g, c, c + (.07 + h * .2) * U, w * .7 * U, h * .42 * U, RED, 0, w * .3 * U, 2) fr(g, c, c + (.07 - h * .36) * U, w * .56 * U, h * .13 * U, WHITE, 0, .02 * U, 3) end end
-- tears: four fat blue beads running down from the outer half of each eye
local function wet(eye) return function(g, s) eye(g, s) for i, q in { { -.035, .12, .055 }, { -.055, .18, .066 }, { -.06, .245, .058 }, { -.052, .31, .046 } } do fr(g, c + s * q[1] * U, c + q[2] * U, q[3] * U, q[3] * 1.2 * U, RGB(96, 176, 240), 0, q[3] * U / 2, 4) fr(g, c + (s * q[1] - .008) * U, c + (q[2] - .01) * U, q[3] * .34 * U, q[3] * .4 * U, WHITE, 0, q[3] * U / 5, 5) end end end
F.SETS = {
	weepyell = { wet(brow(BIG, .16, .045)), cryout(.32, .3) }, weepcry = { wet(brow(OPEN, .15, .045)), cryout(.24, .2) }, weep = { wet(brow(oval(.125, .14), .13, .04)), curve(.24, -.08) }, weeptalk = { wet(brow(OPEN, .13, .04)), oh(.18, .13) },
	yell = { brow(BIG, .16, .045), cryout(.32, .3) }, cry = { brow(OPEN, .15, .045), cryout(.24, .2) },
	robber = { mask(.08), oh(.15, .13) }, robber2 = { mask(.08), wavy }, chew1 = { OPEN, function(g) full(g) end }, chew2 = { OPEN, cheeks(.022, function(g) arc(g, c, c + .045 * U, .1 * U, .012 * U, .036 * U) end) }, fullblink = { low, full }, relief = { OPEN, curve(.26, .1) }, sag = { brow(half, .13, .035), curve(.2, -.05) },
	bite = { OPEN, yell(.27, .27) }, full = { OPEN, full }, fullwide = { wide(.085), full }, wide = { wide(.085), oh(.1, .1) }, terror = { brow(ring(wide(.07), .175), .2, .03), wavy }, scared = { brow(ring(OPEN), .13, .04), curve(.2, -.06) }, tired = { ring(half), curve(.16, -.02) },
	hopeful = { brow(OPEN, .135, .02), curve(.24, .06) }, delight = { hat, open(1.05) }, talk = { OPEN, oh(.17, .13) }, blank = { OPEN, curve(.22, .06) }, prim = { low, curve(.12, .02) },
	calm = { OPEN, curve(.2, .03) }, happy = { OPEN, curve(.25, .085) }, blink = { shut, curve(.25, .085) }, blinkflat = { low, curve(.18, .015) }, laugh = { hat, open(1) }, grin = { OPEN, open(1) }, roar = { brow(oval(.125, .14), .1, -.045), open(1.15) }, hero = { OPEN, function(g) open(1.05)(g) fr(g, c, c - .012 * U, .25 * U, .045 * U, RGB(255, 252, 240), 0, .012 * U, 3) end }, shock = { brow(BIG, .16, 0), oh(.17, .2) },
	guilty = { brow(OPEN, .118, .035), wavy }, guiltyside = { brow(oval(.125, .17, -.05), .118, .035), wavy }, whisper = { brow(OPEN, .118, .035), oh(.14, .11) }, whisper2 = { brow(OPEN, .118, .035), oh(.18, .07) },
	worried = { brow(OPEN, .118, .035), curve(.2, -.05) }, sad = { brow(oval(.125, .14), .13, .04), curve(.24, -.08) }, angry = { brow(oval(.125, .14), .1, -.045), curve(.22, -.05) }, strain = { hat, wavy }, heave = { brow(oval(.125, .14), .1, -.045), function(g) fr(g, c, c + .03 * U, .3 * U, .13 * U, D, 0, .045 * U) fr(g, c, c + .03 * U, .24 * U, .075 * U, RGB(255, 252, 240), 0, .02 * U, 2) for i = -1, 1 do fr(g, c + i * .06 * U, c + .03 * U, .014 * U, .075 * U, D, 0, nil, 3) end end },
	smug = { half, curve(.25, .07) }, chew = { OPEN, oh(.15, .08) }, daze = { low, curve(.18, -.03) }, tiny = { brow(TINY, .15, .02), oh(.2, .2) },
}
F.SETS.stuck = { brow(wide(.07), .2, .03), wavy }   -- frozen: only the pupils move (night.luau gaze)
F.SETS.sleep = { low, oh(.11, .1) }
do local st = game.ServerStorage:FindFirstChild("Strong") if st then require(st:Clone()).add(F) end end   -- fear, screaming, pain, grief: library/faces/Strong.luau
-- three knocks: the copy's perfect smile, the teacher's smile that is much too wide, eyes sliding to one side; and only the faces this video uses (each face is drawn on every rig)
local function crescent(w, h1, h2) return function(g) for i = -22, 22 do local u = i / 22 local a, b = h1 * (1 - u * u), h2 * (1 - u * u) fr(g, c + u * w / 2 * U, c + (a + b) / 2 * U, w / 44 * U + 2, (b - a) * U, WHITE, 0, nil, 1) end
	arc(g, c, c, w * U, h1 * U, .03 * U) arc(g, c, c, w * U, h2 * U, .036 * U) for i = -3, 3 do local u = i / 3.6 fr(g, c + u * w / 2 * U, c + (h1 + h2) / 2 * (1 - u * u) * U, .01 * U, (h2 - h1) * (1 - u * u) * U, D, 0, nil, 3) end end end
F.SETS.perfect = { OPEN, curve(.32, .1) } F.SETS.toowide = { BIG, crescent(.56, .03, .2) } F.SETS.widening = { OPEN, crescent(.4, .03, .13) }
F.SETS.aside = { oval(.125, .17, .06), curve(.16, -.02) } F.SETS.frozen = { oval(.11, .15, .06), wavy } F.SETS.flat = { OPEN, curve(.2, 0) }
do local keep = {} for n in ("calm happy worried sad shock laugh grin talk angry yell blank smug perfect toowide widening aside frozen flat sleep blinkflat strain delight weep relief scream fear dread grief glum gasp blink"):gmatch("%S+") do keep[n] = true end for n in F.SETS do if not keep[n] then F.SETS[n] = nil end end end
function F.add(rig, o) o = o or {} for _, q in rig:GetChildren() do if q.Name == "FacePlate" then q:Destroy() end end
	local W, r = o.width or 1.2, (o.width or 1.2) / 2 local UP, EX = o.up or .09, .135
	local function plate(x, y) local p = Instance.new("Part") p.Name = "FacePlate" p.Size = Vector3.new(.8 * W, .8 * W, .02) p.Transparency = 1 p.CanCollide = false p.CanQuery = false p.Massless = true p.CastShadow = false
		local w = Instance.new("Weld") w.Part0 = rig.Head w.Part1 = p w.C0 = CFrame.new(0, y * W, 0) * CFrame.Angles(0, -math.asin(x / .5), 0) * CFrame.new(0, 0, -r - (o.lift or .014)) w.Parent = p p.Parent = rig
		return function(n) local g = Instance.new("SurfaceGui") g.Name = n g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = V2(PX, PX) g.LightInfluence = 1 g.ZOffset = .02 g.Enabled = n == "calm" g.Parent = p return g end end
	for _, s in { -1, 1 } do local new = plate(s * EX, UP + .075) for n, S in F.SETS do S[1](new(n), s) end end      -- +x on the head is the viewer's left, where the nose lies to the right
	local new = plate(0, UP - .085 - (o.low or 0)) for n, S in F.SETS do S[2](new(n)) end rig:SetAttribute("Face", "calm") end
-- stubble: a soft shadow and short dots over the lip, chin and jaw, in narrow strips that follow the head's curve, under the mouth
function F.stubble(rig) local rnd, r = Random.new(11), .6 local step, H = 12, .44
	for a = -84, 84, step do local p = Instance.new("Part") p.Name = "Stubble" p.Size = Vector3.new(2 * (r + .005) * math.tan(math.rad(step / 2)), H, .01) p.Transparency = 1 p.CanCollide = false p.CanQuery = false p.Massless = true p.CastShadow = false
		local w = Instance.new("Weld") w.Part0 = rig.Head w.Part1 = p w.C0 = CFrame.Angles(0, math.rad(a), 0) * CFrame.new(0, -.25, -r - .005) w.Parent = p p.Parent = rig
		local g = Instance.new("SurfaceGui") g.Face = Enum.NormalId.Front g.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize = V2(100, 346) g.LightInfluence = 1 g.ClipsDescendants = true g.Parent = p
		local top = 70 + 95 * math.clamp((math.abs(a) - 18) / 26, 0, 1) - 150 * math.clamp((math.abs(a) - 52) / 30, 0, 1)       -- over the lip, dips on the cheek, climbs to the hair
		local s = fr(g, 50, (top + 346) / 2, 100, 346 - top, D) s.BackgroundTransparency = .88 local q = Instance.new("UIGradient") q.Rotation = 90 q.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(.25, 0), NumberSequenceKeypoint.new(1, 0) }) q.Parent = s
		for _ = 1, 26 do local k = rnd:NextNumber(3.5, 6) local d = fr(g, rnd:NextNumber(2, 98), rnd:NextNumber(top + 6, 342), k, k * 1.3, D, rnd:NextNumber(-30, 30), 3, 2) d.BackgroundTransparency = rnd:NextNumber(.45, .7) end end end
function F.set(rig, n) assert(F.SETS[n], "no face called " .. tostring(n)) for _, p in rig:GetChildren() do if p.Name == "FacePlate" then
		if not p:FindFirstChild(n) then local g = p:FindFirstChildOfClass("SurfaceGui"):Clone() g:ClearAllChildren() g.Name = n g.Enabled = false g.Parent = p local x = rig.Head.CFrame:PointToObjectSpace(p.Position).X if math.abs(x) < .04 then F.SETS[n][2](g) else F.SETS[n][1](g, x > 0 and 1 or -1) end end   -- a face added after the outfits were saved
		 for _, g in p:GetChildren() do if g:IsA("SurfaceGui") then g.Enabled = g.Name == n end end end end rig:SetAttribute("Face", n) end
return F
