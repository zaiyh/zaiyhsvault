# Imports the Blender beast (game-design/beast-game/blender/giant2.py -> out2/) into <project>/Beast with real materials:
# one master material (colour, roughness, normal texture parameters) and one instance per part.
import unreal, os
SRC = r"C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out2"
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
tex_tasks = [task(os.path.join(SRC, "T_Beast_%s_%s.png" % (p, k)), DEST + "/Textures") for p in PARTS for k in ("C", "R", "N")]
AT.import_asset_tasks(tex_tasks)
for p in PARTS:
    for k in ("R", "N"):
        t = EAL.load_asset("%s/Textures/T_Beast_%s_%s" % (DEST, p, k))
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
mesh_tasks = [task(os.path.join(SRC, "SM_Beast_%s.fbx" % p), DEST, opts) for p in PARTS]
AT.import_asset_tasks(mesh_tasks)

# 3. master material: baked colour (already shaded with occlusion), roughness, normal; a slight cold sheen
master_path = DEST + "/M_Beast_Master"
if EAL.does_asset_exist(master_path):
    master = EAL.load_asset(master_path)
    MEL.delete_all_material_expressions(master)
else:
    master = AT.create_asset("M_Beast_Master", DEST, unreal.Material, unreal.MaterialFactoryNew())
def param_tex(name, x, y, sampler):
    e = MEL.create_material_expression(master, unreal.MaterialExpressionTextureSampleParameter2D, x, y)
    e.set_editor_property("parameter_name", name)
    e.set_editor_property("sampler_type", sampler)
    return e
c = param_tex("Color", -600, -200, unreal.MaterialSamplerType.SAMPLERTYPE_COLOR)
r = param_tex("Roughness", -600, 100, unreal.MaterialSamplerType.SAMPLERTYPE_MASKS)
n = param_tex("Normal", -600, 400, unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
MEL.connect_material_property(c, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
MEL.connect_material_property(r, "R", unreal.MaterialProperty.MP_ROUGHNESS)
MEL.connect_material_property(n, "RGB", unreal.MaterialProperty.MP_NORMAL)
spec = MEL.create_material_expression(master, unreal.MaterialExpressionConstant, -300, 250)
spec.set_editor_property("r", 0.35)
MEL.connect_material_property(spec, "", unreal.MaterialProperty.MP_SPECULAR)
MEL.recompile_material(master)
EAL.save_loaded_asset(master)

dark_path = DEST + "/M_Beast_Dark"
if not EAL.does_asset_exist(dark_path):
    dark = AT.create_asset("M_Beast_Dark", DEST, unreal.Material, unreal.MaterialFactoryNew())
    k = MEL.create_material_expression(dark, unreal.MaterialExpressionConstant3Vector, -300, 0)
    k.set_editor_property("constant", unreal.LinearColor(0.004, 0.003, 0.004, 1))
    MEL.connect_material_property(k, "", unreal.MaterialProperty.MP_BASE_COLOR)
    MEL.recompile_material(dark); EAL.save_loaded_asset(dark)
dark = EAL.load_asset(dark_path)

# 4. one instance per part, assigned to slot 0 (the head's slot 1 is the dark sockets)
for p in PARTS:
    ipath = "%s/MI_Beast_%s" % (DEST, p)
    mi = EAL.load_asset(ipath) if EAL.does_asset_exist(ipath) else AT.create_asset("MI_Beast_" + p, DEST, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, master)
    for k, nm in (("C", "Color"), ("R", "Roughness"), ("N", "Normal")):
        MEL.set_material_instance_texture_parameter_value(mi, nm, EAL.load_asset("%s/Textures/T_Beast_%s_%s" % (DEST, p, k)))
    MEL.update_material_instance(mi)
    EAL.save_loaded_asset(mi)
    sm = EAL.load_asset("%s/SM_Beast_%s" % (DEST, p))
    slots = sm.get_editor_property("static_materials")
    for i, s in enumerate(slots):
        s.set_editor_property("material_interface", dark if "Dark" in str(s.get_editor_property("material_slot_name")) else mi)
    sm.set_editor_property("static_materials", slots)
    EAL.save_loaded_asset(sm)
    b = sm.get_bounding_box()
    log("mesh", p, "slots", len(slots), "min", b.min, "max", b.max)
log("import done")
