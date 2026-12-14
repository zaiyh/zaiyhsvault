-- 10 s cookbook test clip (2026-12-14): one shot per recipe in library/camera/README.md "Shot cookbook", people busy
-- in every shot, on The Well's test bed (village vg, Gran's home hm). Not a story: a check that the recipes cut together.
local SC = { Me = "scared" }
local t0 = 0
local function add(d, name, set, fn, emo) shot(t0, d, name, set, fn, emo); t0 += d end
local function wk(r, a, b, t, sp, name, o)
  local p = walk(r, a, b, t, { speed = sp / r:GetScale() }); if name then Act.play(r, name, t, o or { walking = true }) end; return p
end
local function V2(x, z) return Vector2.new(x, z) end
local GSPOT, MSPOT = vg(-2, -14.6), vg(-2, -10.6)

-- R1 wide (cookbook 1): the green, villagers busy
add(1.4, "R1 wide green", "day", function(t, u, d, T)
  local v1 = rig("V1"); at(v1, vg(-6.5, 7), vg(0, 20)); Act.play(v1, "wave", t + 0.3)
  local v3 = rig("V3"); wk(v3, vg(9, 16), vg(9, 16) + V2(-1, -3.8), t, 2.6, "carry")
  P.Basket:PivotTo(Act.handsCF(v3)); used[P.Basket] = true
  local v4 = rig("V4"); at(v4, vg(5.2, 6.2), vg(3, 8)); Act.play(v4, "talk", t)
  local v6 = rig("V6"); at(v6, vg(3, 8), vg(5.2, 6.2)); Act.play(v6, "nod", t, { ph = 0.6 })
  return OSCam.push("R1", { hand = 0.25, sub = v1, size = "wide", yaw = 20, aim = 5.0, push = 0.07, pan = 0, roll = 0.4, fg = "Bush", avoid = { v3, v4, v6 } }, u, d, T)
end)
-- R2 full (cookbook 2): Me kneels at the flowerbed
add(1.1, "R2 full kneel", "day", function(t, u, d, T)
  local me = rig("Me"); at(me, vg(3.2, -16.6), vg(6, -21)); Act.play(me, "kneel", t + 0.3)
  return OSCam.push("R2", { hand = 0.25, sub = me, size = "full", yaw = -40, aim = 4.1, push = 0.1, pan = 0, tilt = 0, roll = -0.4, fg = "Bush" }, u, d, T)
end, SC)
-- R3 travel (cookbook 7): Me walks up the lane toward the lens
add(1.3, "R3 travel lane", "day", function(t, u, d, T)
  local me = rig("Me"); local s = me:GetScale(); local sp = 2.9
  local a, b = vg(-12, 27), vg(-12, 27 - sp * d)
  wk(me, a, b, t, sp); head(me, -4, 10 * math.sin(t * 2))
  return OSCam.travel("R3", { hand = 0.25, a = V(a.X, 3 * s, a.Y), b = V(b.X, 3 * s, b.Y), scale = s, side = 0, aim = 4.1, roll = 0.6 }, u, d, T)
end, SC)
-- R4 over the shoulder (cookbook 4): Gran shouts at Me
add(1.0, "R4 ots Gran", "day", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me")
  at(g, GSPOT, MSPOT); Act.play(g, "shout", t); mouth(g, 2)
  at(me, MSPOT, GSPOT); Act.play(me, "turnLook", 0)
  return OSCam.ots("R4", { hand = 0.25, speaker = g, listener = me, side = 1, fov = 38, push = 0.05, slide = 0.1 }, u, d, T)
end); S[#S].exp = -0.5
-- R5 waist (cookbook 3): Me answers back
add(0.9, "R5 waist Me", "day", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me")
  at(g, GSPOT, MSPOT); Act.play(g, "nod", t)
  at(me, MSPOT, GSPOT); Act.play(me, "talk", t); mouth(me, 2)
  return OSCam.push("R5", { hand = 0.25, sub = me, size = "waist", yaw = 25, aim = 4.29, push = 0.12, pan = 0, tilt = 0, roll = 0.4, avoid = { g } }, u, d, T)
end, SC)
-- R6 wide home (cookbook 1, small room): Gran reaches to the shelf, Me carries the book in
add(1.2, "R6 wide home", "home", function(t, u, d, T)
  local g = rig("Gran"); at(g, hm(-10.4, -1.2), hm(-14, -1.2)); Act.play(g, "reach", t + 0.1)
  local me = rig("Me"); wk(me, hm(-2, 6), hm(-2, 6) + V2(-1.2, -3.0), t, 2.4, "carry")
  P.Book:PivotTo(Act.handsCF(me, 0.1)); used[P.Book] = true
  return OSCam.wide("R6", { hand = 0.25, center = V(9596, 0.5, -1), yaw = -60, dist = 14, lens = 3.4, fov = 40, aim = 3.35, push = 0.05, pan = 0.02, roll = -0.8, avoid = { g, me } }, u, d, T)
end)
-- R7 insert with the face (cookbook 5): the book in Me's hands
add(0.9, "R7 insert book", "home", function(t, u, d, T)
  local me = rig("Me"); at(me, hm(-2, 4), hm(-2, 0)); Act.play(me, "carry", t); solve(me)
  P.Book:PivotTo(Act.handsCF(me, 0.1)); used[P.Book] = true
  return OSCam.push("R7", { hand = 0.25, sub = me, size = "waist", yaw = 20, aim = 4.39, push = 0.06, pan = 0, tilt = 0, roll = 0.4 }, u, d, T)
end, SC)
-- R8 waist (cookbook 3): Gran talks in the open middle of the room (her chair corner pins the lens at the 6 deg tilt cap; at the shelf she faces the wall)
add(1.1, "R8 waist talk", "home", function(t, u, d, T)
  local g = rig("Gran"); at(g, hm(1.25, 4), hm(-0.5, 4)); Act.play(g, "talk", t); mouth(g, 2)
  return OSCam.push("R8", { hand = 0.25, sub = g, size = "waist", yaw = 25, aim = 4.2, still = true, roll = -0.4 }, u, d, T)
end)
-- R9 close-up peak (cookbook 6): Me, held
add(1.1, "R9 close Me", "home", function(t, u, d, T)
  local me = rig("Me"); at(me, hm(4, 3.5), hm(9, -1)); Act.play(me, "talk", t); mouth(me, 2)
  return OSCam.push("R9", { hand = 0.25, sub = me, size = "close", yaw = 10, aim = 4.3, dist = 5, push = 0.2, pan = 0, tilt = 0, roll = 0.4 }, u, d, T)
end, SC)
