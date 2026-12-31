-- s31: two walls of children bleating at one girl
local function horns(r) R.j(r, "LA", 172, 26) R.j(r, "RA", 172, 26) R.j(r, "NK", 10, 0, 0) end local names, faces = { "K1", "K2", "K3", "K4", "K5", "K6" }, { "yell", "laugh", "grin", "yell", "roar", "laugh" }
for i = 0, 5 do for _, s in { -1, 1 } do local r = stand(names[(i * 2 + (s > 0 and 3 or 0)) % 6 + 1], s * (3.7 + (i % 2) * .5), 6 - i * 2.9, s > 0 and 128 or 232, faces[(i + (s > 0 and 2 or 0)) % 6 + 1]) if (i + s) % 3 ~= 0 then horns(r) else R.j(r, "RA", 92, 6) R.j(r, "LA", 20, 24) end end end
for i = 0, 4 do for _, s in { -1, 1 } do local r = stand(names[(i * 5 + (s > 0 and 1 or 4)) % 6 + 1], s * (6.1 + (i % 2) * .7), 4.6 - i * 3.1, s > 0 and 136 or 224, faces[(i * 2 + 1) % 6 + 1]) horns(r) end end
local w = stand("Wren", 0, .6, 180, "sad") R.j(w, "LA", 52, -20) R.j(w, "RA", 52, -20) R.j(w, "LL", 16, 0) R.j(w, "RL", -16, 0) R.j(w, "NK", -22, 0, 0) task.wait() W.mittens(w, 1.1)
