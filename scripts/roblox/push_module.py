"""Push one .lua file into Studio as ServerStorage.<name> (ModuleScript), optionally running a Luau line after.
usage: python scripts/roblox/push_module.py <file.lua> [name] [--then "<luau>"]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio
from studio_rec import STUDIO

args = sys.argv[1:]
then = None
if "--then" in args:
    k = args.index("--then"); then = args[k + 1]; args = args[:k] + args[k + 2:]
path = args[0]; name = args[1] if len(args) > 1 else os.path.splitext(os.path.basename(path))[0]
src = open(path, encoding="utf-8-sig").read(); assert "]=====]" not in src
s = Studio(studio_id=STUDIO)
try:
    print(s.luau('local SS=game.ServerStorage; local o=SS:FindFirstChild("%s"); if o then o:Destroy() end; '
                 'local m=Instance.new("ModuleScript"); m.Name="%s"; m.Source=[=====[' % (name, name) + src + ']=====]; m.Parent=SS; return "pushed"'))
    if then: print(s.luau(then))
finally:
    s.close()
