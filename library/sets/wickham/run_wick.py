"""Run one Wickham stage in Studio: common.luau + <stage>.luau, helpers spliced by run_set.py.
usage: .venv\\Scripts\\python.exe library/sets/wickham/run_wick.py <stage[+stage]> [timeout]   (needs REC_STUDIO)"""
import os, sys, subprocess
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..", "..")
stage = sys.argv[1]; t = sys.argv[2] if len(sys.argv) > 2 else "300"
src = "\n".join(open(os.path.join(here, f + ".luau"), encoding="utf-8").read() for f in ["common"] + stage.split("+"))
out = os.path.join(root, "out", "streetlight", "wick", "wick_" + stage.replace("+", "_") + ".luau"); os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(src)
sys.exit(subprocess.call([sys.executable, os.path.join(root, "scripts", "roblox", "run_set.py"), out, t]))
