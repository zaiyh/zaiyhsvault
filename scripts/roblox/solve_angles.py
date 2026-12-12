"""Solve every subject shot's camera angle on the REAL final camera (name-bell v2, 2026-12-12).

For each shot whose camera comes from close(), pose the shot at its middle frame in Studio with a forced orbit offset,
then score the frame from the camera Studio actually ended up with: anything nearer than the subject over the middle
of the 9:16 frame, anything over the face (the subject's own arms count), and whether the face points at the lens.
The best offset per shot is written into the PICK table of the Shots file, which close() then uses.

  python scripts/roblox/solve_angles.py projects/name-bell/studio/Shots.lua [--only D1,G7,...]
"""
import argparse, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OFFS = [0, 15, -15, 30, -30, 45, -45, 60, -60, 80, -80, 100, -100]

LUAU = r"""
local S = require(game.ServerStorage.Shots:Clone())
local V = Vector3.new
local function blocked(a, b, ex)
  for _ = 1, 8 do
    local rp = RaycastParams.new(); rp.FilterType = Enum.RaycastFilterType.Exclude; rp.FilterDescendantsInstances = ex
    local hit = workspace:Raycast(a, b - a, rp)
    if not hit then return false end
    if hit.Instance.Transparency < 0.6 then return true end
    table.insert(ex, hit.Instance)
  end
  return true
end
local function score(r)
  local cam = workspace.CurrentCamera; local cf = cam.CFrame; local p = cf.Position
  local ty = math.tan(math.rad(cam.FieldOfView / 2)); local tx = ty * 9 / 16
  local h = r.Head.Position; local near = (h - p).Magnitude - 1.2; local bad = 0
  for _, gx in { -0.55, -0.18, 0.18, 0.55 } do for _, gy in { -0.6, -0.2, 0.2, 0.6 } do
    local dir = cf:VectorToWorldSpace(V(gx * tx, gy * ty, -1)).Unit
    if blocked(p, p + dir * near, { r, cam }) then bad += 1 end
  end end
  local own = { cam, r.Head, r.Torso }
  for _, x in r:GetChildren() do if x:IsA("Accessory") then table.insert(own, x) end end
  local fc = CFrame.lookAt(p, h); local s = r:GetScale()
  for _, o in { V(0, 0, 0), V(-0.6, 0, 0), V(0.6, 0, 0), V(0, 0.5, 0), V(0, -0.5, 0) } do
    if blocked(p, h + fc:VectorToWorldSpace(o * s), table.clone(own)) then bad += 3 end
  end
  if (h - p).Magnitude < 2.2 * r:GetScale() then bad += 30 end   -- a wall pushed the lens into the face (B19 showed only a mouth)
  local fd = r.Head.CFrame.LookVector; local to = (p - h).Unit
  local dot = fd.X * to.X + fd.Z * to.Z
  if dot < 0.35 then bad += 12 + (0.35 - dot) * 20 end
  return bad
end
local out = {}
for _, job in JOBS do
  local code, f = job[1], job[2]
  table.clear(S.CLEAR); S.FORCE = nil; S.frame(f)
  local subj
  for k in S.CLEAR do if k:sub(1, #code) == code and k:sub(-1) ~= "k" then subj = k:sub(#code + 1) end end
  if subj then
    local best, bo, base = math.huge, 0, nil
    for _, off in OFFS do
      table.clear(S.CLEAR); S.FORCE = { [code] = off }; S.frame(f)
      local b = score(workspace.Actors[subj]) + math.abs(off) / 100
      if off == 0 then base = b end
      if b < best then best, bo = b, off end
    end
    table.insert(out, ("%s=%d (%.1f -> %.1f)"):format(code, bo, base, best))
  end
end
S.FORCE = nil; S.finish()
return table.concat(out, "\n")
"""


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("shots"); ap.add_argument("--only", default="")
    a = ap.parse_args()
    words = [os.path.join(os.path.dirname(a.shots), f) for f in os.listdir(os.path.dirname(a.shots)) if f.endswith("Words.lua")][0]
    times = subprocess.run([sys.executable, os.path.join(HERE, "..", "shot_times.py"), a.shots, words], capture_output=True, text=True).stdout
    rows = [l.strip().split(None, 1) for l in times.splitlines() if l.strip()]
    end = float(re.search(r"M\.END\s*=\s*([\d.]+)", open(a.shots, encoding="utf8").read()).group(1))
    ts = [float(r[0]) for r in rows] + [end]
    jobs = [(r[1].split()[0], int((ts[k] + (ts[k + 1] - ts[k]) * 0.55) * 30)) for k, r in enumerate(rows)]
    if a.only: jobs = [j for j in jobs if j[0] in a.only.split(",")]
    picks = {}
    for i in range(0, len(jobs), 8):    # a batch per call keeps Studio responsive
        chunk = jobs[i:i + 8]
        src = LUAU.replace("JOBS", "{" + ", ".join(f'{{"{c}", {f}}}' for c, f in chunk) + "}").replace("OFFS", "{" + ", ".join(map(str, OFFS)) + "}")
        with tempfile.NamedTemporaryFile("w", suffix=".luau", delete=False, encoding="utf8") as t: t.write(src)
        res = subprocess.run([sys.executable, os.path.join(HERE, "run_luau.py"), t.name], capture_output=True, text=True)
        os.unlink(t.name)
        for line in res.stdout.splitlines():
            m = re.match(r"(\w+)=(-?\d+) \(([\d.]+) -> ([\d.]+)\)", line.strip())
            if m: picks[m.group(1)] = int(m.group(2)); print(line.strip())
        if res.returncode: print(res.stdout[-400:], res.stderr[-400:])
    src = open(a.shots, encoding="utf8").read()
    old = dict(re.findall(r"(\w+) = (-?\d+)", re.search(r"local PICK = \{([^}]*)\}", src).group(1)))
    old.update({k: str(v) for k, v in picks.items()})
    table = "local PICK = { " + ", ".join(f"{k} = {v}" for k, v in sorted(old.items())) + " }"
    src = re.sub(r"local PICK = \{[^}]*\}", table, src, count=1)
    open(a.shots, "w", encoding="utf8", newline="").write(src)
    print(f"{len(picks)} shots solved -> PICK in {a.shots}")


if __name__ == "__main__":
    main()
