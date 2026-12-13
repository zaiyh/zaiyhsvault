-- Camera kit test clip (~14 s): every OSCam move, people doing R6Actions in every shot. Each row names the Old Souls
-- clip it copies (out/ref/os_clips). Sets: The Well's village (vg) and Gran's home (hm), a test bed only.
local CUR = ""
local SC = { Me = "scared" }
local t0 = 0
local function add(d, name, set, fn, emo) shot(t0, d, name, set, fn, emo); t0 += d end
local function wk(r, a, b, t, sp, name, o)   -- walk a -> b at sp studs/s (true speed, any scale) with an action on top
  local p = walk(r, a, b, t, { speed = sp / r:GetScale() }); if name then Act.play(r, name, t, o or { walking = true }) end; return p
end
local function V2(x, z) return Vector2.new(x, z) end

-- W1 establishing wide, village green, people busy (044 establishing with people)
add(1.5, "W1 wide village", "day", function(t, u, d, T)
  local v1 = rig("V1"); at(v1, vg(-6.5, 7), vg(0, 20)); Act.play(v1, "wave", t + 0.3)
  local v3 = rig("V3"); wk(v3, vg(9, 16), vg(9, 16) + V2(-1, -3.8), t, 2.6, "carry")
  P.Basket:PivotTo(Act.handsCF(v3)); used[P.Basket] = true
  local v5 = rig("V5"); at(v5, vg(-4.6, 5.6), vg(-4.4, 4.6)); Act.play(v5, "kneel", t + 0.5)
  local k1 = rig("K1"); wk(k1, vg(-2, 13), vg(3, 11.5), t, 3.4)
  local k2 = rig("K2"); wk(k2, vg(-3.4, 14), vg(1.6, 12.5), t, 3.4)
  local v4 = rig("V4"); at(v4, vg(5.2, 6.2), vg(3, 8)); Act.play(v4, "talk", t)
  local v6 = rig("V6"); at(v6, vg(3, 8), vg(5.2, 6.2)); Act.play(v6, "nod", t, { ph = 0.6 })
  return OSCam.wide("W1", { center = V(9000, 0.5, 7), yaw = 0, dist = 22, lens = 2.4, push = 0.12, pan = 0.12, roll = 3, fg = "Bush" }, u, d, T)
end)
-- T1 travel: Me walks up the lane toward the lens, the lens backs away in front (087 walk toward the lens)
add(1.5, "T1 travel front", "day", function(t, u, d, T)
  local me = rig("Me"); local s = me:GetScale(); local sp = 2.9
  local a, b = vg(-12, 27), vg(-12, 27 - sp * d)
  wk(me, a, b, t, sp); head(me, -4, 10 * math.sin(t * 2))
  local v2 = rig("V2"); at(v2, vg(-17.5, 14.5), vg(-20, 14)); Act.play(v2, "reach", t + 0.2)
  return OSCam.travel("T1", { a = V(a.X, 3 * s, a.Y), b = V(b.X, 3 * s, b.Y), scale = s, side = 0, gain = 0.15 }, u, d, T)
end)
-- T2 travel beside: Gran pulls Me along the east path (119 porthole walk: two people moving through the frame)
add(1.4, "T2 travel pull", "day", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me"); local sp = 2.6
  local ga, ma = vg(20, 1.4), vg(18.0, 1.4)
  wk(g, ga, ga + V2(sp * d, 0), t, sp, "pull"); wk(me, ma, ma + V2(sp * d, 0), t, sp, "pulled", { walking = true, ph = 0.4 })
  local mid = (ga + ma) / 2
  return OSCam.travel("T2", { a = V(mid.X, 2.6, mid.Y), b = V(mid.X + sp * d, 2.6, mid.Y), scale = 0.88, side = -90, gain = 0.12 }, u, d, T)
end, SC)
-- P1 push-in full figure: V5 points at the well, the bench as foreground (049 full figure exterior)
add(1.1, "P1 push point", "day", function(t, u, d, T)
  local v = rig("V5"); at(v, vg(-6.5, 6.6), vg(0, 0)); Act.play(v, "point", t + 0.1)
  local k = rig("K3"); at(k, vg(-3.6, 8.6), vg(0, 0)); Act.play(k, "turnLook", t)
  return OSCam.push("P1", { sub = v, size = "full", yaw = 35, roll = 1.5, still = true, fg = "Barrel" }, u, d, T)
end); S[#S].exp = -0.4   -- white cottage walls behind V5 clipped (8-9% blown)
-- O1 over Me's shoulder onto Gran shouting (010 two-shot dialogue)
local GSPOT, MSPOT = vg(-2, -14.6), vg(-2, -10.6)   -- O1 looks north: Gran's cottage fills the background, not the sky
add(1.0, "O1 ots Gran shouts", "day", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me")
  at(g, GSPOT, MSPOT); Act.play(g, "shout", t); mouth(g, 2)
  at(me, MSPOT, GSPOT); Act.play(me, "turnLook", 0)
  return OSCam.ots("O1", { speaker = g, listener = me, side = 1 }, u, d, T)
end); S[#S].exp = -0.5   -- Gran's white hair filled the frame and clipped
-- O2 reverse over Gran's shoulder: Me startled (052 waist-up emotion)
add(0.9, "O2 ots Me startled", "day", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me")
  at(g, GSPOT, MSPOT); Act.play(g, "nod", t)   -- an OTS listener keeps her arms down (flung arms covered the face line)
  at(me, MSPOT, GSPOT); Act.play(me, "startled", t)
  return OSCam.ots("O2", { speaker = me, listener = g, side = -1, off = 3.0 }, u, d, T)
end, SC)
-- P4 push full: Me kneels by the flowerbed (029 full figure in set, action). A knock at a wall left no room in front of the face: knock is tested in ActionTest
add(1.0, "P4 push kneel", "day", function(t, u, d, T)
  local me = rig("Me"); at(me, vg(3.2, -16.6), vg(6, -21)); Act.play(me, "kneel", t + 0.3)
  return OSCam.push("P4", { sub = me, size = "full", yaw = -40, fg = "Bush" }, u, d, T)
end, SC)
-- W2 establishing interior: Gran's home, Gran reaches to the shelf, Me carries the book in (000 establishing interior)
add(1.3, "W2 wide home", "home", function(t, u, d, T)
  local g = rig("Gran"); at(g, hm(-10.4, -1.2), hm(-14, -1.2)); Act.play(g, "reach", t + 0.1)
  local me = rig("Me"); wk(me, hm(-2, 6), hm(-2, 6) + V2(-1.2, -3.0), t, 2.4, "carry")
  P.Book:PivotTo(Act.handsCF(me, 0.1)); used[P.Book] = true
  return OSCam.wide("W2", { center = V(9596, 0.5, -1), yaw = -60, dist = 14, lens = 2.4, push = 0.14, pan = 0.12, fov = 64, aim = 3 }, u, d, T)
end)
-- J1-J3 jump-cut push: Me drops the basket, then cries (091 office dialogue jump-cut, 014 close-up peak)
local MJ, MJF = hm(4, 3.5), hm(9, -1)
local function meDrop(t)
  local me = rig("Me"); local s = me:GetScale()
  at(me, MJ, MJF); Act.play(me, "drop", math.min(t, 0.4)); solve(me)
  local held = Act.handsCF(me)
  if t >= 0.4 then
    resetJoints(me); at(me, MJ, MJF); Act.play(me, "drop", t)
    local tf = t - 0.4
    held = CFrame.new(held.X, math.max(held.Y - 30 * tf * tf, 0.5 + 0.55), held.Z) * (held - held.Position) * CFrame.Angles(0, 0, rad(math.min(tf * 200, 20)))
  end
  P.BasketEmpty:PivotTo(held); used[P.BasketEmpty] = true
  return me
end
local JO = function(me) return { sub = me, size = "full", yaw = -30, step = 0.3, fg = "Barrel" } end
add(0.7, "J1 jump drop", "home", function(t, u, d, T) local me = meDrop(t); return OSCam.jump("J", JO(me), 1, 3, u, d, T) end, SC)
add(0.6, "J2 jump cry", "home", function(t, u, d, T)
  meDrop(9); local me = rig("Me"); resetJoints(me); at(me, MJ, MJF); Act.play(me, "cry", t + 0.1)
  return OSCam.jump("J", JO(me), 2, 3, u, d, T) end, SC)
add(0.7, "J3 jump cry", "home", function(t, u, d, T)
  meDrop(9); local me = rig("Me"); resetJoints(me); at(me, MJ, MJF); Act.play(me, "cry", t + 0.7)
  return OSCam.jump("J", JO(me), 3, 3, u, d, T) end, SC)
-- P2 push waist: Gran sits down in the rocking chair (102 seated reaction)
add(1.2, "P2 push sit", "home", function(t, u, d, T)
  local g = rig("Gran"); local s = g:GetScale()
  local F = CHAIR + (hm(10, -0.85) - CHAIR).Unit * 1.8 * s; at(g, F, F + (hm(10, -0.85) - CHAIR).Unit * 5); Act.play(g, "sitDown", t, { seat = 1.75, back = 1.8 })
  return OSCam.push("P2", { sub = g, size = "waist", yaw = 15, dist = 6.5, aim = 3.3, fg = "Crate", to = V(CHAIR.X, 2.05 + 1.5 * s, CHAIR.Y) }, u, d, T)
end)
-- P5 push full: Gran gets up and hugs Me (136 emotional peak, pushed in slowly)
add(1.2, "P5 push hug", "home", function(t, u, d, T)
  local g, me = rig("Gran"), rig("Me")
  local gs, ms = g:GetScale(), me:GetScale()
  local c = hm(0.5, 4)
  at(g, c + V2(0.75 * gs, 0), c - V2(1, 0)); at(me, c - V2(0.75 * ms, 0), c + V2(1, 0))
  Act.play(g, "hug", t + 0.1); Act.play(me, "hug", t)
  return OSCam.push("P5", { sub = g, size = "full", yaw = 55, roll = -1.5, still = true, avoid = { me }, faceR = 0, fg = "Crate" }, u, d, T)   -- a hug puts the faces together: a thin face test
end, SC)
