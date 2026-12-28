"""Library props (.glb with _rbx.json) into the exactly named place, through one connection that waits until Studio answers.
  .venv\\Scripts\\python.exe library/mesh/push_props.py <place name> <ServerStorage folder> <prop folder> [<prop folder> ...]     e.g. ... monster-dad TownKit library/town/fountain"""
import os, runpy, sys; from pathlib import Path
V = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
import studio_mcp; from push import find
s = find(sys.argv[1]); shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda **k: s; os.environ["REC_STUDIO"] = s.sid; folder, props = sys.argv[2], sys.argv[3:]
try:
    for d in props:
        n = Path(d).name; g = Path(d) / f"{n}_rbx.glb"; g = g if g.exists() else Path(d) / f"{n}.glb"
        sys.argv = ["push_glb.py", str(g), str(Path(d) / f"{n}_rbx.json"), n, folder]; runpy.run_path(str(V / "scripts/roblox/push_glb.py"), run_name="__main__")
        print("==", n, s.luau(f'local cf,z=game.ServerStorage["{folder}"]["{n}"]:GetBoundingBox() return "size "..tostring(z).." middle "..tostring(cf.Position)'))
finally: shut()
