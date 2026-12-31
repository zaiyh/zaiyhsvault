-- The camera test (2026-12-31): the same acting (S.a, code), three moves, each made as a formula here (k1-k3) and as a few eased keys in Moon Animator (m1-m3).
local LEN = 89 / 30 local function mix(a, b, u) return a + (b - a) * u end
local function orb(L, d, yaw, h, fov, roll) local y = rad(yaw) local p = L + V(math.sin(y) * d, h, math.cos(y) * d) return CFrame.lookAt(o + p, o + L) * A(0, 0, rad(roll or 0)), fov end
local CAM = {}
-- 1 arc: round the pair and closer, even speed, ends where his face shows
function CAM.k1(t) local e = t / LEN return orb(V(.25, 3.05 + .2 * e, .3), mix(13.4, 10.6, e), mix(-18, -52, e), mix(.4, 1.3, e), 42, mix(1.5, -1.5, e)) end
-- 2 glide: a wide that slides along the bridge, things near the lens go past
function CAM.k2(t) local e = t / LEN local p, l = V(mix(-4.6, 3.4, e), mix(2.2, 3.6, e), mix(25, 23, e)), V(mix(-.7, .7, e), 4.4, 0) return CFrame.lookAt(o + p, o + l), 42 end
-- 3 story: close on the knot, a jolt with roll on the hard pull (1.85), then back and up to show how alone they are
function CAM.k3(t) local hit = t > 1.72 and math.exp(-5 * math.max(0, t - 1.85)) * math.min(1, (t - 1.72) / .13) or 0 local g = sm(2.05, 3.5, t) local e = t / LEN
	return orb(V(.2, 3.55, .5):Lerp(V(0, 4.1, 0), g), mix(7.4 - .9 * e - .8 * hit, 25, g), mix(-34 + 6 * e, -20, g), mix(.5, 3.2, g), 38 + 4 * g, 2 + 4.5 * hit - 2 * g) end
O.CAM = CAM
for i = 1, 3 do S["k" .. i] = function() local f = S.a() return function(t) f(t) local cf, fov = CAM["k" .. i](t) local c = workspace.CurrentCamera c.CFrame, c.FieldOfView, c.Focus = cf, fov, cf * CF(0, 0, -8) end end
	S["m" .. i] = function() local f = S.a() local K = game.HttpService:JSONDecode(SS.CapeClips.cam3.Value) return function(t) f(t) local k = K[(i - 1) * 90 + math.clamp(math.floor(t * 30 + .5), 0, 89) + 1] local cf = CF(table.unpack(k, 2)) local c = workspace.CurrentCamera c.CFrame, c.FieldOfView, c.Focus = cf, k[1], cf * CF(0, 0, -8) end end end
