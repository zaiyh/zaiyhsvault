"""Runs v2_tools_test.luau in an open Studio: v2_tools_test.py <studio id>. Exit 1 on any FAIL. Leaves nothing behind."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, "..", "..", ".."); sys.path.insert(0, os.path.join(here, ".."))
from studio_mcp import Studio
rd = lambda *p: open(os.path.join(root, *p), encoding="utf-8").read()
t = rd("scripts", "roblox", "tests", "v2_tools_test.luau")
for k, p in (("SHOTFINDER", ("library", "camera", "ShotFinder.lua")), ("CONTACT", ("library", "actions", "Contact.lua"))):
    t = t.replace(f"mod({k})", f"mod([==[{rd(*p)}]==])", 1)
s = Studio(studio_id=sys.argv[1], timeout=120)
try: r = str(s.luau(t))
finally: s.close()
print(r); sys.exit(1 if "FAIL" in r or "ok " not in r else 0)
