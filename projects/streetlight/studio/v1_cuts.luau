-- the first frame of every shot, as "<shot> <frame>" lines (video_check --cuts). Needs ServerStorage.Shots pushed.
local M = require(game.ServerStorage.Shots:Clone())
local o, last = {}, nil
for i = 0, M.count() - 1 do
  local s = M.frame(i):match("^%d+ (%S+)")
  if s ~= last then o[#o + 1] = s .. " " .. i; last = s end
end
M.finish()
return table.concat(o, "\n")
