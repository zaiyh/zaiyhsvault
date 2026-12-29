"""Library props into the pie place (ServerStorage.PieKit). Run again after Studio was closed: models live only while it is open.
  .venv\\Scripts\\python.exe projects/pie/studio/props.py [prop ...]"""
import os, runpy, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
import studio_mcp; from push import find
ALL = "mint_fridge pie_whole pie_cut pie_slice pie_slice_bit pie_tin pie_card_blank pie_card_finch dog_bowl big_fork gold_watch biscuit biscuit_collar duck money_sack vault_door oms_car".split() + "stool raffle_stove lr_curtain lr_window bread_loaf raffle_mug".split() + ["real_bush", "real_street_a", "real_oak_far", "cottage_a", "townhouse_b", "townhouse_c", "lamp_post", "flower_bed"]
s = find("pie"); s.timeout = 600; shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda *a, **k: s; os.environ["REC_STUDIO"] = s.sid
try:
    for n in sys.argv[1:] or ALL:
        d = next(p for p in (V / "library/props" / n, V / "library/nature" / n, V / "library/town" / n) if p.is_dir()); k = next(k for k in ("_rbx", "_parts") if (d / f"{n}{k}.glb").exists())
        sys.argv = ["push_glb.py", str(d / f"{n}{k}.glb"), str(d / f"{n}{k}.json"), n, "PieKit"]; runpy.run_path(str(V / "scripts/roblox/push_glb.py"), run_name="__main__")
        print("==", n, s.luau(f'local cf,z=game.ServerStorage.PieKit["{n}"]:GetBoundingBox() return "size "..tostring(z).." mid "..tostring(cf.Position)'), flush=True)
finally: shut()
