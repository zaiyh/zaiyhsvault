-- New-look set test (lab/old-souls-deep-look.md): library/sets/living_room (workspace.SetLiving), night, warm.
-- Gran on the sofa, a kid comes in from the hall. Every shot is lit by the room's own lamps plus a warm face key.
local CUR = ""
SETS.living = { mood = "home", y0 = 8, floor = 0, fill = 0.8, exp = -1.4 }
local t0 = 0
local function add(d, name, set, fn, emo) shot(t0, d, name, set, fn, emo); t0 += d end
local function lv(x, z) return Vector2.new(10400 + x, z) end
local WARM = Color3.fromRGB(255, 228, 204)
local function warmKey()   -- low ambient: the lamps light the room in pools, like his (flat ambient washed the walls white)
  P.Fill.PointLight.Color = WARM
  Lighting.Ambient = Color3.fromRGB(48, 46, 46); Lighting.OutdoorAmbient = Color3.fromRGB(40, 40, 48)
  local cc = Lighting:FindFirstChildWhichIsA("ColorCorrectionEffect"); if cc then cc.TintColor = Color3.new(1, 1, 1); cc.Contrast = 0 end
end
local function gran(t)   -- Gran seated on the middle cushion (seat top y 2.0)
  local g = rig("Gran"); local s = g:GetScale()
  local F = lv(-2, -8.2 + 1.8 * s); at(g, F, lv(-2, 6)); Act.play(g, "sitDown", 3, { seat = 2.0, back = 1.8 })
  return g
end
local KID = "K1"
-- faces in his style (scripts/roblox/anime_faces.py, 2026-12-13): workspace attribute AnimeFaces = true turns them on (A/B test)
local AF = { happy = { [0] = "rbxassetid://85686454539702", "rbxassetid://132596075782003", "rbxassetid://89650147068995" },
  worried = { [0] = "rbxassetid://86792006689931", "rbxassetid://90584049002233", "rbxassetid://127747607216282" } }
do local ids = {}; for _, s in AF do for _, x in s do local v = Instance.new("Decal"); v.Texture = x; ids[#ids + 1] = v end end
  pcall(function() game:GetService("ContentProvider"):PreloadAsync(ids) end) end
local function aface(r, emo, T, talking)
  if not workspace:GetAttribute("AnimeFaces") then return end
  local d = r.Head:FindFirstChildOfClass("Decal"); if not d then return end
  d.Texture = AF[emo][talking and ({ 0, 1, 2, 1 })[math.floor(T * 9) % 4 + 1] or 0]
end

-- W1 establishing: the room, Gran on the sofa, the kid comes in from the hall (044 / 000 establishing)
add(1.5, "W1 wide living", "living", function(t, u, d, T)
  warmKey(); local g = gran(t); Act.play(g, "nod", t)
  local k = rig(KID); walk(k, lv(-11.5, -7.5), lv(-7.5, -3.2), t, { speed = 2.8 / k:GetScale() })
  return OSCam.wide("W1L", { center = Vector3.new(10399, 0.5, -5), yaw = 0, dist = 19, lens = 3.0, push = 0.2, pan = 0.16, roll = 1 }, u, d, T)
end)
-- P1 held waist shot of Gran on the sofa, talking (052 waist-up, still)
add(1.2, "P1 Gran talks", "living", function(t, u, d, T)
  warmKey(); local g = gran(t); Act.play(g, "talk", t); mouth(g, 2); aface(g, "worried", T, true)
  return OSCam.push("P1L", { sub = g, size = "waist", yaw = 20, aim = 3.4, to = Vector3.new(10398, 2 + 1.5 * g:GetScale(), -8.2) }, u, d, T)
end)
-- P2 the kid points off toward the front door, bookshelf behind (049 full figure push); the point turns his head toward +Z, so the lens goes that side
add(1.1, "P2 kid points", "living", function(t, u, d, T)
  warmKey(); local k = rig(KID); at(k, lv(-7, -1), lv(4, 6)); Act.play(k, "point", t + 0.1); aface(k, "happy", T, false)
  return OSCam.push("P2L", { sub = k, size = "full", yaw = -40 }, u, d, T)
end)
-- O1 over the kid's shoulder onto Gran (010 two-shot dialogue)
add(1.1, "O1 ots Gran", "living", function(t, u, d, T)
  warmKey(); local g = gran(t); Act.play(g, "talk", t); mouth(g, 2); aface(g, "worried", T, true)
  local k = rig(KID); at(k, lv(-6.2, -1.6), lv(-2, -8))
  return OSCam.ots("O1L", { speaker = g, listener = k, side = 1, off = 2.4 }, u, d, T)
end)
-- P3 the kid at the window talks, the lit street behind (052 waist-up)
add(1.2, "P3 kid window", "living", function(t, u, d, T)
  warmKey(); local k = rig(KID); at(k, lv(8, -9.2), lv(0, 6)); Act.play(k, "talk", t); mouth(k, 2); aface(k, "happy", T, true)
  return OSCam.push("P3L", { sub = k, size = "full", yaw = 0 }, u, d, T)
end); S[#S].exp = 0.4; S[#S].fill = 2.2   -- backlit by the window: a strong key on his face (Old Souls lights faces)
