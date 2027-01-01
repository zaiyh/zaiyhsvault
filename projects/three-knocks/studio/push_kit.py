"""Library models for the dressing (dress.luau) into our own Studio, as ServerStorage.PropKit.<name>. They live only while Studio is open: run again after a restart, before build_world.py.
  .venv\\Scripts\\python.exe projects/three-knocks/studio/push_kit.py [name ...]   (none = all)   --sizes: only print their boxes, no Studio"""
import os, runpy, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
ALL = "lr_sofa lr_curtain lr_window lr_telly lr_lamp lr_chair bread_loaf crisp_bowl pie_whole stool crate barrel shop_scales wheelbarrow raffle_mug mint_fridge raffle_stove red_bike oms_car raffle_basket duck raffle_suitcase ca_candle_white ca_flame ca_box raffle_umbrella raffle_slipper lantern".split()
a = [x for x in sys.argv[1:] if x[0] != "-"] or ALL
def files(n):
    d = V / "library/props" / n
    for g, j in ((f"{n}_rbx.glb", f"{n}_rbx.json"), (f"{n}.glb", f"{n}_rbx.json"), (f"{n}_parts.glb", f"{n}_parts.json")):
        if (d / g).exists() and (d / j).exists(): return str(d / g), str(d / j)
    raise SystemExit("no model " + n)
if "--sizes" in sys.argv:
    from push_glb import read
    for n in a: L = list(read(files(n)[0])); lo = [min(float(v[:, i].min()) for _, v, _, _ in L) for i in range(3)]; hi = [max(float(v[:, i].max()) for _, v, _, _ in L) for i in range(3)]; print(n, [round(x, 2) for x in lo], [round(x, 2) for x in hi], [x[0] for x in L][:12])
    sys.exit()
import studio_mcp; from push import find
s = find("three-knocks"); s.timeout = 120; shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda **k: s; os.environ["REC_STUDIO"] = s.sid
try:
    for n in a: g, j = files(n); sys.argv = ["push_glb.py", g, j, n, "PropKit"]; runpy.run_path(str(V / "scripts/roblox/push_glb.py"), run_name="__main__"); print("==", n, flush=True)
finally: shut()
