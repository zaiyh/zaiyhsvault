"""Set dressing on top of each set (zaiyh, liars-blue: "make the background a bit more detailed").
Only along walls, in corners and along the square's shopfronts, so no approved framing or actor spot is blocked.
Models: CC0 Poly Haven (scripts/blender/fetch_polyhaven.py). Front of a model = -y; rot 90 faces +x, -90 faces -x."""
import math
from wkit import model, box, mat, hexc

R = math.radians

def parlour(S):
    W2, D2 = S.RW / 2, S.RD / 2
    model("potted_plant_01", (W2 - 0.35, 1.15, 0), height=1.05)                                # between dresser and wardrobe
    model("ceramic_vase_02", (W2 - 0.4, -0.98, 0.95), height=0.3, real=True)                   # on the dresser
    model("book_encyclopedia_set_01", (-1.9, D2 - 0.25, 1.7), height=0.24, real=True)           # on top of the bookshelf
    model("brass_vase_01", (S.BX - 0.1, 2.25, 0.89), height=0.28, real=True)                    # far end of the workbench
    model("wooden_crate_02", (S.BX + 0.1, 1.45, 0), rot_z=R(15), height=0.36)                   # spare parts under the bench
    model("wicker_basket_02", (-1.05, -1.15, 0), rot_z=R(30), height=0.28)                       # knitting basket by her chair
    model("vintage_suitcase", (W2 - 0.4, 2.35, 1.9), rot_z=R(-90), height=0.22, real=True)      # on the wardrobe
    model("brass_candleholders", (W2 - 0.4, -0.45, 0.95), height=0.22, real=True)
    model("fancy_picture_frame_02", (-W2 + 0.06, -1.4, 1.6), rot_z=R(90), height=0.55)            # left wall, over the clock corner

def classroom(S):
    W2, D2 = S.RW / 2, S.RD / 2
    model("wooden_bookshelf_worn", (W2 - 0.35, -D2 + 0.6, 0), rot_z=R(-90), height=1.8)          # back right corner
    model("book_encyclopedia_set_01", (W2 - 0.35, -D2 + 0.6, 1.8), rot_z=R(-90), height=0.25, real=True)
    model("Shelf_01", (W2 - 0.12, -1.6, 1.5), rot_z=R(-90), height=0.5)
    model("binder_notebook", (W2 - 0.25, -1.6, 1.62), rot_z=R(-80), height=0.04, real=True)
    model("potted_plant_04", (-W2 + 0.45, D2 - 0.5, 0), height=1.15)                            # front left corner, by the windows
    model("potted_plant_01", (-W2 + 0.45, -D2 + 0.5, 0), height=1.0)
    model("wooden_crate_02", (-2.5, -D2 + 0.35, 0), height=0.4)                                 # under the coats: lost property
    model("wicker_basket_01", (-1.6, -D2 + 0.35, 0), height=0.32)
    model("metal_trash_can", (W2 - 0.4, D2 - 0.55, 0), height=0.55)
    model("vintage_microscope", (W2 - 0.35, -D2 + 0.6, 1.05), rot_z=R(-120), height=0.3, real=True)

def office(S):
    W2, D2 = S.RW / 2, S.RD / 2
    model("wooden_bookshelf_worn", (-W2 + 0.35, -0.2, 0), rot_z=R(90), height=2.1)
    model("book_encyclopedia_set_01", (-W2 + 0.35, -0.2, 2.1), rot_z=R(90), height=0.25, real=True)
    model("potted_plant_04", (W2 - 0.5, -D2 + 0.5, 0), height=1.25)
    model("potted_plant_01", (-W2 + 0.5, -D2 + 0.5, 0), height=1.1)
    model("round_wooden_table_01", (W2 - 0.6, -1.4, 0), height=0.7)
    model("brass_vase_01", (W2 - 0.6, -1.4, 0.7), height=0.35, real=True)
    model("wooden_candlestick", (-W2 + 0.35, 0.5, 1.4), rot_z=R(90), height=0.22, real=True)
    model("fancy_picture_frame_02", (-W2 + 0.06, -1.6, 1.8), rot_z=R(90), height=0.7)

def town_square(S):
    # trees in the square's corners, life along both rows of shopfronts (they face in from x = +-22 at y -8 .. -30.5)
    for x, y in ((-16, -11), (16, -11), (-16, -27), (16, -27)):
        model("planter_box_02", (x, y, 0), height=0.7); model("tree_small_02", (x, y, 0.6), height=4.2)
    for s in (-1, 1):
        fx = s * 18.3; rz = R(90 if s < 0 else -90)
        model("Barrel_01", (fx, -9.3, 0), height=1.0); model("wooden_barrels_01", (fx + s * 0.2, -16.5, 0), rot_z=rz, height=1.1)
        model("wooden_crate_02", (fx, -10.4, 0), rot_z=R(20), height=0.6); model("wooden_crate_02", (fx - s * 0.1, -10.4, 0.6), rot_z=R(-8), height=0.5)
        model("wicker_basket_01", (fx - s * 0.6, -23.5, 0), height=0.4); model("potted_plant_04", (fx, -24.6, 0), height=1.2)
        model("metal_trash_can", (fx - s * 0.4, -30.0, 0), height=0.8); model("planter_pot_clay", (fx, -18.5, 0), height=0.8)
        model("street_lamp_02", (fx - s * 1.5, -20.5, 0), rot_z=rz, height=4.2)
    model("CoffeeCart_01", (-12.0, -33.5, 0), rot_z=R(10), height=2.0)                           # behind the debate crowd
    model("fire_hydrant", (10.5, -33.0, 0), height=0.75)
    model("wooden_stool_02", (-10.6, -33.2, 0), height=0.6)
    for k, (x, y) in enumerate(((-3, -35), (3.5, -35.2), (15, -34.6))):
        model("planter_box_01", (x, y, 0), height=0.7)

def dress(set_name, S):
    if set_name.startswith("royals"): return   # royals sets are fully dressed in their own scripts
    {"parlour": parlour, "classroom": classroom, "mayorOffice": office, "townSquare": town_square}[set_name](S)
