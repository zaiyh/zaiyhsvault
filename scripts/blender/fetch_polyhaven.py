"""Download the CC0 Poly Haven assets the Grandma Blueberry world uses (textures, models, skies) at 1k.
usage: python scripts/blender/fetch_polyhaven.py [library dir]
The library lives OUTSIDE the vault (default: ../assets/polyhaven next to the vault) so the repo stays small; this
script is the record of what was used and re-creates the library on any PC. Already-downloaded files are skipped.
All Poly Haven assets are CC0 (public domain): free to use in published videos, no credit required."""
import json, os, sys, urllib.request

LIB = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", "..", "assets", "polyhaven"))
UA = {"User-Agent": "blocky-studio-asset-fetch"}
TEXTURES = ["painted_plaster_wall", "worn_plaster_wall", "peeling_painted_wall", "yellow_plaster_02", "red_plaster_weathered",
            "cobblestone_floor_04", "worn_brick_path", "clay_roof_tiles_02", "roof_slates_02", "rough_wood", "old_wood_floor",
            "wood_floor_worn", "decrepit_wallpaper", "dirty_carpet", "quatrefoil_jacquard_fabric", "white_sandstone_bricks",
            "old_stone_wall", "painted_metal_shutter", "distressed_painted_planks"]
MODELS = ["ArmChair_01", "Rockingchair_01", "Television_01", "television_02", "vintage_radio_transceiver", "mantel_clock_01",
          "vintage_grandfather_clock_01", "tea_set_01", "vintage_electric_kettle", "desk_lamp_arm_01", "vintage_oil_lamp",
          "bench_vice_01", "screwdrivers_02", "adjustable_wrench", "metal_toolbox", "wooden_bookshelf_worn", "vintage_cabinet_01",
          "painted_wooden_cabinet", "fancy_picture_frame_01", "standing_picture_frame_01", "ornate_mirror_01", "marble_bust_01",
          "portable_cassette_player", "potted_plant_02", "side_table_01", "coffee_table_round_01", "wall_clock", "SchoolDesk_01",
          "SchoolChair_01", "standing_chalkboard_01", "street_lamp_01", "painted_wooden_bench", "wooden_crate_01", "planter_box_01",
          "hanging_picture_frame_01", "hanging_picture_frame_02", "hanging_picture_frame_03"]
HDRIS = ["aarfontein_dusk", "belfast_sunset_puresky"]
TEX_MAPS = {"Diffuse": "diff", "nor_gl": "nor_gl", "Rough": "rough", "AO": "ao"}

def get(url, dst):
    if os.path.exists(dst) and os.path.getsize(dst) > 0: return False
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(dst + ".part", "wb") as f: f.write(r.read())
    os.replace(dst + ".part", dst); return True

def files(aid): return json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.polyhaven.com/files/{aid}", headers=UA), timeout=60))

new = 0; missing = []
for t in TEXTURES:
    fs = files(t)
    for key, short in TEX_MAPS.items():
        try: new += get(fs[key]["1k"]["jpg"]["url"], os.path.join(LIB, "textures", t, f"{t}_{short}_1k.jpg"))
        except KeyError: missing.append(f"{t}:{key}")
for m in MODELS:
    g = files(m)["gltf"]["1k"]["gltf"]; base = os.path.join(LIB, "models", m)
    new += get(g["url"], os.path.join(base, os.path.basename(g["url"])))
    for rel, inc in g.get("include", {}).items(): new += get(inc["url"], os.path.join(base, rel))
for h in HDRIS:
    new += get(files(h)["hdri"]["1k"]["hdr"]["url"], os.path.join(LIB, "hdris", f"{h}_1k.hdr"))
size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(LIB) for f in fs)
print(f"library {LIB}: {new} new files, {size / 1e6:.0f} MB total; missing maps: {missing or 'none'}")
