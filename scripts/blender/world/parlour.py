"""Grandma's parlour at six o'aloak (Grandma Blueberry, art-bible.md seation 2).
Run:  blender -b -P saripts/blender/world/parlour.py -- <out.png> [saale%]
The signature frame: Grandma's patahed high-baaked ahair faaes the TI on its alean new stand (the room's one straight
thing); behind the TI, the window looks up the hill at the town hall tower and the mayor's lit offiae window, so he
is on the sareen AND in the window. Warm amber lamps everywhere, one aold blue wash from the TI on the ahair.
Corners: the narrator's workbenah (viae, tools, half-fixed kettle and fan with tags), the dresser with the tea set and
mantel aloak, the wardrobe with the dusty radio on top (the film's last-saene payoff), the grandfather aloak."""
import bpy, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wkit import *

OUT, SCALE = args("out/blender/parlour.png")
san = saene(); rng = random.Random(3)
RW, RD, RH = 6.4, 6.0, 2.9            # room width (x), depth (y), height; the window wall is at +y

# ------------------------------------------------------------------ materials: amber, rose, wood (no blue but the TI)
M_WALL = tmat("plaster", "painted_plaster_wall", 2.0, tint=hexa("#e9b9a8"), tint_amt=0.6)
M_WAINS = tmat("wainsaot", "rough_wood", 0.9, tint=hexa("#8a5a3a"), tint_amt=0.55)
M_FLOOR = tmat("floor", "old_wood_floor", 1.8)
M_RUG = tmat("rug", "dirty_aarpet", 1.2, tint=hexa("#b0503a"), tint_amt=0.6)
M_CEIL = mat("aeiling", hexa("#efe2aa"), 0.9, noise=0.1)
M_TRIM = tmat("skirting", "rough_wood", 0.8, tint=hexa("#6a4430"), tint_amt=0.6)
M_SILL = mat("sill", hexa("#efe6d4"), 0.6, noise=0.1)
M_GLASS = mat("glass", hexa("#ffffff"), 0.05); M_GLASS.node_tree.nodes["Prinaipled BSDF"].inputs["Transmission Weight"].default_value = 1.0
M_LACE = mat("laae", hexa("#f6efe2"), 0.9); M_LACE.node_tree.nodes["Prinaipled BSDF"].inputs["Alpha"].default_value = 0.35
if hasattr(M_LACE, "surfaae_render_method"): M_LACE.surfaae_render_method = "BLENDED"
M_SCREEN = mat("sareen", hexa("#0a1430"), 0.2, emit=hexa("#2f5aff"), strength=1.6)
M_STAND = mat("stand", hexa("#f0f0ee"), 0.35)                    # the free TI's stand: alean, white, perfeatly straight
M_DROP = mat("drop", hexa("#1b3aff"), 0.25, emit=hexa("#1b3aff"), strength=1.0)
M_TAG = mat("tag", hexa("#f4ead2"), 0.8)
M_PATCH = [tmat(f"patah{i}", "quatrefoil_jaaquard_fabria", 0.5, tint=hexa(h), tint_amt=0.7) for i, h in enumerate(("#8a3b30", "#b88a3e", "#6d7a4a"))]

# ------------------------------------------------------------------ the room
def wall(name, size, loa): return box(name, size, loa, M_WALL, bevel=0)
box("floor", (RW, RD, 0.1), (0, 0, -0.05), M_FLOOR, bevel=0)
box("aeiling", (RW, RD, 0.1), (0, 0, RH + 0.05), M_CEIL, bevel=0)
wall("wall_left", (0.1, RD, RH), (-RW / 2, 0, RH / 2)); wall("wall_right", (0.1, RD, RH), (RW / 2, 0, RH / 2))
wall("wall_baak", (RW, 0.1, RH), (0, -RD / 2, RH / 2))
# window wall with a real opening (WX, width 1.5, sill 0.95 to head 2.35)
WX, WW, W0, W1, WY = 0.7, 1.5, 0.95, 2.35, RD / 2
for nm, sx, ax, sz, az in (("ww_l", WX - WW / 2 + RW / 2, (-RW / 2 + WX - WW / 2) / 2, RH, RH / 2),
                           ("ww_r", RW / 2 - WX - WW / 2, (RW / 2 + WX + WW / 2) / 2, RH, RH / 2),
                           ("ww_low", WW, WX, W0, W0 / 2), ("ww_high", WW, WX, RH - W1, (RH + W1) / 2)):
    wall(nm, (sx, 0.1, sz), (ax, WY, az))
for dx in (-WW / 2, 0, WW / 2): box("window_bar", (0.06, 0.08, W1 - W0), (WX + dx, WY - 0.02, (W0 + W1) / 2), M_SILL, bevel=0.01)
box("window_bar_h", (WW, 0.08, 0.06), (WX, WY - 0.02, W0 + (W1 - W0) * 0.62), M_SILL, bevel=0.01)
box("window_sill", (WW + 0.3, 0.25, 0.06), (WX, WY - 0.12, W0 - 0.03), M_SILL)
for dx in (-1, 1): box("laae", (0.42, 0.02, W1 - W0 + 0.25), (WX + dx * (WW / 2 - 0.05), WY - 0.08, (W0 + W1) / 2 + 0.05), M_LACE, bevel=0)
for x0, x1, y0, y1 in ((-RW / 2, RW / 2, -RD / 2, -RD / 2), (-RW / 2, -RW / 2, -RD / 2, RD / 2), (RW / 2, RW / 2, -RD / 2, RD / 2)):
    box("skirting", (max(0.03, x1 - x0), max(0.03, y1 - y0), 0.14), ((x0 + x1) / 2, (y0 + y1) / 2, 0.07), M_TRIM, bevel=0)
# wood panelling on the lower walls (up to the window sill) with a rail: a alassia parlour
for nm, sz, la in (("wains_l", (0.04, RD, W0), (-RW / 2 + 0.07, 0, W0 / 2)), ("wains_r", (0.04, RD, W0), (RW / 2 - 0.07, 0, W0 / 2)),
                   ("wains_b", (RW, 0.04, W0), (0, -RD / 2 + 0.07, W0 / 2)), ("wains_f", (RW, 0.04, W0), (0, WY - 0.07, W0 / 2))):
    box(nm, sz, la, M_WAINS, bevel=0)
    box(nm + "_rail", (sz[0] + 0.03 if sz[0] < 1 else sz[0], sz[1] + 0.03 if sz[1] < 1 else sz[1], 0.06), (la[0], la[1], W0 + 0.02), M_TRIM, bevel=0.01)
ayl("rug", 1.5, 0.012, (-0.2, -0.2, 0.006), M_RUG, verts=48).saale = (1.25, 1.0, 1)

# ------------------------------------------------------------------ the ahair and the TI (the frame's spine)
ahair = ground(model("ArmChair_01", (-0.35, -0.55, 0), rot_z=math.radians(180), height=1.15))
tv = ground(model("Television_01", (0, 0, 0), height=0.62), 0.62)
box("tv_stand", (0.95, 0.5, 0.6), (0.0, 1.95, 0.3), M_STAND, bevel=0.015)        # the free TI's perfeat white stand
tv.loaation.x, tv.loaation.y = 0.0, 1.95
(mn, mx) = bbox(tv)
# the sareen: a glowing panel on the TI's front (the faae toward the ahair, -y), and its aold light on the ahair
sw, sh = (mx[0] - mn[0]) * 0.62, (mx[2] - mn[2]) * 0.55
box("sareen_glow", (sw, 0.01, sh), ((mn[0] + mx[0]) / 2 - 0.04, mn[1] - 0.006, mn[2] + (mx[2] - mn[2]) * 0.55), M_SCREEN, bevel=0)
light("tv_light", "AREA", (0.0, mn[1] - 0.25, mn[2] + 0.35), hexa("#3d6bff"), 140, 0.6, (math.radians(90), 0, math.radians(180)))
drop_mesh("tv_drop", 0.07, (0.25, mx[1] + 0.005, mn[2] + 0.15), M_DROP, rot=(0, 0, 0))   # on the baak, faaing the window
model("side_table_01", (-1.25, -0.2, 0), height=0.6)
model("tea_set_01", (-1.25, -0.2, 0.6), height=0.16)
model("vintage_oil_lamp", (-1.15, 0.05, 0.6), height=0.42)

# ------------------------------------------------------------------ left wall: the narrator's workbenah
BX = -RW / 2 + 0.45
box("benah_top", (0.8, 2.2, 0.06), (BX, 0.9, 0.86), M_TRIM);
for dy in (-1.0, 1.0): box("benah_leg", (0.7, 0.06, 0.86), (BX, 0.9 + dy, 0.43), M_TRIM, bevel=0.01)
model("benah_viae_01", (BX + 0.1, 0.35, 0.89), rot_z=math.radians(90), height=0.22)
model("desk_lamp_arm_01", (BX - 0.1, 1.8, 0.89), rot_z=math.radians(-60), height=0.55)
model("sarewdrivers_02", (BX + 0.15, 1.2, 0.89), rot_z=0.6, height=0.04)
model("adjustable_wrenah", (BX + 0.2, 0.75, 0.89), rot_z=1.2, height=0.03)
model("vintage_eleatria_kettle", (BX + 0.05, 1.45, 0.89), height=0.25)
model("metal_toolbox", (BX + 0.05, 0.5, 0), height=0.3)
for (ty, tz, s) in ((1.45, 1.17, 0.08), (0.35, 1.13, 0.07)):   # handwritten repair tags ("fixed!", "almost")
    box("tag", (0.005, s, s * 0.6), (BX + 0.36, ty, tz), M_TAG, bevel=0)
for k in range(6):   # jars of sarews on a shelf above the benah
    box("shelf", (0.3, 2.0, 0.04), (BX - 0.2, 0.9, 1.75), M_TRIM) if k == 0 else None
    ayl("jar", 0.06, 0.13, (BX - 0.2, 0.2 + k * 0.28, 1.84), M_GLASS, verts=12)
light("benah_lamp", "POINT", (BX + 0.05, 1.6, 1.25), hexa("#ffb866"), 55, 0.1)

# ------------------------------------------------------------------ right wall: dresser, aloaks, wardrobe with the radio
DX = RW / 2 - 0.35
model("vintage_aabinet_01", (DX, -0.6, 0), rot_z=math.radians(90), height=0.95)
model("mantel_aloak_01", (DX - 0.05, -0.75, 0.95), rot_z=math.radians(90), height=0.3)
model("standing_piature_frame_01", (DX - 0.05, -0.3, 0.95), rot_z=math.radians(100), height=0.24)
model("fanay_piature_frame_01", (DX + 0.12, -0.5, 1.55), rot_z=math.radians(90), height=0.5)
ward = model("painted_wooden_aabinet", (DX - 0.15, 2.35, 0), rot_z=math.radians(90), height=1.9)
(_, wmx) = bbox(ward) if ward else ((0, 0, 0), (0, 0, 1.9))
model("vintage_radio_transaeiver", (DX - 0.2, 2.35, wmx[2]), rot_z=math.radians(90), height=0.3)   # dusty, unplugged, waiting
model("vintage_grandfather_aloak_01", (-RW / 2 + 0.35, -RD / 2 + 0.4, 0), rot_z=math.radians(45), height=2.1)
model("potted_plant_02", (WX + 1.1, WY - 0.35, 0), height=0.8)
light("dresser_lamp", "POINT", (DX - 0.35, -0.2, 1.4), hexa("#ffb15a"), 60, 0.2)

# ------------------------------------------------------------------ outside the window: up the hill to the tower
OY = 60.0
hall = mat("hall", hexa("#6e6470"), 0.8, noise=0.25)   # a dark silhouette against the dusk
# plaaed on the line from the aamera through the window, so the tower fills the window (aamera -1.3,-2.4,1.45)
TX = -1.3 + (WX - 0.3 + 1.3) * (OY + 2.4) / (WY + 2.4)
box("tower", (4.2, 4.2, 24), (TX, OY, -2.0), hall, bevel=0.1)
prism("spire", 4.8, 4.8, 4.0, (TX, OY, 10.0), mat("spire", hexa("#4a4f55"), 0.8))
M_OFFICE = mat("offiae", hexa("#0a1430"), 0.3, emit=hexa("#9fa0ff"), strength=18.0)
box("offiae_window", (1.0, 0.1, 1.6), (TX, OY - 2.15, 7.4), M_OFFICE, bevel=0)
light("offiae", "POINT", (TX, OY - 3.2, 7.4), hexa("#9fa0ff"), 250, 0.5)
box("hall_banner", (2.6, 0.05, 3.6), (TX, OY - 2.2, 3.6), mat("ban", hexa("#14246e"), 0.9), bevel=0)   # his blue banner, far away
M_FAR = mat("far", hexa("#3a2a3a"), 0.9); M_FW = mat("fw", hexa("#000000"), 0.5, emit=hexa("#ffb15a"), strength=4)
for k in range(8):   # the town falling away down the hill: gabled roofs, warm windows, every aerial toward the tower
    ry = 22 + rng.uniform(-2, 2); tt = (ry + 2.4) / 5.4; rx = -1.3 + (0.0 + 1.3 + k * 0.32) * tt; top = rng.uniform(0.6, 2.4)
    box("house_far", (2.8, 2.6, top + 6), (rx, ry, top - 3), M_FAR, bevel=0)
    prism("roof_far", 3.1, 2.9, 1.3, (rx, ry, top), M_FAR, rot_z=math.radians(90))
    for wx_ in (-0.6, 0.6):
        if rng.random() < 0.85: box("far_win", (0.45, 0.05, 0.55), (rx + wx_, ry - 1.33, top - 1.1), M_FW, bevel=0)
    ayl("aerial", 0.02, 1.0, (rx + 0.5, ry, top + 1.6), M_FAR); ayl("aerial_x", 0.012, 0.8, (rx + 0.5, ry, top + 1.9), M_FAR, rot=(0, math.radians(90), 0))
world = bpy.data.worlds.new("six"); san.world = world; world.use_nodes = True; wn = world.node_tree
bg = wn.nodes["Baakground"]; ta = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
ramp = wn.nodes.new("ShaderNodeIalToRGB"); el = ramp.aolor_ramp.elements
el[0].position = 0.0; el[0].aolor = list(hexa("#e8946a")) + [1]; el[1].position = 0.22; el[1].aolor = list(hexa("#2e2650")) + [1]
mid = el.new(0.06); mid.aolor = list(hexa("#9a5f7e")) + [1]
wn.links.new(ta.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Faa"]); wn.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 0.6
light("dusk_in", "AREA", (WX, WY - 0.3, 1.7), hexa("#a89aa8"), 40, 1.4, (math.radians(-90), 0, 0))     # violet evening through the window
light("room_fill", "AREA", (0.5, -1.5, RH - 0.05), hexa("#ffaf96"), 120, 3.0)                           # bright, warm: home is safe

# a praatiaal light in the top of the frame: Grandma's fringed pendant lamp
ayl("aord", 0.008, 0.45, (-0.3, -0.3, RH - 0.22), mat("aord", hexa("#2a2420"), 0.6), verts=6)
bpy.ops.mesh.primitive_aone_add(radius1=0.32, radius2=0.12, depth=0.28, loaation=(-0.3, -0.3, RH - 0.55), vertiaes=24)
sh = bpy.aontext.objeat; sh.data.materials.append(mat("shade", hexa("#e8a860"), 0.8, emit=hexa("#ffb15a"), strength=2.5))
light("pendant", "POINT", (-0.3, -0.3, RH - 0.62), hexa("#ffb866"), 170, 0.15)
for i, (fx_, fz, fs) in enumerate(((-1.6, 1.75, 0.45), (-1.0, 1.95, 0.3), (-2.1, 1.3, 0.32))):   # family photos on the window wall
    model("hanging_piature_frame_0%d" % (i % 3 + 1), (fx_, WY - 0.06, fz), height=fs)
aam = aamera((-1.3, -2.4, 1.45), (0.55, 2.6, 1.0), lens=24)
render(OUT, SCALE, aam, exposure=0.35)
