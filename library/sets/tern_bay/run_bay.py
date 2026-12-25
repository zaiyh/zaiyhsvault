"""Run one Tern Bay stage in Studio: common.luau + <stage>.luau, helpers spliced by run_set.py, and plots.py's table
spliced at a '-- @plots' line. usage: .venv\\Scripts\\python.exe library/sets/tern_bay/run_bay.py <stage[+stage]> [timeout]
(needs REC_STUDIO). 'terrain' runs alone and first: run_luau.py library/sets/tern_bay/terrain.luau 400 projects/memory-shop
--dry writes the spliced file and stops (a check that needs no Studio)."""
import os, sys, subprocess
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..", "..")
sys.path.insert(0, here)
import plots
args = [a for a in sys.argv[1:] if a != "--dry"]
stage = args[0]; t = args[1] if len(args) > 1 else "300"
src = "\n".join(open(os.path.join(here, f + ".luau"), encoding="utf-8").read() for f in ["common"] + stage.split("+"))
assert src.count("-- @plots") <= 1
src = src.replace("-- @plots", plots.lua())
out = os.path.join(root, "out", "memory-shop", "bay", "bay_" + stage.replace("+", "_") + ".luau"); os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(src)
if "--dry" in sys.argv:
    print(os.path.normpath(out), len(src.splitlines()), "lines"); sys.exit(0)
sys.exit(subprocess.call([sys.executable, os.path.join(root, "scripts", "roblox", "run_set.py"), out, t]))
