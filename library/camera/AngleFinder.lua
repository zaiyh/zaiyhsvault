-- AngleFinder: tries thousands of cameras by maths and returns the best few that are really different from each other (2026-12-29, zaiyh: "every angle for you is a number... figure that out to find the best angle").
-- It casts a grid of rays through each candidate lens, so it knows what truly fills the picture, then scores it against a profile read off Old Souls' table scene. Pose people first.
--   local A = require(...) local best, info = A.find(o)   best[i] = { cf, fov, score, kind, parts }      A.score(o, cf, fov) -> score, parts (or nil, why)
--   o = { set = folder, hero = rig, other = rig?, prop = model (the thing the line is about), walls = { {part, normal}, ... }, inside = { min, max }, head = .19, seed = 1 }
local M = {} local V, rad, ASP = Vector3.new, math.rad, 9 / 16
M.GX, M.GY = 18, 32
local function band(x, a, b, soft) if x < a then return math.clamp(1 - (a - x) / soft, 0, 1) elseif x > b then return math.clamp(1 - (x - b) / soft, 0, 1) end return 1 end
local function proj(cf, fov, p) local q = cf:PointToObjectSpace(p) if q.Z > -.2 then return nil end local t = math.tan(rad(fov / 2)) return .5 + q.X / (-q.Z * t * ASP) / 2, .5 - q.Y / (-q.Z * t) / 2, -q.Z end   -- 0..1, y down
local function facing(cf, h) return math.deg(math.acos(math.clamp((cf.Position - h.Position).Unit:Dot(h.CFrame.LookVector), -1, 1))) end
local function clear(o, from, h, rig) local rp = RaycastParams.new() rp.FilterType = Enum.RaycastFilterType.Exclude rp.FilterDescendantsInstances = { h } local n, face = 0, h.Position + h.CFrame.LookVector * .62 * h.Size.Y
	for _, d in { V(0, 0, 0), V(0, .25, 0), V(0, -.25, 0) } do local p = face + d * h.Size.Y local r = workspace:Raycast(from, (p - from) * .97, rp) if not r or r.Instance:IsDescendantOf(rig) and r.Instance:FindFirstAncestorOfClass("Accessory") then n += 1 end end return n / 3 end
function M.cheap(o, cf, fov) local p = cf.Position local a, b = o.inside[1], o.inside[2]
	if p.X < a.X or p.Y < a.Y or p.Z < a.Z or p.X > b.X or p.Y > b.Y or p.Z > b.Z then return "outside the room" end
	local f = facing(cf, o.hero.Head) if f > 62 then return "face turned away" end
	local x, y, d = proj(cf, fov, o.hero.Head.Position) if not x or x < .16 or x > .84 or y < .2 or y > .62 then return "head out of place" end
	local size = o.hero.Head.Size.Y * 1.15 / (2 * d * math.tan(rad(fov / 2))) if size < .07 or size > .34 then return "head too small or too big" end
	local px, py = proj(cf, fov, o.prop:GetPivot().Position) if not px or px < 0 or px > 1 or py < .3 or py > 1 then return "prop out of the picture" end
	if #workspace:GetPartBoundsInRadius(p, .7) > 0 then return "lens touching something" end
	if clear(o, p, o.hero.Head, o.hero) < .6 then return "face covered" end return nil, f, x, y, size end
function M.score(o, cf, fov) local why, f, hx, hy, size = M.cheap(o, cf, fov) if why then return nil, why end
	local n = { hero = 0, other = 0, prop = 0, wall = 0, void = 0, near = 0, far = 0, detail = 0 } local seen, W, t = {}, M.GX * M.GY, math.tan(rad(fov / 2)) local last
	for j = 1, M.GY do for i = 1, M.GX do local dir = (cf.LookVector + cf.RightVector * ((i - .5) / M.GX * 2 - 1) * t * ASP - cf.UpVector * ((j - .5) / M.GY * 2 - 1) * t).Unit local r = workspace:Raycast(cf.Position, dir * 60) local h = r and r.Instance
		if not h then n.void += 1 continue end
		if h:IsDescendantOf(o.hero) then n.hero += 1 elseif o.other and h:IsDescendantOf(o.other) then n.other += 1 elseif h:IsDescendantOf(o.prop) then n.prop += 1 end
		if r.Distance < 5 then n.near += 1 elseif r.Distance > 9 then n.far += 1 end if h.Name == "Floor" or h.Name == "Ceiling" then n.void += 1 end if h.Name:find("Wall") then n.wall += 1 seen[h] = (seen[h] or 0) + 1 end
		if last and last ~= h then n.detail += 1 end last = h end end for k, v in n do n[k] = v / W end
	local slant, walls = 0, 0 for _, w in o.walls do if (seen[w[1]] or 0) / W > .03 then walls += 1 end end
	local look = (cf.LookVector * V(1, 0, 1)).Unit slant = 90 for _, w in o.walls do local a = math.deg(math.acos(math.clamp(math.abs(look:Dot(w[2])), 0, 1))) slant = math.min(slant, a) end   -- 0 = square on to a wall, 45 = straight into a corner
	local P = {} P.slant = 20 * band(slant, 26, 45, 18) P.corner = walls >= 2 and 8 or 0 P.face = 14 * band(f, 12, 42, 22) P.size = 14 * band(size, (o.head or .19) * .85, (o.head or .19) * 1.2, .09)
	P.place = 10 * math.max(band(hx, .28, .42, .14), band(hx, .58, .72, .14)) * band(hy, .36, .52, .12) P.prop = 14 * band(n.prop, .09, .24, .08) P.layers = 8 * band(n.near, .12, .42, .12) * band(n.far, .16, .55, .14) P.full = 7 * band(n.void + n.wall, 0, .42, .3) P.detail = 5 * band(n.detail, .3, .7, .2)
	if o.other then local x, y, d = proj(cf, fov, o.other.Head.Position) local s2 = x and o.other.Head.Size.Y * 1.15 / (2 * d * t) or 0 local ok = x and x > .1 and x < .92 and y > .12 and y < .7 P.other = ok and 10 * band(facing(cf, o.other.Head), 0, 68, 25) * clear(o, cf.Position, o.other.Head, o.other) or 0
		if ok then local gap = math.sqrt(((x - hx) * ASP) ^ 2 + (y - hy) ^ 2) - (size + s2) * .5 P.clash = -12 * math.clamp(-gap / .05, 0, 1) end end
	if hy > .56 then P.caption = -8 end local sum = 0 for _, v in P do sum += v end
	P._ = string.format("slant %.0f face %.0f head %.2f at %.2f,%.2f prop %.0f%% near %.0f%% far %.0f%% bare %.0f%%", slant, f, size, hx, hy, n.prop * 100, n.near * 100, n.far * 100, (n.void + n.wall) * 100) return sum, P end
local function kind(o, cf, size) local up = math.deg(math.asin(cf.LookVector.Y)) return up < -26 and "high" or up > 1 and "low" or size < .13 and "wide" or "level" end
function M.find(o, tries, keep) local R, why, pool = Random.new(o.seed or 1), {}, {} local c = (o.hero.Head.Position * 1.2 + o.prop:GetPivot().Position) / 2.2 local n = 0
	local function test(cf, fov) n += 1 local s, P = M.score(o, cf, fov) if not s then why[P] = (why[P] or 0) + 1 return end table.insert(pool, { cf = cf, fov = fov, score = s, parts = P }) end
	local function aim(p, at, roll) return CFrame.lookAt(p, at) * CFrame.Angles(0, 0, rad(roll)) end
	for _ = 1, tries or 6000 do local yaw, pit, d = rad(R:NextNumber(-180, 180)), rad(R:NextNumber(-14, 58)), R:NextNumber(3, 13) local p = c + V(math.sin(yaw) * math.cos(pit), math.sin(pit), math.cos(yaw) * math.cos(pit)) * d test(aim(p, c + V(R:NextNumber(-1.8, 1.8), R:NextNumber(-1.2, 1.8), R:NextNumber(-1.8, 1.8)), R:NextNumber(-8, 8)), R:NextNumber(42, 66)) end
	for _ = 1, 3 do table.sort(pool, function(a, b) return a.score > b.score end) for i = 1, math.min(14, #pool) do local q = pool[i] for _ = 1, 12 do local a = q.cf.Position + q.cf.LookVector * 7 test(aim(q.cf.Position + R:NextUnitVector() * R:NextNumber(0, .8), a + R:NextUnitVector() * R:NextNumber(0, .9), R:NextNumber(-7, 7)), math.clamp(q.fov + R:NextNumber(-5, 5), 40, 68)) end end end
	table.sort(pool, function(a, b) return a.score > b.score end) local out = {}
	for _, q in pool do local new = true for _, z in out do local turn = math.deg(math.acos(math.clamp(q.cf.LookVector:Dot(z.cf.LookVector), -1, 1))) if turn < 28 and math.abs(math.log((q.cf.Position - c).Magnitude / (z.cf.Position - c).Magnitude)) < .5 then new = false end end if new then q.kind = kind(o, q.cf, .2) table.insert(out, q) if #out >= (keep or 5) then break end end end
	return out, { tried = n, passed = #pool, why = why } end
return M
