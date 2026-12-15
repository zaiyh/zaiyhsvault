"""Run a set builder that has a '-- @helpers' line: splices library/sets/_lib/helpers.luau there, then runs it.
usage: python scripts/roblox/run_set.py <build.luau> [timeout_s]"""
import os, sys, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
src = open(sys.argv[1], encoding="utf-8-sig").read()
helpers = open(os.path.join(here, "..", "..", "library", "sets", "_lib", "helpers.luau"), encoding="utf-8").read()
assert src.count("-- @helpers") == 1, "needs one '-- @helpers' line"
tmp = os.path.join(tempfile.gettempdir(), "set_" + os.path.basename(sys.argv[1]))
open(tmp, "w", encoding="utf-8").write(src.replace("-- @helpers", helpers))
sys.exit(subprocess.call([sys.executable, os.path.join(here, "run_luau.py"), tmp] + sys.argv[2:3]))
