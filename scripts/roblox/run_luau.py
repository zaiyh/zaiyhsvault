"""Run a Luau file in the open Studio (Edit) and print what it returns.
usage: python scripts/roblox/run_luau.py <file.luau> [timeout_s]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio
from studio_rec import STUDIO
s = Studio(studio_id=STUDIO, timeout=float(sys.argv[2]) if len(sys.argv) > 2 else 600)
try: print(s.luau(open(sys.argv[1], encoding="utf-8-sig").read()))
finally: s.close()
