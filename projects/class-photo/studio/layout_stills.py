"""Layout stills through the plan's lenses, beside Old Souls. Set REC_STUDIO to Class Photo's Studio id, then run."""
import math, os, sys, time
import cv2, numpy as np
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
OUT = "out/class-photo/stills"; os.makedirs(OUT, exist_ok=True)
# name: (set offset, lens x y z, aim x y z, fov, hide ceilings)
SHOTS = {"s1": (0, (20.2, -6.4, 2.4), (26.4, 11, 3.2), 62, 0), "s3": (0, (29, -24.8, 2.8), (24.6, 6, 3.6), 62, 0),
         "s1b": (0, (30.6, 17.6, 2.4), (27.6, 6, 2.9), 62, 0),    # not in the plan: from the door side, more of the class, no Miss Hale
         "s33": (0, (14, -3.2, 3), (0, 0, 2.6), 62, 0), "s9": (200, (1.5, 30.4, 2.4), (3.5, 8, 3.6), 62, 0),
         "s16": (200, (4.8, 25.6, 3.3), (6.4, 21.6, 3.3), 62, 0), "above": (0, (14, -3.6, 62), (14, -3.5, 0), 50, 1)}
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60)
HOLES = """local c = workspace.CurrentCamera; local v = c.ViewportSize; local n, miss = 0, {}
for i = 1, 60 do for j = 1, 100 do local x = v.X / 2 + (i / 61 - 0.5) * v.Y * 9 / 16; local r = c:ViewportPointToRay(x, j / 101 * v.Y)
n += 1; if not workspace:Raycast(r.Origin, r.Direction * 500) then table.insert(miss, string.format("%.2f,%.2f", i / 61, j / 101)) end end end
return (#miss == 0 and "closed" or "OPEN") .. ": " .. #miss .. " of " .. n .. " rays hit nothing " .. table.concat(miss, " ", 1, math.min(3, #miss))"""
COUNT = """local m, n = {}, 0; for _, d in workspace:GetDescendants() do if d:IsA("BasePart") then local k = d.Name:gsub("%d+", ""):gsub("rc ", "")
m[k] = (m[k] or 0) + 1 end end return string.format("desks %d, seats %d, named coats %d, bare pegs %d, classmates %d, Junie %d, hall photos %d, red boys in them %d",
m.desk or 0, m.seat or 0, m["coat "] or 0, m["bare peg"] or 0, m["kid head"] or 0, m["Junie head"] or 0, m["hall photo "] or 0, m["red boy "] or 0)"""
ROOM = """local out = {}; for _, s in { { "classroom", Vector3.new(14, 6, 5) }, { "hallway", Vector3.new(200, 9, -20) } } do for _, d in { { "up", 0, 1, 0 }, { "down", 0, -1, 0 }, { "east", 1, 0, 0 }, { "west", -1, 0, 0 }, { "north", 0, 0, -1 }, { "south", 0, 0, 1 } } do
local h = workspace:Raycast(s[2], Vector3.new(d[2], d[3], d[4]) * 200); table.insert(out, s[1] .. " " .. d[1] .. ": " .. (h and h.Instance.Name or "NOTHING")) end end return table.concat(out, "; ")"""
opened = 0
try:
    assert "true" in s.luau("return tostring(workspace:GetAttribute('ClassPhoto'))"), "not Class Photo's place"
    for n, (ox, p, a, fov, hide) in SHOTS.items():
        v = lambda q: f"Vector3.new({ox + q[0]},{q[2]},{-q[1]})"
        up = ",Vector3.new(0,0,-1)" if hide else ""
        s.luau(f"""for _, d in workspace:GetDescendants() do if d.Name:find('ceiling') then d.Transparency = {hide}; d.CastShadow = {'false' if hide else 'true'} end end
local c = workspace.CurrentCamera; c.CameraType = Enum.CameraType.Scriptable; c.FieldOfView = {fov}; c.CFrame = CFrame.lookAt({v(p)}, {v(a)}{up}); task.wait(0.4)""")
        im = cv2.imdecode(np.frombuffer(s.capture(n), np.uint8), 1); h, w = im.shape[:2]
        if not hide: said = s.luau(HOLES); opened += "OPEN" in said; print("  ", n, said)
        if not hide: k = int(h * 9 / 16); im = im[:, (w - k) // 2:(w + k) // 2]
        cv2.imwrite(f"{OUT}/{n}.jpg", im, [1, 92]); print(n, (w, h), "spread", int(im.std()))
    print(s.luau(COUNT)); print(s.luau(ROOM))
finally:
    s.luau("for _, d in workspace:GetDescendants() do if d.Name:find('ceiling') then d.Transparency = 0; d.CastShadow = true end end workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed"); s.close()
def cell(f, t):
    im = cv2.resize(cv2.imread(f), (360, 640)); cv2.rectangle(im, (0, 0), (360, 30), (20, 20, 20), -1); cv2.putText(im, t, (8, 21), 0, 0.55, (255, 255, 255), 1, cv2.LINE_AA); return im
R = "out/ref/"
rows = [[(R + "deep_hexed/os_2fps/00112.jpg", "OLD SOULS classroom"), (f"{OUT}/s1.jpg", "OURS shot 1"), (f"{OUT}/s3.jpg", "OURS shot 3"), (f"{OUT}/s33.jpg", "OURS shot 33, last")],
        [(R + "deep_ghost/os_2fps/00279.jpg", "OLD SOULS long hall"), (f"{OUT}/s9.jpg", "OURS shot 9"), (f"{OUT}/s16.jpg", "OURS shot 16, end"), (f"{OUT}/s1b.jpg", "OPTION for shot 1, not in plan")]]
cv2.imwrite("out/class-photo/layout vs Old Souls.jpg", np.vstack([np.hstack([cell(*c) for c in r]) for r in rows]), [1, 88])
print(f"{opened} stills with open sky" if opened else "every still closed"); sys.exit(1 if opened else 0)
