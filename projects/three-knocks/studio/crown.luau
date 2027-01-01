-- The cereal box crown after the storm, as it is pushed through the mail slot (s34). The same crown as `crown()` in acting.luau: a band, six separate straight points, one yellow, no jewels; only pressed flat, dented and one point folded.
-- It lies flat in the slot and STANDS UP at the lip, so its points are upright from the first frame. Points that hang down read as a flower (two versions thrown away).
-- One mesh for every frame of s34, made in Studio by build_world.py, kept in ServerStorage.Store.WETCROWN: "F0".."F45". "F45" is the crown sprung open, good for other shots ("Mid" = the mesh's middle).
-- Places are in the door's own frame: x along the slot, y up from the slot's middle line (2.86), z into the room, 0 = middle of the door.
local V, sin, cos, pi, rad = Vector3.new, math.sin, math.cos, math.pi, math.rad local AS, S = game:GetService("AssetService"), game.ServerStorage.Store
local NU, NB, NP, BAND, TIP, TH = 96, 4, 5, .36, .46, .036 local LIP, Y0 = .30, -.13 local LET = 1.47
local function sm(a, b, t) local u = math.clamp((t - a) / (b - a), 0, 1) return u * u * (3 - 2 * u) end
local function go(t) return LIP - .82 + .42 + .14 * sm(.08, .22, t) + .13 * sm(.48, .62, t) + .13 * sm(.93, 1.06, t) end   -- where the back edge is
local BEND = { 52, -5, 7, -12, 6, -9 } local function wob(t, t0, a, w, c) local h = t - t0 return h > 0 and a * math.exp(-c * h) * sin(w * h) or 0 end
local function shape(t) local z0, free = go(t), sm(1.04, 1.16, t) local spring = wob(t, 1.08, .22, 24, 6)
	local lean = 62 + 8 * sm(.1, .24, t) + 4 * sm(.5, .64, t) + 10 * free + wob(t, .2, 12, 30, 7) + wob(t, .6, 12, 30, 7) + wob(t, 1.06, 10, 26, 6) - 30 * math.clamp((t - 1.2) / (LET - 1.2), 0, 1) ^ 2
	local BOW = .09 * (1 - free) + .004 local K = rad(lean) / BOW
	local function at(i, h) local a = i / NU * 2 * pi + rad(15) local c, s = cos(a), sin(a) local n = math.floor((i / NU * 6) % 6) + 1 local up, b = math.max(0, h - BAND), rad(BEND[n])
		-- pressed flat: front and back layer lie on each other. Free: the ring springs open, dented on one side
		local d = .2 * math.exp(-((a - 2.05) / .3) ^ 2) + .05 * math.exp(-((a - 5.2) / .4) ^ 2) local rx, ry = .67 - .06 * spring, .085 + (.4 + .5 * spring) * free
		local nx, ny = c / rx, s / ry local nl = math.sqrt(nx * nx + ny * ny) nx, ny = nx / nl, ny / nl local o = up * sin(b) * sm(0, .12, z0 + h - LIP) - d * free
		local x, y = rx * (math.abs(c) ^ (.85 + .15 * free)) * (c < 0 and -1 or 1) + nx * o, -(ry * s + ny * o) + .018 * sin(9 * c + 1) * (1 - free) local hx = up > 0 and BAND + up * cos(b) or h
		local q = z0 + hx - LIP if q >= -1e-6 then local r, g = 1 / K, K * math.min(q, BOW) local e = math.max(0, q - BOW) return V(x, Y0 + r * (1 - cos(g)) + e * sin(g) + y * cos(g), LIP + r * sin(g) + e * cos(g) - y * sin(g) + (ry - .085) * free) end
		return V(x, Y0 + y, z0 + hx) end
	return at end
-- card folds in straight lines: the sheet is flat between 24 folds
local function flat(at, i, h) local a = i // 4 * 4 local u = (i - a) / 4 return at(a, h):Lerp(at((a + 4) % NU, h), u) end
local function top(i) local u = (i / NU * 6) % 1 return math.max(0, 1 - math.abs(u * 2 - 1) * 2) end   -- 1 at the tip, 0 from a quarter to either side: bare band between the points, as on June's
local function build(f) local t = f / 30 local at, em = shape(math.min(t, LET)), AS:CreateEditableMesh() local NV = NB + NP
	local P = {} for j = 0, NV do P[j] = {} for i = 0, NU - 1 do local h = j <= NB and BAND * j / NB or BAND + TIP * top(i) * (j - NB) / NP P[j][i] = flat(at, i, h) end end
	local function nrm(j, i) local a = P[j][(i + 1) % NU] - P[j][(i - 1) % NU] local b = P[math.min(NB, j + 1)][i] - P[math.max(0, math.min(NB, j) - 1)][i] local n = a:Cross(b) return n.Magnitude > 1e-7 and n.Unit or V(0, 1, 0) end
	local lo, hi = V(1e9, 1e9, 1e9), V(-1e9, -1e9, -1e9) for j = 0, NV do for i = 0, NU - 1 do lo = lo:Min(P[j][i]) hi = hi:Max(P[j][i]) end end local mid = (lo + hi) / 2
	local col = {} local function C(r, g, b) local k = r .. "," .. g .. "," .. b if not col[k] then col[k] = em:AddColor(Color3.fromRGB(r, g, b), 1) end return col[k] end
	local vo, vi, no, ni, co, ci = {}, {}, {}, {}, {}, {} for j = 0, NV do vo[j], vi[j], no[j], ni[j], co[j], ci[j] = {}, {}, {}, {}, {}, {} for i = 0, NU - 1 do local n = nrm(j, i) local p = P[j][i] - mid vo[j][i], vi[j][i] = em:AddVertex(p + n * TH / 2), em:AddVertex(p - n * TH / 2) no[j][i], ni[j][i] = em:AddNormal(n), em:AddNormal(-n)
		-- wet card: a little darker in patches; the inside darker, so front and back points come apart
		local wet = math.noise(i / NU * 9, j * .35, 2) co[j][i] = (wet > .25 or j == 0) and C(226, 176, 32) or C(252, 206, 44) ci[j][i] = (wet > .15 or j == 0) and C(176, 130, 30) or C(198, 150, 36) end end
	local function quad(v, n, c, j, i, k, flip) local A, B, D, E = { j, i }, { j, k }, { j + 1, k }, { j + 1, i } for _, q in { { A, B, D }, { A, D, E } } do local a, b, d = q[1], q[2], q[3] if flip then b, d = d, b end local f = em:AddTriangle(v[a[1]][a[2]], v[b[1]][b[2]], v[d[1]][d[2]]) local N = (P[b[1]][b[2]] - P[a[1]][a[2]]):Cross(P[d[1]][d[2]] - P[a[1]][a[2]]) if N.Magnitude > 1e-9 then N = N.Unit else N = V(0, 1, 0) end local m = em:AddNormal(N) em:SetFaceNormals(f, { m, m, m }) em:SetFaceColors(f, { c[a[1]][a[2]], c[b[1]][b[2]], c[d[1]][d[2]] }) end end
	for j = 0, NV - 1 do for i = 0, NU - 1 do quad(vo, no, co, j, i, (i + 1) % NU) quad(vi, ni, ci, j, i, (i + 1) % NU, true) end end
	local edge = C(232, 190, 70) for _, j in { 0, NV } do for i = 0, NU - 1 do local k = (i + 1) % NU for _, q in { { vo[j][i], vo[j][k], vi[j][k] }, { vo[j][i], vi[j][k], vi[j][i] } } do local g = em:AddTriangle(q[1], q[2], q[3]) local m = em:AddNormal(V(0, 0, j == 0 and -1 or 1)) em:SetFaceNormals(g, { m, m, m }) em:SetFaceColors(g, { edge, edge, edge }) end end end
	local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box }) p.Name = "F" .. f p.Anchored = true p.CanCollide = false p.CanQuery = false p.DoubleSided = true p.Color = Color3.new(1, 1, 1) p.Material = Enum.Material.SmoothPlastic p:SetAttribute("Mid", mid) return p end
local o = S:FindFirstChild("WETCROWN") if o then o:Destroy() end local m = Instance.new("Model") m.Name = "WETCROWN" for f = 0, math.ceil(LET * 30) do build(f).Parent = m end m.Parent = S return #m:GetChildren() .. " states, " .. tostring(m.F0.Size) .. " to " .. tostring(m.F44.Size)
