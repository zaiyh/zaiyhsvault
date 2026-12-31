import sys; from pathlib import Path; H=Path(__file__).resolve().parent; sys.path[:0]=[str(H),str(H.parents[1]/"library/mesh")]; from moon import Moon; from push import find
s=find("scaredy-cat"); s.timeout=25; print(s.luau('for _,n in {"Brother","Wren"} do local r=workspace.Actors[n] r.PrimaryPart=r.HumanoidRootPart end return "roots set"')); s.close()
m=Moon()
try: print(m("moon_open_file",{"name":sys.argv[1],"create":True,"discard_changes":True}))
except RuntimeError as e: print(str(e)[:200]); print(m("moon_open_file",{"name":sys.argv[1],"discard_changes":True}))
m("moon_settings",{"fps":30,"length":90}); print(str(m("moon_add_items",{"items":[{"path":"Workspace.Actors.Brother"}]+([{"path":"camera"}] if "cam" in sys.argv else [])}))[:300]); m.close()
