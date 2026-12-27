"""Builds Candles' sets in its own Studio: Class Photo's part kit + each named .luau here.  REC_STUDIO=<id> build_sets.py kitchen_layout ..."""
import os, sys
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
kit = open("projects/class-photo/studio/kit.luau", encoding="utf-8").read().replace("ClassPhoto", "Candles")
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=100)
try:
    for n in sys.argv[1:]: print(s.luau(kit + open(f"projects/candles/studio/{n}.luau", encoding="utf-8").read()))
finally: s.close()
