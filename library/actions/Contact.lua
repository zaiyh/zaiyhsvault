-- Contact: puts R6 arm ends ON things, or refuses (V2, 2026-12-26). See the physical-contact skill for which staging to use.
-- Unproven until one pick-up passes in a real shot. Rigs are anchored and already posed (every part placed).
-- The old helpers only aimed the arm, so a body standing too far away left the hand in the air (34 of 58 shots, Memory Shop).
--
--   local ok, info = Contact.solve(rig, { R = point, L = point }, { step = 1 })   -- info.gap.R in studs, info.step; not ok = info is why
--   Contact.shelf(rig, "R", coin)            -- lays a prop on top of the arm end
--   Contact.hidden(rig, lensPosition, coin)  -- the name of the arm between the lens and the prop, or nil
local M = {}
local V = Vector3.new
M.OK = 0.15           -- studs: the largest gap that still reads as touching
local NAME = { R = { "Right Arm", "Right Shoulder", 1 }, L = { "Left Arm", "Left Shoulder", -1 } }

local function shoulder(rig, side, at)       -- top of the arm's own centre line; `at` = a torso position to try
  local s = rig.Torso.Size.Y / 2; return ((at or rig.Torso.CFrame) * CFrame.new(1.5 * s * NAME[side][3], 0.5 * s, 0)).Position, 1.5 * s
end
-- the arm end's distance from a point if the arm aimed straight at it (+ = short of it, - = through it)
function M.gap(rig, side, target, at) local w, len = shoulder(rig, side, at); return (target - w).Magnitude - len end

local function aim(rig, side, target)
  local w, len = shoulder(rig, side); local arm = rig[NAME[side][1]]; local s = arm.Size.Y / 2
  local down = (target - w).Unit; local fwd = rig.Torso.CFrame.LookVector
  if math.abs(down:Dot(fwd)) > 0.95 then fwd = rig.Torso.CFrame.UpVector end
  local right = down:Cross(fwd).Unit * -1; local cf = CFrame.fromMatrix(w + down * (len - s), right, -down)
  local j = rig.Torso:FindFirstChild(NAME[side][2])
  if j then j.C0 = rig.Torso.CFrame:ToObjectSpace(cf) * j.C1; j.Transform = CFrame.identity end
  arm.CFrame = cf      -- Edit mode never moves a part when its joint changes
end

function M.solve(rig, targets, o)
  o = o or {}; local cap, at, moved = o.step or 1, rig.Torso.CFrame, V(0, 0, 0)
  for _ = 1, 40 do     -- walk the body on the floor until every arm end lands
    local push, n, worst = V(0, 0, 0), 0, 0
    for side, t in targets do
      local w = shoulder(rig, side, at); local g = M.gap(rig, side, t, at); local flat = V(t.X - w.X, 0, t.Z - w.Z)
      if flat.Magnitude < 0.01 then flat = at.LookVector * 0.01 end
      push += flat.Unit * g; n += 1; worst = math.max(worst, math.abs(g))
    end
    if n == 0 then return false, "no target" end
    if worst < 0.01 then break end
    push /= n; moved += push; at += push
  end
  local gap = {}
  for side, t in targets do gap[side] = M.gap(rig, side, t, at)
    if math.abs(gap[side]) > (o.ok or M.OK) then return false, string.format("restage: %s arm cannot reach (%.2f studs off)", side, gap[side]) end
  end
  if moved.Magnitude > cap then return false, string.format("restage: the body would have to move %.2f studs (allowed %.2f)", moved.Magnitude, cap) end
  for side, t in targets do
    local w = shoulder(rig, side, at)
    if (t - w).Unit:Dot(at.LookVector) < -0.3 then return false, "restage: " .. side .. " arm would bend behind the back" end
  end
  rig:PivotTo(rig:GetPivot() + moved)
  for side, t in targets do aim(rig, side, t) end
  return true, { gap = gap, step = moved }
end

function M.shelf(rig, side, prop, clear)
  local arm = rig[NAME[side][1]]; local cf, up, half = arm.CFrame, nil, 0
  for _, f in { { cf.RightVector, arm.Size.X }, { -cf.RightVector, arm.Size.X }, { cf.LookVector, arm.Size.Z }, { -cf.LookVector, arm.Size.Z } } do
    if not up or f[1].Y > up.Y then up, half = f[1], f[2] / 2 end
  end
  local size = prop:IsA("Model") and prop:GetExtentsSize() or prop.Size; local out = -cf.UpVector      -- towards the arm end
  local pos = cf.Position + out * (arm.Size.Y / 2 - math.min(size.Z / 2, 0.5)) + up * (half + size.Y / 2 + (clear or 0.02))
  prop:PivotTo(CFrame.fromMatrix(pos, out:Cross(up), up)); return up.Y > 0.6      -- false: the arm is too steep, the prop would slide off
end

function M.hidden(rig, lens, prop)
  local p = prop:IsA("Model") and prop:GetBoundingBox().Position or prop.Position
  local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Include; rp.FilterDescendantsInstances = { rig["Right Arm"], rig["Left Arm"] }
  local h = workspace:Raycast(lens, p - lens, rp); return h and h.Instance.Name or nil
end

return M
