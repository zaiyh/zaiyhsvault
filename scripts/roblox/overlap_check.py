"""Pass-through scan: steps the Shots timeline in Studio and reports actors whose torso/head/legs sit inside another
actor or inside a solid set part (walls, furniture, the well), ranked by how close to the lens and whether in view.
zaiyh 2026-12-13: "check for characters passing through each other and running through objects ... make everything right".
usage: python scripts/roblox/overlap_check.py <Shots.lua> [--step 6] [--from F] [--to F]   (pushes Shots first)"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from studio_mcp import Studio
from studio_rec import push

SID = os.environ.get("STUDIO_ID", "3d1b6c90-5281-44a0-945d-9d8aae713e1a")
SCAN = r'''
local S = require(game.ServerStorage.Shots:Clone())
local F0, F1, STEP = %d, %d, %d
local BODY = { Torso = true, Head = true, ["Left Leg"] = true, ["Right Leg"] = true }
local SKIP = { workspace.ShotProps }   -- held props (lantern, stones) are meant to touch hands
local out = {}
-- how deep: share of 27 points through the limb (0.8 of its box) that lie inside the other part; a touch scores 0-2
local function depth(b, h)
  local n = 0
  for x = -1, 1 do for y = -1, 1 do for z = -1, 1 do
    local p = b.CFrame:PointToWorldSpace(b.Size * Vector3.new(x, y, z) * 0.4)
    local q = h.CFrame:PointToObjectSpace(p); local s = h.Size / 2
    if math.abs(q.X) < s.X and math.abs(q.Y) < s.Y and math.abs(q.Z) < s.Z then n += 1 end
  end end end
  return n
end
for f = F0, F1, STEP do
  local name = S.frame(f); local code = name:match("^%%d+ (%%S+)") or "?"
  local cf = S.view.cf; local tv = math.tan(math.rad(S.view.vfov / 2))
  for _, r in workspace.Actors:GetChildren() do
    local hd = r:FindFirstChild("Head")
    if hd and hd.Position.Y > -100 then
      local rel = hd.Position - cf.Position; local along = rel:Dot(cf.LookVector)
      local inView = along > 0.3 and math.abs(rel:Dot(cf.UpVector)) < along * tv * 1.05 and math.abs(rel:Dot(cf.RightVector)) < along * tv * 9 / 16 * 1.05
      local op = OverlapParams.new(); op.FilterType = Enum.RaycastFilterType.Exclude
      op.FilterDescendantsInstances = { r, table.unpack(SKIP) }
      for bn in BODY do
        local b = r:FindFirstChild(bn)
        if b then
          local footY = b.Position.Y - b.Size.Y / 2
          for _, h in workspace:GetPartsInPart(b, op) do
            local other = h:FindFirstAncestorOfClass("Model")
            local isActor = h:IsDescendantOf(workspace.Actors)
            local hit
            if isActor then
              if BODY[h.Name] then hit = "actor:" .. other.Name end
            elseif h.Transparency < 0.6 and h.Size.Magnitude > 0.6 then
              local top = h.Position.Y + h.Size.Y / 2
              -- ground / seat under a leg is fine: only count parts that reach above the bottom quarter of the limb
              if not (bn:find("Leg") and top < footY + b.Size.Y * 0.35) and not (bn == "Torso" and top < footY + 0.3) then
                hit = "set:" .. h.Name
              end
            end
            local dp = hit and depth(b, h) or 0
            if hit and dp >= 3 then
              table.insert(out, string.format("%%d|%%s|%%s|%%s|%%s|%%.0f|%%s|%%d", f, code, r.Name, bn, hit, along, inView and "V" or "-", dp))
            end
          end
        end
      end
    end
  end
end
return table.concat(out, "\n")
'''

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("shots"); ap.add_argument("--step", type=int, default=6)
    ap.add_argument("--from", dest="f0", type=int, default=0); ap.add_argument("--to", dest="f1", type=int, default=0)
    a = ap.parse_args()
    s = Studio(SID); push(s, a.shots)
    total = a.f1 or int(s.luau("local S = require(game.ServerStorage.Shots:Clone()); return S.total or S.frames or 0") or 0) or 6840
    rows = []
    for f in range(a.f0, total, 150):
        txt = s.luau(SCAN % (f, min(f + 149, total - 1), a.step))
        rows += [l.split("|") for l in txt.splitlines() if l.strip()]
    s.close()
    # one line per (shot, actor, what it is inside), worst first: in view and near
    agg = {}
    for fr, code, actor, part, hit, dist, vis, dp in rows:
        k = (code, actor, hit)
        e = agg.setdefault(k, {"frames": [], "parts": set(), "dist": 999, "vis": False, "dp": 0}); e["dp"] = max(e["dp"], int(dp))
        e["frames"].append(int(fr)); e["parts"].add(part); e["dist"] = min(e["dist"], float(dist)); e["vis"] |= vis == "V"
    items = sorted(agg.items(), key=lambda kv: (not kv[1]["vis"], kv[1]["dist"]))
    for (code, actor, hit), e in items:
        sev = "FIX " if e["vis"] and e["dist"] < 25 else ("far " if e["vis"] else "off ")
        print(f"{sev}{code:4} {actor:7} in {hit:24} {','.join(sorted(e['parts'])):28} frames {e['frames'][0]}-{e['frames'][-1]} (x{len(e['frames'])}) dist {e['dist']:.0f} depth {e['dp']}/27")
    print(f"{sum(1 for _, e in items if e['vis'] and e['dist'] < 25)} to fix in view, {len(items)} total")

if __name__ == "__main__":
    main()
