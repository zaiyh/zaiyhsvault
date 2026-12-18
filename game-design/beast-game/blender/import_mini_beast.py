# Imports the indoor mini beast (game-design/beast-game/blender/mini_beast.py -> out_mini/), made from import_beast.py, into <project>/Beast with real materials:
# one master material (colour, roughness, normal texture parameters) and one instance per part.
import unreal, os
SRC = r"C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_mini"
DEST = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Beast"
PARTS = ("Torso", "Head", "Thigh", "Shin", "UpperArm", "Forearm")
AT = unreal.AssetToolsHelpers.get_asset_tools()
EAL = unreal.EditorAssetLibrary
MEL = unreal.MaterialEditingLibrary

def log(*a):
    unreal.log("BTPY " + " ".join(str(x) for x in a))

def task(path, dest, options=None):
    t = unreal.AssetImportTask()
    t.filename = path; t.destination_path = dest
    t.automated = True; t.replace_existing = True; t.save = True
    if options:
        t.options = options
    return t

# 1. textures
tex_tasks = [task(os.path.join(SRC, "T_MiniBeast_%s_%s.png" % (p, k)), DEST + "/Textures") for p in PARTS for k in ("C", "R", "N")]
AT.import_asset_tasks(tex_tasks)
for p in PARTS:
    for k in ("R", "N"):
        t = EAL.load_asset("%s/Textures/T_MiniBeast_%s_%s" % (DEST, p, k))
        t.set_editor_property("srgb", False)
        if k == "N":
            t.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP)
        else:
            t.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
        EAL.save_loaded_asset(t)
log("textures", len(tex_tasks))

# 2. meshes, without the FBX's own materials
opts = unreal.FbxImportUI()
opts.import_materials = False
opts.import_textures = False
opts.import_mesh = True
opts.import_as_skeletal = False
opts.static_mesh_import_data.combine_meshes = True
opts.static_mesh_import_data.generate_lightmap_u_vs = False
mesh_tasks = [task(os.path.join(SRC, "SM_MiniBeast_%s.fbx" % p), DEST, opts) for p in PARTS]
AT.import_asset_tasks(mesh_tasks)

# 3. master material: baked colour (already shaded with occlusion), roughness, normal; a slight cold sheen
master = EAL.load_asset(DEST + "/M_Beast_Master")                 # shared with the big beast, already built

dark_path = DEST + "/M_Beast_Dark"
if not EAL.does_asset_exist(dark_path):
    dark = AT.create_asset("M_Beast_Dark", DEST, unreal.Material, unreal.MaterialFactoryNew())
    k = MEL.create_material_expression(dark, unreal.MaterialExpressionConstant3Vector, -300, 0)
    k.set_editor_property("constant", unreal.LinearColor(0.004, 0.003, 0.004, 1))
    MEL.connect_material_property(k, "", unreal.MaterialProperty.MP_BASE_COLOR)
    MEL.recompile_material(dark); EAL.save_loaded_asset(dark)
dark = EAL.load_asset(dark_path)
eye_path = DEST + "/M_MiniBeast_Eye"                                # red glints deep in the sockets
if not EAL.does_asset_exist(eye_path):
    eye = AT.create_asset("M_MiniBeast_Eye", DEST, unreal.Material, unreal.MaterialFactoryNew())
    k = MEL.create_material_expression(eye, unreal.MaterialExpressionConstant3Vector, -300, 0)
    k.set_editor_property("constant", unreal.LinearColor(0.5, 0.0, 0.0, 1))
    MEL.connect_material_property(k, "", unreal.MaterialProperty.MP_BASE_COLOR)
    g = MEL.create_material_expression(eye, unreal.MaterialExpressionConstant3Vector, -300, 200)
    g.set_editor_property("constant", unreal.LinearColor(6.0, 0.0, 0.0, 1))
    MEL.connect_material_property(g, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(eye); EAL.save_loaded_asset(eye)
eye = EAL.load_asset(eye_path)

# 4. one instance per part, assigned to slot 0 (the head's slot 1 is the dark sockets)
for p in PARTS:
    ipath = "%s/MI_MiniBeast_%s" % (DEST, p)
    mi = EAL.load_asset(ipath) if EAL.does_asset_exist(ipath) else AT.create_asset("MI_MiniBeast_" + p, DEST, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, master)
    for k, nm in (("C", "Color"), ("R", "Roughness"), ("N", "Normal")):
        MEL.set_material_instance_texture_parameter_value(mi, nm, EAL.load_asset("%s/Textures/T_MiniBeast_%s_%s" % (DEST, p, k)))
    MEL.update_material_instance(mi)
    EAL.save_loaded_asset(mi)
    sm = EAL.load_asset("%s/SM_MiniBeast_%s" % (DEST, p))
    slots = sm.get_editor_property("static_materials")
    for i, s in enumerate(slots):
        nm = str(s.get_editor_property("material_slot_name")); s.set_editor_property("material_interface", dark if "Dark" in nm else eye if "Eye" in nm else mi)
    sm.set_editor_property("static_materials", slots)
    EAL.save_loaded_asset(sm)
    b = sm.get_bounding_box()
    log("mesh", p, "lods", sm.get_num_lods(), "slots", len(slots), "min", b.min, "max", b.max)
log("import done")
"MINI_IMPORT_OK"
