-- Action test: every action in R6Actions on a Well rig, 1.2 s each, framed full figure by OSCam.push.
-- Spots on The Well's village green (vg = village coordinates; well at vg(0, 0)).
local CUR = ""
local SPOT, FACE = vg(2, 15), vg(2, 0)
local function solo(name, who, fn, o)
  o = o or {}
  return function(t, u, d, T)
    local r = rig(who or "V1")
    if fn then fn(r, t) else at(r, o.spot or SPOT, o.face or FACE); Act.play(r, name, t, o) end
    return OSCam.push("act_" .. name, { sub = r, size = "full", yaw = o.yaw or 30, avoid = o.avoid }, u, d, T)
  end
end
local t0 = 0
local function add(name, fn, set, d) shot(t0, d or 1.2, "A_" .. name, set or "day", fn); t0 += d or 1.2 end

add("point", solo("point"))
add("wave", solo("wave"))
add("carry", function(t, u, d, T)
  local r = rig("V3"); local p = walk(r, vg(4, 17), vg(4, 9), t, { speed = 2.8 })
  Act.play(r, "carry", t, { walking = true }); solve(r)
  P.Basket:PivotTo(Act.handsCF(r)); used[P.Basket] = true
  return OSCam.travel("act_carry", { a = V(9004, 3 * r:GetScale(), 17), b = V(9004, 3 * r:GetScale(), 17 - 2.8 * 1.2), scale = r:GetScale(), side = 35 }, u, d, T)
end)
add("reach", solo("reach"))
add("turnLook", solo("turnLook"))
add("shout", solo("shout", "Gran", function(r, t) at(r, SPOT, FACE); Act.play(r, "shout", t); mouth(r, 2) end))
add("hug", function(t, u, d, T)
  local a, b = rig("V1"), rig("V8")   -- same size (scale 1.0)
  at(a, vg(2, 14.25), vg(2, 15.75)); at(b, vg(2, 15.75), vg(2, 14.25))
  Act.play(a, "hug", t); Act.play(b, "hug", t, { ph = 1.3 })
  return OSCam.push("act_hug", { sub = a, size = "full", yaw = 80, avoid = { b } }, u, d, T)
end)
add("pull", function(t, u, d, T)
  local a, b = rig("Gran"), rig("Me")
  local sp = 2.4; local A0, B0 = vg(-2, 15), vg(-2 - 2.0, 15)
  walk(a, A0, A0 + Vector2.new(sp * 1.2, 0), t, { speed = sp / a:GetScale() }); Act.play(a, "pull", t, { walking = true })
  walk(b, B0, B0 + Vector2.new(sp * 1.2, 0), t, { speed = sp / b:GetScale() }); Act.play(b, "pulled", t, { walking = true, ph = 0.4 })
  local mid = (A0 + B0) / 2
  return OSCam.travel("act_pull", { a = V(mid.X, 2.6, mid.Y), b = V(mid.X + sp * 1.2, 2.6, mid.Y), scale = 0.9, side = 90 }, u, d, T)
end)
-- the bench north of the well faces the well (-Z): stand 0.9 in front of it (north side), back to it
local function benchTop() rp.FilterDescendantsInstances = { A, P }; local h = workspace:Raycast(V(8991, 6, 9), V(0, -10, 0), rp); return h.Position.Y end
add("sitDown", function(t, u, d, T)
  local r = rig("V2"); local s = r:GetScale()
  at(r, vg(-9, 9 - 0.9 * s), vg(-9, -5)); Act.play(r, "sitDown", t, { seat = benchTop() - ground(8991, 7) })
  return OSCam.push("act_sit", { sub = r, size = "full", yaw = 35 }, u, d, T)
end, "day", 1.2)
add("standUp", function(t, u, d, T)
  local r = rig("V2"); local s = r:GetScale()
  at(r, vg(-9, 9 - 0.9 * s), vg(-9, -5)); Act.play(r, "standUp", t, { seat = benchTop() - ground(8991, 7) })
  return OSCam.push("act_stand", { sub = r, size = "full", yaw = 35 }, u, d, T)
end, "day", 1.2)
add("climb", function(t, u, d, T)
  ladder(30)
  local r = rig("Me"); local s = r:GetScale(); local y = FLOOR + 0.6 + 1.3 * s * t
  put(r, 9000, -1.15, 9000, -5, { y = y }); Act.play(r, "climb", t)
  return OSCam.push("act_climb", { sub = r, size = "full", yaw = 180, lens = 1.0, aim = 4.5, dist = 2.6, fov = 68 }, u, d, T)
end, "shaft", 1.2)
add("kneel", solo("kneel"))
add("knock", function(t, u, d, T)
  local r = rig("Me"); at(r, vg(0, -22.6), vg(0, -30)); Act.play(r, "knock", t)
  return OSCam.push("act_knock", { sub = r, size = "full", yaw = 50 }, u, d, T)
end)
add("drop", function(t, u, d, T)
  -- the basket is held until 0.4 s (pose at min(t, 0.4) gives where it leaves the hands), then falls and tips
  local r = rig("V3"); local s = r:GetScale()
  at(r, SPOT, FACE); Act.play(r, "drop", math.min(t, 0.4)); solve(r)
  local held = Act.handsCF(r)
  if t >= 0.4 then
    resetJoints(r); at(r, SPOT, FACE); Act.play(r, "drop", t)
    local tf = t - 0.4; local g = ground(held.X, held.Z)
    local y = math.max(held.Y - 0.5 * 60 * tf * tf, g + 0.55)
    held = CFrame.new(held.X, y, held.Z) * (held - held.Position) * CFrame.Angles(0, 0, rad(math.min(tf * 200, 20)))
  end
  P.Basket:PivotTo(held); used[P.Basket] = true
  return OSCam.push("act_drop", { sub = r, size = "full", yaw = 30 }, u, d, T)
end)
add("startled", solo("startled", "Me", nil, {}), "day")
add("cry", solo("cry", "Me"))
add("nod", solo("nod"))
add("talk", solo("talk"))
