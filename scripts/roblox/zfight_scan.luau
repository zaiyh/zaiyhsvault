-- Z-fighting scan (stage 7 rule, Shield Summon 2026-12-19: a cell wall flickered through a whole video): finds pairs of
-- block Parts whose faces point the same way, lie in the same plane (within 0.003) and overlap, and that do not look
-- alike (same colour + material + transparency never shows). Those faces flicker between the two parts on a moving lens.
-- A pair counts only where the shared face is OPEN: 5 points on it are probed just outside the plane, and a pair with
-- another part sitting on all 5 (a rug on the floor, a wall on its plinth, a house on the ground) is covered, not listed.
-- usage: python scripts/roblox/run_luau.py scripts/roblox/zfight_scan.luau 300 projects/<video>
-- FIX = true (run a copy with the flag changed) moves the smaller part of every open pair 0.04 along the shared face
-- (forward when the two look different, back when they look the same); run the scan again afterwards (a part moves
-- once per pass and axis). Fix the builder that made it too.
local FIX = false
local ROOT = workspace:FindFirstChild("Wickham") or workspace
local EPS, MINLEN, SHOW = 0.003, 0.15, 140

local function block(d) return d:IsA("Part") and d.Shape == Enum.PartType.Block and d.Transparency < 0.95 end
local parts = {}
for _, d in ROOT:GetDescendants() do if block(d) then parts[#parts + 1] = d end end
local op = OverlapParams.new(); op.FilterType = Enum.RaycastFilterType.Include; op.FilterDescendantsInstances = { ROOT }
local function dressed(p) return p:FindFirstChildWhichIsA("Texture") ~= nil or p:FindFirstChildWhichIsA("Decal") ~= nil or p:FindFirstChildWhichIsA("SurfaceGui") ~= nil end
-- a material with a pattern (brick, planks, slate, cobble) is drawn from each part's own corner: two brick walls of one colour in one plane
-- still flicker, between two offsets of the same brick (zaiyh 2026-12-25: "make sure that some of the walls are not glitching")
local FLAT = { [Enum.Material.SmoothPlastic] = true, [Enum.Material.Neon] = true, [Enum.Material.Glass] = true, [Enum.Material.ForceField] = true }
local function same(p, q) return p.Color == q.Color and p.Material == q.Material and p.Transparency == q.Transparency and not dressed(p) and not dressed(q) end
local function alike(p, q) return same(p, q) and FLAT[p.Material] == true end

local found, done = {}, {}
for _, p in parts do
  local hp = p.Size / 2
  for _, q in workspace:GetPartBoundsInBox(p.CFrame, p.Size + Vector3.new(0.02, 0.02, 0.02), op) do
    if q ~= p and not done[q] and block(q) then
      local rel = p.CFrame:ToObjectSpace(q.CFrame); local cx, cy, cz = rel.XVector, rel.YVector, rel.ZVector
      local square = true
      for _, v in { cx, cy, cz } do if math.max(math.abs(v.X), math.abs(v.Y), math.abs(v.Z)) < 0.99999 then square = false end end
      if square then
        local s = q.Size
        local e = Vector3.new(math.abs(cx.X) * s.X + math.abs(cy.X) * s.Y + math.abs(cz.X) * s.Z, math.abs(cx.Y) * s.X + math.abs(cy.Y) * s.Y + math.abs(cz.Y) * s.Z,
          math.abs(cx.Z) * s.X + math.abs(cy.Z) * s.Y + math.abs(cz.Z) * s.Z) / 2
        local c = rel.Position
        local function over(a) return math.min(hp[a], c[a] + e[a]) - math.max(-hp[a], c[a] - e[a]) end
        for _, a in { "X", "Y", "Z" } do
          local b1, b2 = (a == "X") and "Y" or "X", (a == "Z") and "Y" or "Z"
          for _, sg in { 1, -1 } do
            if math.abs((c[a] + sg * e[a]) - sg * hp[a]) < EPS and over(b1) > MINLEN and over(b2) > MINLEN and not alike(p, q) then
              local n = (a == "X" and p.CFrame.XVector or a == "Y" and p.CFrame.YVector or p.CFrame.ZVector) * sg
              local l1 = (math.min(hp[b1], c[b1] + e[b1]) + math.max(-hp[b1], c[b1] - e[b1])) / 2
              local l2 = (math.min(hp[b2], c[b2] + e[b2]) + math.max(-hp[b2], c[b2] - e[b2])) / 2
              local lp = { X = 0, Y = 0, Z = 0 }; lp[a] = sg * hp[a]; lp[b1] = l1; lp[b2] = l2
              local open = 0
              for _, k in { { 0, 0 }, { 0.35, 0.35 }, { -0.35, 0.35 }, { 0.35, -0.35 }, { -0.35, -0.35 } } do
                local sp = { X = lp.X, Y = lp.Y, Z = lp.Z }; sp[a] += sg * 0.02; sp[b1] += k[1] * over(b1); sp[b2] += k[2] * over(b2)
                local sz = { X = 0.06, Y = 0.06, Z = 0.06 }; sz[a] = 0.02
                local hid = false
                for _, o in workspace:GetPartBoundsInBox(p.CFrame * CFrame.new(sp.X, sp.Y, sp.Z), Vector3.new(sz.X, sz.Y, sz.Z), op) do
                  if o ~= p and o ~= q and o.Transparency < 0.95 then hid = true; break end
                end
                if not hid then open += 1 end
              end
              local fp = p.Size[b1] * p.Size[b2]
              local fq = (function() local m = { X = e.X * 2, Y = e.Y * 2, Z = e.Z * 2 }; return m[b1] * m[b2] end)()
              found[#found + 1] = { area = over(b1) * over(b2), p = p, q = q, n = n, open = open, small = (fq < fp) and q or p, same = same(p, q),
                at = p.CFrame:PointToWorldSpace(Vector3.new(lp.X, lp.Y, lp.Z)) }
            end
          end
        end
      end
    end
  end
  done[p] = true
end
-- covered pairs, faces under the land, and the undersides of small things (a hoof, a broom head, a slice of bread: under 1 sq, facing
-- straight down) are not seen. A part that a shot script puts back from a stored "Rest" or "Home" each frame is left where it is.
local tp = RaycastParams.new(); tp.FilterType = Enum.RaycastFilterType.Include; tp.FilterDescendantsInstances = { workspace.Terrain }
local function buried(at) local r = workspace:Raycast(at + Vector3.new(0, 80, 0), Vector3.new(0, -160, 0), tp); return r ~= nil and r.Position.Y > at.Y + 0.05 end
local covered, under = 0, 0
for i = #found, 1, -1 do
  local f = found[i]
  if f.open == 0 then covered += 1; table.remove(found, i) elseif (f.n.Y < -0.9 and f.area < 1) or buried(f.at) then under += 1; table.remove(found, i) end
end
table.sort(found, function(a, b) return a.area > b.area end)
local function path(d) local t = {}; local x = d; while x and x ~= ROOT do table.insert(t, 1, x.Name); x = x.Parent end; return table.concat(t, ".") end
local L = { string.format("zfight_scan: %d block parts under %s, %d same-plane overlapping pairs that look different and lie open (+ %d covered and %d buried or small undersides, not listed)", #parts, ROOT.Name, #found, covered, under) }
local moved, nm = {}, 0
for i, f in found do
  if i <= SHOW then
    L[#L + 1] = string.format("%6.1f sq  at (%.1f, %.1f, %.1f) facing (%.0f, %.0f, %.0f) open %d/5%s  %s  |  %s", f.area, f.at.X, f.at.Y, f.at.Z, f.n.X, f.n.Y, f.n.Z, f.open, f.same and " SAME LOOK" or "", path(f.p), path(f.q))
  end
  if FIX then
    local key = string.format("%.0f %.0f %.0f", math.abs(f.n.X), math.abs(f.n.Y), math.abs(f.n.Z))   -- once per axis: a thin panel shares both its faces
    local mv = f.small; if mv:GetAttribute("Rest") or mv:GetAttribute("Home") then mv = (mv == f.p) and f.q or f.p end
    f.small = mv; moved[f.small] = moved[f.small] or {}
    -- two looks: the smaller one (a frame, a door, a band) comes 0.04 forward and wins. One look: the smaller goes 0.04 back, so the big wall's pattern runs unbroken
    if not moved[f.small][key] then moved[f.small][key] = true; nm += 1; f.small.CFrame = f.small.CFrame + f.n * (f.same and -0.04 or 0.04) end
  end
end
if FIX then L[#L + 1] = string.format("FIXED: %d parts moved 0.04 off the shared face; run the scan again", nm) end
L[#L + 1] = "RESULT: " .. (#found == 0 and "PASS" or "FAIL")
return table.concat(L, "\n")
