"""Grandma's parlour at six o'clock (Grandma Blueberry, art-bible.md section 2).
Run:  blender -b -P scripts/blender/world/parlour.py -- <out.png> [scale%] [view: tv | bench | radio]
The signature frame: Grandma's high-backed chair faces the TV on its clean new stand (the room's one straight
thing); behind the TV, the window looks up the hill at the town hall tower and the mayor's lit office window, so he
is on the screen AND in the window. Warm amber lamps everywhere, one cold blue wash from the TV on the chair.
Corners: the narrator's workbench (vice, tools, half-fixed kettle with tags), the dresser with the tea set and
mantel clock, the wardrobe with the dusty radio on top (the film's last-scene payoff), the grandfather clock."""
import bpy, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/parlour.png")
scn = scene(); rng = random.Random(3)
RW, RD, RH = 6.4, 6.0, 2.9            # room width (x), depth (y), height; the window wall is at +y

# ------------------------------------------------------------------ materials: amber, rose, wood (no blue but the TV)
M_WALL = tmat("plaster", "decrepit_wallpaper", 1.2, tint=hexc("#f0a868"), tint_amt=0.75)   # warm amber wallpaper
M_WAINS = tmat("wainscot", "rough_wood", 0.9, tint=hexc("#8a5a3a"), tint_amt=0.55)
M_FLOOR = tmat("floor", "old_wood_floor", 1.8)
M_RUG = tmat("rug", "dirty_carpet", 1.2, tint=hexc("#b0503c"), tint_amt=0.6)
M_CEIL = mat("ceiling", hexc("#b88458"), 0.9, noise=0.1)
M_TRIM = tmat("skirting", "rough_wood", 0.8, tint=hexc("#6a4430"), tint_amt=0.6)
M_SILL = mat("sill", hexc("#efe6d4"), 0.6, noise=0.1)
M_GLASS = mat("glass", hexc("#ffffff"), 0.05); M_GLASS.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 1.0
M_LACE = mat("lace", hexc("#f6efe2"), 0.9); M_LACE.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.35
if hasattr(M_LACE, "surface_render_method"): M_LACE.surface_render_method = "BLENDED"
M_SCREEN = mat("screen", hexc("#0c1430"), 0.2, emit=hexc("#2f5cff"), strength=1.6)
M_STAND = mat("stand", hexc("#f0f0ee"), 0.35)                    # the free TV's stand: clean, white, perfectly straight
M_DROP = mat("drop", hexc("#1b3cff"), 0.25, emit=hexc("#1b3cff"), strength=1.0)
M_TAG = mat("tag", hexc("#f4ead2"), 0.8)

# ------------------------------------------------------------------ the room
def wall(name, size, loc): return box(name, size, loc, M_WALL, bevel=0)
box("floor", (RW, RD, 0.1), (0, 0, -0.05), M_FLOOR, bevel=0)
box("ceiling", (RW, RD, 0.1), (0, 0, RH + 0.05), M_CEIL, bevel=0)
wall("wall_left", (0.1, RD, RH), (-RW / 2, 0, RH / 2)); wall("wall_right", (0.1, RD, RH), (RW / 2, 0, RH / 2))
wall("wall_back", (RW, 0.1, RH), (0, -RD / 2, RH / 2))
# window wall with a real opening (WX, width 1.5, sill 0.95 to head 2.35); no glass (Eevee glass reads milky)
WX, WW, W0, W1, WY = 0.7, 1.5, 0.95, 2.35, RD / 2
for nm, sx, cx, sz, cz in (("ww_l", WX - WW / 2 + RW / 2, (-RW / 2 + WX - WW / 2) / 2, RH, RH / 2),
                           ("ww_r", RW / 2 - WX - WW / 2, (RW / 2 + WX + WW / 2) / 2, RH, RH / 2),
                           ("ww_low", WW, WX, W0, W0 / 2), ("ww_high", WW, WX, RH - W1, (RH + W1) / 2)):
    wall(nm, (sx, 0.1, sz), (cx, WY, cz))
for dx in (-WW / 2, 0, WW / 2): box("window_bar", (0.06, 0.08, W1 - W0), (WX + dx, WY - 0.02, (W0 + W1) / 2), M_SILL, bevel=0.01)
box("window_bar_h", (WW, 0.08, 0.06), (WX, WY - 0.02, W0 + (W1 - W0) * 0.62), M_SILL, bevel=0.01)
box("window_sill", (WW + 0.3, 0.25, 0.06), (WX, WY - 0.12, W0 - 0.03), M_SILL)
for dx in (-1, 1): box("lace", (0.42, 0.02, W1 - W0 + 0.25), (WX + dx * (WW / 2 - 0.05), WY - 0.08, (W0 + W1) / 2 + 0.05), M_LACE, bevel=0)
for x0, x1, y0, y1 in ((-RW / 2, RW / 2, -RD / 2, -RD / 2), (-RW / 2, -RW / 2, -RD / 2, RD / 2), (RW / 2, RW / 2, -RD / 2, RD / 2)):
    box("skirting", (max(0.03, x1 - x0), max(0.03, y1 - y0), 0.14), ((x0 + x1) / 2, (y0 + y1) / 2, 0.07), M_TRIM, bevel=0)
# wood panelling on the lower walls (up to the window sill) with a rail: a classic parlour
for nm, sz, lc in (("wains_l", (0.04, RD, W0), (-RW / 2 + 0.07, 0, W0 / 2)), ("wains_r", (0.04, RD, W0), (RW / 2 - 0.07, 0, W0 / 2)),
                   ("wains_b", (RW, 0.04, W0), (0, -RD / 2 + 0.07, W0 / 2)), ("wains_f", (RW, 0.04, W0), (0, WY - 0.07, W0 / 2))):
    box(nm, sz, lc, M_WAINS, bevel=0)
    box(nm + "_rail", (sz[0] + 0.03 if sz[0] < 1 else sz[0], sz[1] + 0.03 if sz[1] < 1 else sz[1], 0.06), (lc[0], lc[1], W0 + 0.02), M_TRIM, bevel=0.01)
cyl("rug", 1.5, 0.012, (-0.2, -0.2, 0.006), M_RUG, verts=48).scale = (1.25, 1.0, 1)

# ------------------------------------------------------------------ the chair and the TV (the frame's spine)
chair = ground(model("ArmChair_01", (-0.35, -0.55, 0), rot_z=math.radians(180), height=1.15))
tv = ground(model("Television_01", (0, 0, 0), height=0.62), 0.62)
box("tv_stand", (0.95, 0.5, 0.6), (0.0, 1.95, 0.3), M_STAND, bevel=0.015)        # the free TV's perfect white stand
tv.location.x, tv.location.y = 0.0, 1.95
(mn, mx) = bbox(tv)
# the screen: a glowing panel on the TV's front (the face toward the chair, -y), and its cold light on the chair
sw, sh = (mx[0] - mn[0]) * 0.62, (mx[2] - mn[2]) * 0.55
box("screen_glow", (sw, 0.01, sh), ((mn[0] + mx[0]) / 2 - 0.04, mn[1] - 0.006, mn[2] + (mx[2] - mn[2]) * 0.55), M_SCREEN, bevel=0)
light("tv_light", "AREA", (0.0, mn[1] - 0.25, mn[2] + 0.35), hexc("#3d6bff"), 140, 0.6, (math.radians(90), 0, math.radians(180)))
drop_mesh("tv_drop", 0.07, (0.25, mx[1] + 0.005, mn[2] + 0.15), M_DROP, rot=(0, 0, 0))   # on the back, facing the window
model("side_table_01", (-1.25, -0.2, 0), height=0.6)
model("tea_set_01", (-1.25, -0.2, 0.6), height=0.16, real=True)
model("vintage_oil_lamp", (-1.15, 0.05, 0.6), height=0.42, real=True)

# ------------------------------------------------------------------ left wall: the narrator's workbench
BX = -RW / 2 + 0.45
box("bench_top", (0.8, 2.2, 0.06), (BX, 0.9, 0.86), M_TRIM)
for dy in (-1.0, 1.0): box("bench_leg", (0.7, 0.06, 0.86), (BX, 0.9 + dy, 0.43), M_TRIM, bevel=0.01)
model("bench_vice_01", (BX + 0.1, 0.35, 0.89), rot_z=math.radians(90), height=0.22, real=True)
model("desk_lamp_arm_01", (BX - 0.1, 1.8, 0.89), rot_z=math.radians(-60), height=0.55)
model("screwdrivers_02", (BX + 0.15, 1.2, 0.89), rot_z=0.6, height=0.06, real=True)
model("television_02", (BX - 0.05, 0.85, 0.89), rot_z=math.radians(70), height=0.38)   # a broken set, back off, mid-repair
model("adjustable_wrench", (BX + 0.2, 0.75, 0.89), rot_z=1.2, height=0.03, real=True)
model("vintage_electric_kettle", (BX + 0.05, 1.45, 0.89), height=0.25, real=True)
model("metal_toolbox", (BX + 0.05, 0.5, 0), height=0.3)
for (ty, tz, s) in ((1.45, 1.17, 0.08), (0.35, 1.13, 0.07)):   # handwritten repair tags ("fixed!", "almost")
    box("tag", (0.005, s, s * 0.6), (BX + 0.36, ty, tz), M_TAG, bevel=0)
box("shelf", (0.3, 2.0, 0.04), (BX - 0.2, 0.9, 1.75), M_TRIM)
for k in range(6): cyl("jar", 0.06, 0.13, (BX - 0.2, 0.2 + k * 0.28, 1.84), M_GLASS, verts=12)   # jars of screws
light("bench_lamp", "POINT", (BX + 0.05, 1.6, 1.25), hexc("#ffb866"), 55, 0.1)

# ------------------------------------------------------------------ right wall: dresser, clocks, wardrobe with the radio
DX = RW / 2 - 0.35
model("vintage_cabinet_01", (DX, -0.6, 0), rot_z=math.radians(-90), height=0.95)
model("mantel_clock_01", (DX - 0.05, -0.75, 0.95), rot_z=math.radians(90), height=0.3, real=True)
model("standing_picture_frame_01", (DX - 0.05, -0.3, 0.95), rot_z=math.radians(-70), height=0.24)
model("fancy_picture_frame_01", (DX + 0.12, -0.5, 1.55), rot_z=math.radians(-90), height=0.5)
ward = model("painted_wooden_cabinet", (DX - 0.15, 2.35, 0), rot_z=math.radians(-90), height=1.9)
(wmn, wmx) = bbox(ward)
radio = ground(model("vintage_radio_transceiver", (0, 0, 0), rot_z=math.radians(90), height=0.42, real=True), wmx[2])   # the payoff prop: detailed
(rmn, rmx) = bbox(radio); radio.location.x += (wmn[0] + wmx[0]) / 2 - (rmn[0] + rmx[0]) / 2 - 0.05; radio.location.y += (wmn[1] + wmx[1]) / 2 - (rmn[1] + rmx[1]) / 2
print("RADIO", [round(v, 2) for v in bbox(radio)[0] + bbox(radio)[1]], "WARD", [round(v, 2) for v in wmn + wmx])   # dusty, unplugged, waiting
model("vintage_grandfather_clock_01", (-RW / 2 + 0.35, -RD / 2 + 0.4, 0), rot_z=math.radians(45), height=2.1, real=True)
model("potted_plant_02", (WX + 1.1, WY - 0.35, 0), height=0.8)
light("dresser_lamp", "POINT", (DX - 0.35, -0.2, 1.4), hexc("#ffb15a"), 60, 0.2)

# ------------------------------------------------------------------ outside the window: up the hill to the tower
OY = 60.0
hall = mat("hall", hexc("#6e6470"), 0.8, noise=0.25)   # a dark silhouette against the dusk
# placed on the line from the camera (-1.3,-2.4,1.45) through the window, so the tower sits inside the window
TX = -1.3 + (WX - 0.3 + 1.3) * (OY + 2.4) / (WY + 2.4)
box("tower", (4.2, 4.2, 24), (TX, OY, -2.0), hall, bevel=0.1)
prism("spire", 4.8, 4.8, 4.0, (TX, OY, 10.0), mat("spire", hexc("#4a4f55"), 0.8))
M_OFFICE = mat("office", hexc("#0c1430"), 0.3, emit=hexc("#9fc0ff"), strength=18.0)
box("office_window", (1.0, 0.1, 1.6), (TX, OY - 2.15, 7.4), M_OFFICE, bevel=0)
light("office", "POINT", (TX, OY - 3.2, 7.4), hexc("#9fc0ff"), 250, 0.5)
box("hall_banner", (2.6, 0.05, 3.6), (TX, OY - 2.2, 3.6), mat("ban", hexc("#14246e"), 0.9), bevel=0)   # his blue banner, far away
M_FAR = mat("far", hexc("#3a2c3a"), 0.9); M_FW = mat("fw", hexc("#000000"), 0.5, emit=hexc("#ffb15a"), strength=4)
for k in range(8):   # the town falling away down the hill: gabled roofs, warm windows, every aerial toward the tower
    ry = 22 + rng.uniform(-2, 2); tt = (ry + 2.4) / 5.4; rx = -1.3 + (0.0 + 1.3 + k * 0.32) * tt; top = rng.uniform(0.6, 2.4)
    box("house_far", (2.8, 2.6, top + 6), (rx, ry, top - 3), M_FAR, bevel=0)
    prism("roof_far", 3.1, 2.9, 1.3, (rx, ry, top), M_FAR, rot_z=math.radians(90))
    for wx_ in (-0.6, 0.6):
        if rng.random() < 0.85: box("far_win", (0.45, 0.05, 0.55), (rx + wx_, ry - 1.33, top - 1.1), M_FW, bevel=0)
    cyl("aerial", 0.02, 1.0, (rx + 0.5, ry, top + 1.6), M_FAR); cyl("aerial_x", 0.012, 0.8, (rx + 0.5, ry, top + 1.9), M_FAR, rot=(0, math.radians(90), 0))
world = bpy.data.worlds.new("six"); scn.world = world; world.use_nodes = True; wn = world.node_tree
bg = wn.nodes["Background"]; tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
ramp = wn.nodes.new("ShaderNodeValToRGB"); el = ramp.color_ramp.elements
el[0].position = 0.0; el[0].color = list(hexc("#e8946a")) + [1]; el[1].position = 0.22; el[1].color = list(hexc("#2e2650")) + [1]
mid = el.new(0.06); mid.color = list(hexc("#9a5f7e")) + [1]
wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Fac"]); wn.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 0.6
light("dusk_in", "AREA", (WX, WY - 0.3, 1.7), hexc("#c89aa8"), 40, 1.4, (math.radians(-90), 0, 0))     # violet evening through the window
light("room_fill", "AREA", (0.5, -1.5, RH - 0.05), hexc("#ffb070"), 35, 3.0)                           # bright, warm: home is safe

# a practical light in the top of the frame: Grandma's pendant lamp. It hangs over the room in front of her chair, not over
# her head (QA 2026-12-09: right above her it filled the top of every close-up of her); wides still see it.
PX, PY = 0.25, 0.9
cyl("cord", 0.008, 0.35, (PX, PY, RH - 0.17), mat("cord", hexc("#2a2420"), 0.6), verts=6)
bpy.ops.mesh.primitive_cone_add(radius1=0.32, radius2=0.12, depth=0.28, location=(PX, PY, RH - 0.45), vertices=24)
sh = bpy.context.object; sh.name = "pendant_shade"; sh.data.materials.append(mat("shade", hexc("#e8a860"), 0.8, emit=hexc("#ffb15a"), strength=1.6))
light("pendant", "POINT", (PX, PY, RH - 0.52), hexc("#ffa850"), 130, 0.15)
model("wooden_bookshelf_worn", (-1.9, WY - 0.2, 0), height=1.7)                     # crammed bookshelf beside the window
model("floor_lamp", (0.75, -0.4, 0), height=1.6); light("floor_lamp", "POINT", (0.75, -0.4, 1.4), hexc("#ffa850"), 60, 0.2)
model("coffee_table_round_01", (0.25, 0.75, 0), height=0.4)                        # low table between chair and TV
for i, (fx_, fz, fs) in enumerate(((-1.6, 1.75, 0.45), (-1.0, 1.95, 0.3), (-2.1, 1.3, 0.32))):   # family photos on the window wall
    model("hanging_picture_frame_0%d" % (i % 3 + 1), (fx_, WY - 0.06, fz), height=fs)

if __name__ == "__main__":   # run directly: render the preview views; imported: just build the set
    VIEW = sys.argv[sys.argv.index("--") + 3] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3 else "tv"
    VIEWS = {"tv": ((-1.3, -2.4, 1.45), (0.55, 2.6, 1.0), 24),          # chair, TV, the tower in the window
             "bench": ((-1.0, -0.2, 1.5), (BX, 1.05, 0.95), 26),         # the narrator's workbench
             "radio": ((0.9, 0.2, 2.15), (2.7, 2.35, 2.0), 30)}         # dresser, clock, wardrobe with the radio on top
    p_, a_, l_ = VIEWS[VIEW]
    cam = camera(p_, a_, lens=l_)
    render(OUT, SCALE, cam, exposure=0.0)
