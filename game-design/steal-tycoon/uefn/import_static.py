# Import Meshy static props (blender/meshy_static.py output) into StealTycoon/Props with an MI on M_MonsterTex.
# Set ITEMS = [(raw_name, 'SM_Name')] first, then exec(open(<this file>).read()) via the MCP execute_python tool; returns OUT.
# Colour = meshy/raw/<raw>/<raw>.png, normal = <raw>_normal.png (normal map, sRGB off). Mesh collision: complex as simple.
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
D = R + '/Props'
BASE = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
at = X.AssetToolsHelpers.get_asset_tools()
ML = X.MaterialEditingLibrary
EAL = X.EditorAssetLibrary
OUT = []


def task(f, name, opts=None):
    t = X.AssetImportTask()
    t.filename = f; t.destination_path = D; t.destination_name = name
    t.automated = True; t.save = False; t.replace_existing = True
    if opts: t.options = opts
    return t


for raw, sm in ITEMS:
    short = sm[3:]
    o = X.FbxImportUI()
    o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False
    o.static_mesh_import_data.combine_meshes = True
    o.static_mesh_import_data.generate_lightmap_u_vs = False
    col = task(f'{BASE}meshy/raw/{raw}/{raw}.png', f'T_{short}_C')
    nrm = task(f'{BASE}meshy/raw/{raw}/{raw}_normal.png', f'T_{short}_N')
    mesh = task(f'{BASE}blender/out/{raw}/{sm}.fbx', sm, o)
    at.import_asset_tasks([col, nrm, mesh])
    tn = X.load_asset(f'{D}/T_{short}_N')
    tn.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP)
    tn.set_editor_property('srgb', False)
    mi_path = f'{D}/MI_{short}'
    if not EAL.does_asset_exist(mi_path):
        at.create_asset(f'MI_{short}', D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    mi = X.load_asset(mi_path)
    ML.set_material_instance_parent(mi, X.load_asset(R + '/Materials/M_MonsterTex'))
    ML.set_material_instance_texture_parameter_value(mi, 'Color', X.load_asset(f'{D}/T_{short}_C'))
    ML.set_material_instance_texture_parameter_value(mi, 'Normal', tn)
    ML.set_material_instance_scalar_parameter_value(mi, 'Roughness', 0.45)
    ML.set_material_instance_scalar_parameter_value(mi, 'EdgeGlow', 0.0)
    ML.update_material_instance(mi)
    m = X.load_asset(f'{D}/{sm}')
    m.set_material(0, mi)
    bs = m.get_editor_property('body_setup')
    if bs: bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    for p in (f'{D}/{sm}', mi_path, f'{D}/T_{short}_C', f'{D}/T_{short}_N'):
        EAL.save_asset(p, only_if_is_dirty=False)
    OUT.append((sm, m.get_num_triangles(0) if hasattr(m, 'get_num_triangles') else 'ok'))
