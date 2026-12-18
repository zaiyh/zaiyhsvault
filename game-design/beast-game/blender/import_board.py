# Imports the station map boards (blender/board_maps.py + station_board.py -> out_board/) into <project>/Board:
# 13 copies of SM_Board.fbx (SM_Board_<map>, one material instance each, since Verse picks a mesh, not a material),
# the yellow ring, and their materials. Logs bounds and the face's UV direction so the axes can be checked.
import unreal, os, json
SRC = r"C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_board"
KEYS = json.load(open(r"C:/Users/isaia/Documents/Fortnite Projects/MyProjectBeastTrainTest/Saved/bt/stops/order.json"))
DEST = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Board"
AT = unreal.AssetToolsHelpers.get_asset_tools(); EAL = unreal.EditorAssetLibrary; MEL = unreal.MaterialEditingLibrary
def log(*a): unreal.log("BTPY " + " ".join(str(x) for x in a))
def task(path, dest, name=None, options=None):
    t = unreal.AssetImportTask(); t.filename = path; t.destination_path = dest
    t.automated = True; t.replace_existing = True; t.save = True
    if name: t.destination_name = name
    if options: t.options = options
    return t
AT.import_asset_tasks([task(os.path.join(SRC, "T_Board_%s.png" % k), DEST + "/Textures") for k in KEYS])
opts = unreal.FbxImportUI(); opts.import_materials = False; opts.import_textures = False; opts.import_mesh = True
opts.import_as_skeletal = False; opts.static_mesh_import_data.combine_meshes = True; opts.static_mesh_import_data.generate_lightmap_u_vs = False
AT.import_asset_tasks([task(os.path.join(SRC, "SM_Board.fbx"), DEST, "SM_Board_" + k, opts) for k in KEYS] + [task(os.path.join(SRC, "SM_Board_Ring.fbx"), DEST, "SM_Board_Ring", opts)])

def material(name, build):
    p = DEST + "/" + name
    if not EAL.does_asset_exist(p):
        m = AT.create_asset(name, DEST, unreal.Material, unreal.MaterialFactoryNew()); build(m); MEL.recompile_material(m); EAL.save_loaded_asset(m)
    return EAL.load_asset(p)
def board_mat(m):                       # the printed map, faintly lit so it reads in the dark stops
    t = MEL.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, -500, 0)
    t.set_editor_property("parameter_name", "Tex"); t.set_editor_property("texture", EAL.load_asset(DEST + "/Textures/T_Board_" + KEYS[0]))
    MEL.connect_material_property(t, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
    k = MEL.create_material_expression(m, unreal.MaterialExpressionConstant, -500, 250); k.set_editor_property("r", 0.35)
    x = MEL.create_material_expression(m, unreal.MaterialExpressionMultiply, -250, 200)
    MEL.connect_material_expressions(t, "RGB", x, "A"); MEL.connect_material_expressions(k, "", x, "B")
    MEL.connect_material_property(x, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    r = MEL.create_material_expression(m, unreal.MaterialExpressionConstant, -250, 400); r.set_editor_property("r", 0.85)
    MEL.connect_material_property(r, "", unreal.MaterialProperty.MP_ROUGHNESS)
def ring_mat(m):                        # glowing yellow
    c = MEL.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -300, 0); c.set_editor_property("constant", unreal.LinearColor(1.0, 0.75, 0.05, 1))
    MEL.connect_material_property(c, "", unreal.MaterialProperty.MP_BASE_COLOR)
    e = MEL.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -300, 200); e.set_editor_property("constant", unreal.LinearColor(6.0, 4.5, 0.3, 1))
    MEL.connect_material_property(e, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
master = material("M_Board", board_mat); ringm = material("M_Board_Ring", ring_mat)

def assign(sm, mi):
    slots = sm.get_editor_property("static_materials")
    for s in slots: s.set_editor_property("material_interface", mi)
    sm.set_editor_property("static_materials", slots); EAL.save_loaded_asset(sm)
for k in KEYS:
    ip = "%s/MI_Board_%s" % (DEST, k)
    mi = EAL.load_asset(ip) if EAL.does_asset_exist(ip) else AT.create_asset("MI_Board_" + k, DEST, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, master)
    MEL.set_material_instance_texture_parameter_value(mi, "Tex", EAL.load_asset("%s/Textures/T_Board_%s" % (DEST, k)))
    MEL.update_material_instance(mi); EAL.save_loaded_asset(mi)
    assign(EAL.load_asset("%s/SM_Board_%s" % (DEST, k)), mi)
ring = EAL.load_asset(DEST + "/SM_Board_Ring"); assign(ring, ringm)
sm = EAL.load_asset("%s/SM_Board_%s" % (DEST, KEYS[0])); b = sm.get_bounding_box(); rb = ring.get_bounding_box()
log("board min", b.min, "max", b.max, "ring min", rb.min, "max", rb.max)
# axis check: the face's image-left edge (u ~ 0) should be at UE -Y (seen from -X, left is -Y)
try:
    sec = unreal.ProceduralMeshLibrary.get_section_from_static_mesh(sm, 0, 0)
    verts, uvs = sec[0], sec[3]
    left = [v.y for v, t in zip(verts, uvs) if t.x < 0.01 and t.y < 0.88 and v.x < -2.0]
    log("face u=0 edge y", sorted(set(round(y) for y in left))[:4])
except Exception as e:
    log("uv check failed", e)
log("board import done", len(KEYS))
