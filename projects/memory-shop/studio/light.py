"""light.py keep | back : remember / restore the place's own light, water and lens around a recording (peek.py's code)."""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
src = open(os.path.join(here, "peek.py"), encoding="utf-8").read()
props = re.search(r'PROPS = """(.*?)"""', src, re.S).group(1)
code = props + re.search(sys.argv[1].upper() + r' = PROPS \+ """(.*?)"""', src, re.S).group(1)
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60)
try: print(s.luau(code))
finally: s.close()
