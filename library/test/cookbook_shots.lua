-- Shot cookbook tests (2026-12-14): the recipes in library/camera/README.md "Shot cookbook" that Star Gap never filmed,
-- each 1 s on The Well's test bed. Old vs new numbers side by side where the cookbook changed them.
local SC = { Me = "scared" }
local t0 = 0
local function add(d, name, set, fn, emo) shot(t0, d, name, set, fn, emo); t0 += d end
local GSPOT, MSPOT = vg(-2, -14.6), vg(-2, -10.6)
local MJ, MJF = hm(4, 3.5), hm(9, -1)

-- C1 over the shoulder at fov 38 (cookbook 4; kit default 50)
add(1.0, "C1 ots fov38", "day", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me")
  at(g, GSPOT, MSPOT); Act.play(g, "shout", t); mouth(g, 2)
  at(me, MSPOT, GSPOT); Act.play(me, "turnLook", 0)
  return OSCam.ots("C1", { speaker = g, listener = me, side = 1, fov = 38 }, u, d, T)
end); S[#S].exp = -0.5
-- C2 / C3 close-up: kit defaults, then the cookbook's aim 4.2 / dist 5 (cookbook 6)
add(1.0, "C2 close default", "home", function(t, u, d, T)
  local me = rig("Me"); at(me, MJ, MJF); Act.play(me, "startled", t)
  return OSCam.push("C2", { sub = me, size = "close", yaw = 10 }, u, d, T)
end, SC)
add(1.0, "C3 close new", "home", function(t, u, d, T)
  local me = rig("Me"); at(me, MJ, MJF); Act.play(me, "startled", t)
  return OSCam.push("C3", { sub = me, size = "close", yaw = 10, aim = 4.2, dist = 5 }, u, d, T)
end, SC)
-- C4 / C5 waist-up: kit defaults, then aim 3.6 (cookbook 3)
add(1.0, "C4 waist default", "day", function(t, u, d, T)
  local g = rig("Gran"); at(g, GSPOT, MSPOT); Act.play(g, "talk", t); mouth(g, 2)
  return OSCam.push("C4", { sub = g, size = "waist", yaw = -30 }, u, d, T)
end)
add(1.0, "C5 waist aim3.6", "day", function(t, u, d, T)
  local g = rig("Gran"); at(g, GSPOT, MSPOT); Act.play(g, "talk", t); mouth(g, 2)
  return OSCam.push("C5", { sub = g, size = "waist", yaw = -30, aim = 3.6 }, u, d, T)
end)
-- C6 insert: the book Me carries, a CFrame subject (cookbook 5)
add(1.0, "C6 insert book", "home", function(t, u, d, T)
  local me = rig("Me"); at(me, hm(-2, 4), hm(-2, 0)); Act.play(me, "carry", t); solve(me)
  local h = Act.handsCF(me, 0.1); P.Book:PivotTo(h); used[P.Book] = true
  local bp = h.Position; local fwd = me.HumanoidRootPart.CFrame.LookVector
  return OSCam.push("C6", { sub = CFrame.lookAt(bp, bp + fwd), size = "close", aim = 3, lens = 3.4, push = 0.27, yaw = 20, avoid = { me } }, u, d, T)
end, SC)
-- C7 whip: the closest the kit gets, a fast push with pan (cookbook 8)
add(1.0, "C7 whip push", "day", function(t, u, d, T)
  local v = rig("V5"); at(v, vg(-6.5, 6.6), vg(0, 0)); Act.play(v, "point", t + 0.1)
  return OSCam.push("C7", { sub = v, size = "full", yaw = 35, push = 0.35, pan = 0.25, roll = 1.5 }, u, d, T)
end)
-- C8 insert with the face (his 056; our Star Gap A10): a waist push on the person, aimed between the hands and the face
add(1.0, "C8 insert face", "home", function(t, u, d, T)
  local me = rig("Me"); at(me, hm(-2, 4), hm(-2, 0)); Act.play(me, "carry", t); solve(me)
  P.Book:PivotTo(Act.handsCF(me, 0.1)); used[P.Book] = true
  return OSCam.push("C8", { sub = me, size = "waist", yaw = 20, aim = 3.4, push = 0.27 }, u, d, T)
end, SC)