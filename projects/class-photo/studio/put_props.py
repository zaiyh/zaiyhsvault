"""Puts the painted pages on their props: put_props.py  (after build_sets.py classroom)"""
import json, os, sys
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
ids = json.load(open("assets/roblox/class-photo/ids.json")); s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60)
try: print(s.luau("assert(workspace:GetAttribute('ClassPhoto')) local ID = {" + ",".join(f"{k}='{ids[k]}'" for k in ("drawing1", "drawing2", "register")) + "}\nlocal STAND = " + str("clear" not in sys.argv).lower() + "\n" + open("projects/class-photo/studio/props.luau", encoding="utf-8").read()))
finally: s.close()
