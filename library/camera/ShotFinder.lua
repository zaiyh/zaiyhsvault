-- ShotFinder: finds camera positions that SHOW the shot's must-see thing, and offers the best three (V2, 2026-12-26).
-- Unproven until a real scene passes the reviewer and zaiyh. It knows geometry, not beauty: open the three stills and choose by eye.
-- Pose the actors first (every part placed). Returns {} when nothing is good enough: restage, never lower the limits.
--
--   local best, why = ShotFinder.find({
--     see  = { photo, boy.Head },        -- must-see things, most important first (Model, BasePart or Vector3)
--     fill = 0.6,                        -- share of the frame height the FIRST one fills (camera skill's table)
--     face = { rig = boy },              -- only when the shot needs the face
--     halo = window.Position,            -- the bright thing that should sit behind the first one (optional)
--     prev = lastShotCFrame,             -- so neighbours differ (optional)
--     fov = 35, skip = { ... },          -- vertical fov; things that may be ignored (optional)
--   })
--   best[i] = { cf, fov, score, parts = {...} }; why = how many positions each rule threw out
local M = {}
local V, rad = Vector3.new, math.rad
local ASPECT = 9 / 16
M.MIN_SEEN = 0.7      -- share of a must-see thing's sample points with a clear line to the lens
M.MIN_FACE = 0.34     -- cosine: the lens is within about 70 degrees of where the face looks
M.LENS_GAP = 0.6      -- studs of clear air round the lens
M.MIN_SMALL = 0.04    -- a second must-see thing fills at least this share of the frame height

local function solid(p) return p.Transparency < 0.6 end
local function box(x)
  if typeof(x) == "Vector3" then return CFrame.new(x), V(0.2, 0.2, 0.2) end
  if x:IsA("Model") then return x:GetBoundingBox() end
  return x.CFrame, x.Size
end
local function samples(x)
  local cf, s = box(x); local t = { cf.Position }
  for _, a in { -0.35, 0.35 } do for _, b in { -0.35, 0.35 } do for _, c in { -0.35, 0.35 } do t[#t + 1] = (cf * CFrame.new(s.X * a, s.Y * b, s.Z * c)).Position end end end
  return t
end
-- first solid thing between two points, looking through clear parts and anything skipped
local function firstHit(from, to, skip)
  local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; local ex = table.clone(skip)
  for _ = 1, 8 do
    rp.FilterDescendantsInstances = ex; local h = workspace:Raycast(from, to - from, rp)
    if not h or solid(h.Instance) then return h end
    ex[#ex + 1] = h.Instance
  end
end
-- where a point lands: x and y from -1 to 1 inside the frame, nil behind the lens
local function project(cf, fov, p)
  local q = cf:PointToObjectSpace(p); if q.Z >= -0.1 then return nil end
  local t = math.tan(rad(fov / 2)); return q.X / (-q.Z * t * ASPECT), q.Y / (-q.Z * t)
end
local function lum(c) return 0.299 * c.R + 0.587 * c.G + 0.114 * c.B end
local function colourOf(x)
  if typeof(x) == "Vector3" then return nil end
  if x:IsA("BasePart") then return lum(x.Color) end
  local sum, area = 0, 0
  for _, p in x:GetDescendants() do if p:IsA("BasePart") and solid(p) then local a = p.Size.X * p.Size.Y + p.Size.Y * p.Size.Z; sum += lum(p.Color) * a; area += a end end
  return area > 0 and sum / area or nil
end

-- one position against every rule: returns nil + the rule that threw it out, or its score
local function judge(cf, fov, o, pts, skip)
  local op = OverlapParams.new(); op.FilterType = Enum.RaycastFilterType.Exclude; op.FilterDescendantsInstances = skip
  for _, p in workspace:GetPartBoundsInRadius(cf.Position, M.LENS_GAP, op) do if solid(p) then return nil, "lens touching something" end end
  local seenAll, mainFill = 1, 0
  for i, x in o.see do
    local own = typeof(x) == "Instance" and { x } or {}; for _, s in skip do own[#own + 1] = s end
    local n, top, low = 0, -math.huge, math.huge
    for _, p in pts[i] do
      local px, py = project(cf, fov, p)
      if not px then return nil, "must-see outside the frame" end
      top, low = math.max(top, py), math.min(low, py)
      if math.abs(px) <= 0.95 and math.abs(py) <= 0.95 then
        local h = firstHit(cf.Position, p, own); if not h then n += 1 end
      end
    end
    local seen = n / #pts[i]; if seen < M.MIN_SEEN then return nil, "must-see hidden or cut off" end
    seenAll = math.min(seenAll, seen); local fill = (top - low) / 2 / 0.7      -- samples cover the middle 70% of the box
    if i == 1 then mainFill = fill elseif typeof(x) ~= "Vector3" and fill < M.MIN_SMALL then return nil, "must-see too small" end
  end
  if o.face then
    local h = o.face.rig.Head; local to = cf.Position - h.Position
    if to.Unit:Dot(h.CFrame.LookVector) < M.MIN_FACE then return nil, "back or side of the head" end
    -- the person's own arm counts as a blocker; only the head and what it wears are ignored
    local ex = table.clone(skip); ex[#ex + 1] = h; for _, a in o.face.rig:GetChildren() do if a:IsA("Accessory") then ex[#ex + 1] = a end end
    local front = h.Position + h.CFrame.LookVector * (h.Size.Z / 2 + 0.05)
    for _, y in { -0.3, 0, 0.3 } do if firstHit(cf.Position, front + V(0, y * h.Size.Y, 0), ex) then return nil, "face covered" end end
  end
  local main = pts[1][1]; local dir = (main - cf.Position).Unit
  local parts = { seen = 25 * seenAll, size = typeof(o.see[1]) == "Vector3" and 20 or 20 * math.clamp(1 - math.abs(mainFill - o.fill) / o.fill, 0, 1) }
  -- behind the subject: far away, and clearly lighter or darker than it
  local ex = table.clone(skip); if typeof(o.see[1]) == "Instance" then ex[#ex + 1] = o.see[1] end
  if o.face then ex[#ex + 1] = o.face.rig end
  local back = firstHit(main, main + dir * 60, ex); parts.space = 10 * math.clamp((back and back.Distance or 60) / 12, 0, 1)
  local a = colourOf(o.see[1]); parts.stands_out = (a and back) and 15 * math.clamp(math.abs(a - lum(back.Instance.Color)) / 0.35, 0, 1) or 7
  parts.halo = o.halo and 15 * math.clamp((dir:Dot((o.halo - main).Unit) - 0.8) / 0.19, 0, 1) or 0
  -- something near in a lower corner, the first of the three layers
  local t, near = math.tan(rad(fov / 2)), 0
  for _, s in { -0.8, 0.8 } do
    local d = (cf.LookVector + cf.RightVector * s * t * ASPECT - cf.UpVector * 0.7 * t).Unit
    local h = firstHit(cf.Position, cf.Position + d * (main - cf.Position).Magnitude * 0.45, skip); if h then near = 1 end
  end
  parts.layers = 5 * near
  if o.prev then
    local turn = math.deg(math.acos(math.clamp(o.prev.LookVector:Dot(cf.LookVector), -1, 1)))
    local gap = math.abs(math.log((cf.Position - main).Magnitude / math.max((o.prev.Position - main).Magnitude, 0.1)))
    parts.new_view = 10 * math.clamp(math.max(turn / 35, gap / 0.6), 0, 1)
  end
  local sum = 0; for _, v in parts do sum += v end
  return sum, nil, parts
end
M.judge = function(cf, fov, o) local pts = {}; for i, x in o.see do pts[i] = samples(x) end; return judge(cf, fov, o, pts, o.skip or {}) end

function M.find(o)
  assert(o.see and #o.see > 0, "ShotFinder: say what must be seen"); assert(o.fill, "ShotFinder: say how much of the frame it fills")
  local fov, skip, pts, why, all = o.fov or 35, o.skip or {}, {}, {}, {}
  for i, x in o.see do pts[i] = samples(x) end
  local bcf, size = box(o.see[1]); local tall = math.max(size.Y, size.X / ASPECT * 0.6, size.Z / ASPECT * 0.6)
  local aim = pts[1][1]; if #o.see > 1 then aim = aim:Lerp(pts[2][1], 0.35) end
  local base = tall / (2 * math.tan(rad(fov / 2)) * o.fill)
  local facing = o.face and o.face.rig.Head.CFrame.LookVector or bcf.LookVector; local yaw0 = math.atan2(facing.X, facing.Z)
  for y = 0, 345, 15 do for _, pitch in { -12, 0, 12, 35, 60, 85 } do for _, k in { 0.85, 1, 1.2, 1.5 } do
    local a, p = yaw0 + rad(y), rad(pitch); local d = V(math.sin(a) * math.cos(p), math.sin(p), math.cos(a) * math.cos(p))
    local cf = CFrame.lookAt(aim + d * base * k, aim); local s, no, parts = judge(cf, fov, o, pts, skip)
    if s then all[#all + 1] = { cf = cf, fov = fov, score = math.floor(s * 10 + 0.5) / 10, parts = parts, yaw = y, pitch = pitch } else why[no] = (why[no] or 0) + 1 end
  end end end
  table.sort(all, function(p, q) if p.score ~= q.score then return p.score > q.score end; if p.yaw ~= q.yaw then return p.yaw < q.yaw end; return p.pitch < q.pitch end)
  local best = {}
  for _, c in all do     -- three different ideas, not three neighbours of one
    local fresh = true; for _, b in best do if b.cf.LookVector:Dot(c.cf.LookVector) > math.cos(rad(25)) then fresh = false end end
    if fresh then best[#best + 1] = c; if #best == 3 then break end end
  end
  return best, why
end

return M
