"""REC_STUDIO=<id> mood.py night : pushes CAMoods.lua and applies one mood."""
import os, sys
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60)
try: print(s.luau("local M = (function()\n" + open("projects/candles/studio/CAMoods.lua", encoding="utf-8").read() + f"\nend)(); M.apply('{sys.argv[1]}') return 'mood {sys.argv[1]}'"))
finally: s.close()
