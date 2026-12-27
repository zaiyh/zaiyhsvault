"""Puts the R6 clip library (assets/mixamo/r6/*.json) into the open place as ReplicatedStorage.MixamoR6, one clip per call.
usage: REC_STUDIO=<id> push_anims.py [most KB per clip, default 40]     same tree as r6_anims_to_rbxm.py (its own code builds it)"""
import glob, os, sys, tempfile, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio
R = os.path.dirname(os.path.abspath(__file__)); most = int(sys.argv[1]) if len(sys.argv) > 1 else 40
code = compile(open(os.path.join(R, "r6_anims_to_rbxm.py"), encoding="utf-8").read().replace("def write_rbxm(", "def _unused("), "r6", "exec")
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=100); n = 0
try:
    s.luau("local f = game.ReplicatedStorage:FindFirstChild('MixamoR6') or Instance.new('Folder'); f.Name = 'MixamoR6'; f:ClearAllChildren(); f.Parent = game.ReplicatedStorage; return 1")
    for p in sorted(glob.glob(os.path.join(R, "..", "..", "assets", "mixamo", "r6", "*.json"))):
        if os.path.getsize(p) > most * 1024: print("left out (big):", os.path.basename(p)); continue
        d = tempfile.mkdtemp(); shutil.copy(p, d); got = []; argv = sys.argv; sys.argv = ["x", d, os.path.join(R, "r6_anims_to_rbxm.py")]   # the last one is only measured, never written
        try: exec(code, {"__name__": "__main__", "write_rbxm": lambda path, i: got.append(i)})
        finally: sys.argv = argv; shutil.rmtree(d)
        L = []
        for c, q, par in got[0][1:]:
            if c == "Pose": pos, rot = q["CFrame"][1]; L.append(f"{par}|P|{q['Name'][1]}|" + ",".join(f"{v:.4g}" for v in (*pos, *rot)))
            elif c == "Keyframe": L.append(f"{par}|K|{q['Time'][1]:.4f}|")
            else: L.append(f"{par}|S|{q['Name'][1]}|{q['Loop'][1]}")
        print(s.luau("local I = { [0] = game.ReplicatedStorage.MixamoR6 }; local n = 0; for l in ([==[" + "\n".join(L) + """]==]):gmatch("[^\\n]+") do n += 1; local p, k, a, b = l:match("^(%d+)|(%a)|([^|]*)|(.*)$"); local o
          if k == "S" then o = Instance.new("KeyframeSequence"); o.Name = a; o.Loop = b == "True"; o.Priority = Enum.AnimationPriority.Action elseif k == "K" then o = Instance.new("Keyframe"); o.Time = tonumber(a)
          else o = Instance.new("Pose"); o.Name = a; local v = b:split(","); for i, x in v do v[i] = tonumber(x) end; o.CFrame = CFrame.new(unpack(v)) end; o.Parent = I[tonumber(p)]; I[n] = o end; return I[1].Name .. " " .. n""")); n += 1
finally: s.close()
assert n, "no clips"; print(n, "clips")
