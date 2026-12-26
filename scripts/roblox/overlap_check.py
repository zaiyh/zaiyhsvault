"""Pass-through scan: steps the Shots timeline in Studio and reports actors whose torso/head/legs sit inside another
actor or inside a solid set part (walls, furniture, the well), ranked by how close to the lens and whether in view.
zaiyh 2026-12-13: "check for characters passing through each other and running through objects ... make everything right".
usage: python scripts/roblox/overlap_check.py <Shots.lua> [--step 6] [--from F] [--to F]   (pushes Shots first)"""
import argparse, os, sys
import checklog  # the check ticks its own box in projects/<video>/checks.json
sys.path.insert(0, os.path.dirname(__file__))
from studio_mcp import Studio
from studio_rec import push, STUDIO

SID = os.environ.get("STUDIO_ID", STUDIO)   # one id for every script: studio_rec.STUDIO
SCAN = r'''
local S = require(game.ServerStorage.Shots:Clone())
local F0, F1, STEP = %d, %d, %d
local BODY = { Torso = true, Head = true, ["Left Leg"] = true, ["Right Leg"] = true }
local AF = S.ACTORS or workspace.Actors   -- a shot module may name its own folders (Shield Summon: SSActors / SSProps)
local SKIP = { S.PROPS or workspace:FindFirstChild("ShotProps") }   -- held props (lantern, stones) are meant to touch hands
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
  -- LENS (The Well v1: 41 pops where the camera went through walls mid-move; only the 55%% frame had been checked)
  do
    local lp = OverlapParams.new(); lp.FilterType = Enum.RaycastFilterType.Exclude; lp.FilterDescendantsInstances = SKIP
    for _, h in workspace:GetPartBoundsInRadius(cf.Position, 0.3, lp) do
      if h.Transparency < 0.6 and h.Size.Magnitude > 0.6 then table.insert(out, string.format("%%d|%%s|LENS|inside|%%s|0|V|27", f, code, h:GetFullName():sub(-30))); break end
    end
    local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.FilterDescendantsInstances = SKIP
    local hit = workspace:Raycast(cf.Position, cf.LookVector * 2.2, rp)
    if hit and hit.Instance.Transparency < 0.6 and not hit.Instance:IsDescendantOf(AF) then
      table.insert(out, string.format("%%d|%%s|LENS|wall %%.1f studs ahead|%%s|0|V|27", f, code, hit.Distance, hit.Instance.Name))
    end
    local seen = 0
    for _, r in AF:GetChildren() do
      local hd = r:FindFirstChild("Head")
      if hd and hd.Position.Y > -100 then
        local rel = hd.Position - cf.Position; local along = rel:Dot(cf.LookVector)
        if along > 0.3 and math.abs(rel:Dot(cf.UpVector)) < along * tv and math.abs(rel:Dot(cf.RightVector)) < along * tv * 9 / 16 then
          local rr = RaycastParams.new(); rr.FilterType = Enum.RaycastFilterType.Exclude; rr.FilterDescendantsInstances = { r, table.unpack(SKIP) }
          local b = workspace:Raycast(cf.Position, rel, rr)
          if not b or b.Instance.Transparency >= 0.6 then seen += 1 end
        end
      end
    end
    if seen == 0 then table.insert(out, string.format("%%d|%%s|LENS|no face in view|-|0|V|0", f, code)) end
  end
  for _, r in AF:GetChildren() do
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
            local isActor = h:IsDescendantOf(AF)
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
    s = Studio(SID)
    s.luau('local P = workspace:FindFirstChild("ShotProps"); if P then for _, c in P:GetChildren() do c:SetAttribute("OC_was", true) end end return 0')
    push(s, a.shots)
    total = a.f1 or int(s.luau("local S = require(game.ServerStorage.Shots:Clone()); return S.total or S.frames or (S.count and S.count()) or 0") or 0) or 6840
    rows = []
    for f in range(a.f0, total, 150):
        txt = s.luau(SCAN % (f, min(f + 149, total - 1), a.step))
        new = [l.split("|") for l in txt.splitlines() if l.strip()]
        bad = [r for r in new if len(r) < 5]
        if bad: sys.exit(f"overlap_check: Studio returned a non-row for frames {f}-{f + 149}: {len(bad)} bad of {len(new)}: {txt[:400]!r}")
        rows += new
    # leave the place as it was: the last scene's props stayed in the set and were recorded into approved shots (2026-12-26)
    left = s.luau("""local S = require(game.ServerStorage.Shots:Clone()); if S.finish then pcall(S.finish) end
local P = S.PROPS or workspace:FindFirstChild("ShotProps"); local n = 0; if P then for _, c in P:GetChildren() do if c:GetAttribute("OC_was") then c:SetAttribute("OC_was", nil) else c:Destroy(); n += 1 end end end; return n""")
    print(f"cleaned up {left} leftover props"); s.close()
    # one line per (shot, actor, what it is inside), worst first: in view and near
    agg = {}
    lens = [r for r in rows if r[2] == "LENS"]; rows = [r for r in rows if r[2] != "LENS"]
    la = {}
    for fr, code, _, kind, part, *_ in lens:
        la.setdefault((code, kind.split(" ")[0] if kind.startswith("wall") else kind), []).append((int(fr), part))
    for (code, kind), v in sorted(la.items(), key=lambda kv: kv[1][0][0]):
        sev = "INFO" if kind == "no face in view" else "LENS"
        print(f"{sev} {code:4} {kind:16} {v[0][1][:30]:30} frames {v[0][0]}-{v[-1][0]} (x{len(v)})")
    print(f"{sum(1 for (c, k) in la if k != 'no face in view')} shots with the lens in or against a part (each is a FAIL: re-solve or move the path)")
    for fr, code, actor, part, hit, dist, vis, dp in rows:
        k = (code, actor, hit)
        e = agg.setdefault(k, {"frames": [], "parts": set(), "dist": 999, "vis": False, "dp": 0}); e["dp"] = max(e["dp"], int(dp))
        e["frames"].append(int(fr)); e["parts"].add(part); e["dist"] = min(e["dist"], float(dist)); e["vis"] |= vis == "V"
    items = sorted(agg.items(), key=lambda kv: (not kv[1]["vis"], kv[1]["dist"]))
    for (code, actor, hit), e in items:
        sev = "FIX " if e["vis"] and e["dist"] < 25 else ("far " if e["vis"] else "off ")
        print(f"{sev}{code:4} {actor:7} in {hit:24} {','.join(sorted(e['parts'])):28} frames {e['frames'][0]}-{e['frames'][-1]} (x{len(e['frames'])}) dist {e['dist']:.0f} depth {e['dp']}/27")
    nfix = sum(1 for _, e in items if e['vis'] and e['dist'] < 25); nlens = sum(1 for (c, k) in la if k != 'no face in view')
    print(f"{nfix} to fix in view, {len(items)} total")
    ok = nfix == 0 and nlens == 0; print("RESULT:", "PASS" if ok else "FAIL")
    if not (a.f0 or a.f1): checklog.record("overlap_check", ok, f"{nlens} LENS shots, {nfix} to fix", a.shots)   # whole timeline only
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
