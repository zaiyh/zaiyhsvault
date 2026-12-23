# Import the Blender map kit (blender/out/labpod, blender/out/props, blender/out/tex) into StealTycoon/Map.
# Builds M_LabSurface: Color x Detail texture, Normal map, Tile (UVs are metres), optional UV pan (slime belt),
# Emit, Rough, Metal. One MI per material slot + per-lab accent/glow MIs. Walk-on (complex-as-simple) collision.
# Run inside UEFN via mcp.py py. Prints one line per mesh.
X = unreal; sml = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); at = X.AssetToolsHelpers.get_asset_tools(); mel = X.MaterialEditingLibrary; EAL = X.EditorAssetLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Map'; DT = D + '/Textures'
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/'
MESHES = [('labpod', 'SM_LabPod')] + [('props', n) for n in ('SM_SpecimenPlinth', 'SM_CollectPad', 'SM_LockPad', 'SM_ConveyorSeg',
                                                              'SM_LaneTile', 'SM_TheMachine', 'SM_LaserFrame', 'SM_LaserBar')]
TEX = ['Panel', 'Metal', 'Floor', 'Slime']
TNAMES = [f'T_{t}' for t in TEX] + [f'T_{t}_N' for t in TEX] + ['T_White', 'T_Flat_N']

# ---- textures
tasks = []
for n in TNAMES:
    t = X.AssetImportTask(); t.filename = f'{B}tex/{n}.png'; t.destination_path = DT; t.destination_name = n
    t.automated = True; t.save = False; t.replace_existing = True; tasks.append(t)
at.import_asset_tasks(tasks)
def tex(n):
    tx = X.load_asset(f'{DT}/{n}')
    if n.endswith('_N'):
        tx.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); tx.set_editor_property('srgb', False)
    EAL.save_asset(f'{DT}/{n}', only_if_is_dirty=False); return tx
TX = {n: tex(n) for n in TNAMES}

# ---- parent material
mp = D + '/M_LabSurface'
m = X.load_asset(mp) or at.create_asset('M_LabSurface', D, X.Material, X.MaterialFactoryNew())
mel.delete_all_material_expressions(m)
def E(cls, x, y, **props):
    e = mel.create_material_expression(m, cls, x, y)
    for k, v in props.items(): e.set_editor_property(k, v)
    return e
def S(name, val, x, y): return E(X.MaterialExpressionScalarParameter, x, y, parameter_name=name, default_value=val)
def C(a, ao, b, bi): mel.connect_material_expressions(a, ao, b, bi)
col = E(X.MaterialExpressionVectorParameter, -500, -200, parameter_name='Color', default_value=X.LinearColor(0.8, 0.8, 0.8, 1))
tc = E(X.MaterialExpressionTextureCoordinate, -1400, 0)
uvm = E(X.MaterialExpressionMultiply, -1200, 50); C(tc, '', uvm, 'A'); C(S('Tile', 1.0, -1400, 100), '', uvm, 'B')
sp = E(X.MaterialExpressionAppendVector, -1300, 300); C(S('PanU', 0.0, -1500, 300), '', sp, 'A'); C(S('PanV', 0.0, -1500, 400), '', sp, 'B')
pm = E(X.MaterialExpressionMultiply, -1150, 250); C(E(X.MaterialExpressionTime, -1400, 250), '', pm, 'A'); C(sp, '', pm, 'B')
uv = E(X.MaterialExpressionAdd, -1000, 100); fr = E(X.MaterialExpressionFrac, -1000, 250); C(pm, '', fr, '')   # or the scrolling picture turns blocky after hours
C(uvm, '', uv, 'A'); C(fr, '', uv, 'B')
det = E(X.MaterialExpressionTextureSampleParameter2D, -800, 0, parameter_name='Detail', texture=TX['T_White']); C(uv, '', det, 'UVs')
nrm = E(X.MaterialExpressionTextureSampleParameter2D, -800, 300, parameter_name='NormalMap', texture=TX['T_Flat_N'],
        sampler_type=X.MaterialSamplerType.SAMPLERTYPE_NORMAL); C(uv, '', nrm, 'UVs')
bc = E(X.MaterialExpressionMultiply, -300, -100); C(col, '', bc, 'A'); C(det, 'RGB', bc, 'B')
em = E(X.MaterialExpressionMultiply, -150, 100); C(bc, '', em, 'A'); C(S('Emit', 0.0, -400, 150), '', em, 'B')
mel.connect_material_property(bc, '', X.MaterialProperty.MP_BASE_COLOR); mel.connect_material_property(em, '', X.MaterialProperty.MP_EMISSIVE_COLOR)
mel.connect_material_property(nrm, 'RGB', X.MaterialProperty.MP_NORMAL)
mel.connect_material_property(S('Rough', 0.55, -400, 450), '', X.MaterialProperty.MP_ROUGHNESS)
mel.connect_material_property(S('Metal', 0.0, -400, 550), '', X.MaterialProperty.MP_METALLIC)
m.set_editor_property('used_with_nanite', True)
mel.recompile_material(m); EAL.save_asset(mp, only_if_is_dirty=False)

def mi(name, rgb, emit=0.0, rough=0.55, metal=0.0, t=None, tile=1.0, pan=(0.0, 0.0)):
    p = f'{D}/{name}'
    i = X.load_asset(p) or at.create_asset(name, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    mel.set_material_instance_parent(i, m)
    mel.set_material_instance_vector_parameter_value(i, 'Color', X.LinearColor(*rgb, 1))
    for k, v in (('Emit', emit), ('Rough', rough), ('Metal', metal), ('Tile', tile), ('PanU', pan[0]), ('PanV', pan[1])):
        mel.set_material_instance_scalar_parameter_value(i, k, v)
    mel.set_material_instance_texture_parameter_value(i, 'Detail', TX[f'T_{t}'] if t else TX['T_White'])
    mel.set_material_instance_texture_parameter_value(i, 'NormalMap', TX[f'T_{t}_N'] if t else TX['T_Flat_N'])
    EAL.save_asset(p, only_if_is_dirty=False); return i
SLOT = {'Shell': mi('MI_Lab_Shell', (0.80, 0.83, 0.86), rough=0.5, t='Panel', tile=0.5),
        'Interior': mi('MI_Lab_Interior', (0.36, 0.40, 0.45), rough=0.65, t='Panel', tile=0.5),
        'Trim': mi('MI_Lab_Trim', (0.13, 0.14, 0.16), rough=0.6, metal=0.1, t='Metal'),   # matte: shiny curved trim mirrored the sky and read as octagons
        'Floor': mi('MI_Lab_Floor', (0.26, 0.28, 0.31), rough=0.7, t='Floor'),
        'Glow': mi('MI_Lab_Glow', (0.25, 1.0, 0.55), emit=2.0),
        'Lamp': mi('MI_Lab_Lamp', (1.0, 0.93, 0.82), emit=0.9),
        'Glass': mi('MI_Lab_Glass', (0.05, 0.12, 0.17), emit=0.25, rough=0.25, metal=0.0),
        'Accent': mi('MI_Lab_Accent', (0.10, 0.75, 0.30), emit=0.15, t='Metal'),
        'Hazard': mi('MI_Lab_Hazard', (1.0, 0.72, 0.05), emit=0.3, t='Metal'),
        'Slime': mi('MI_Lab_Slime', (0.08, 0.75, 0.12), emit=0.7, rough=0.1, t='Slime', tile=0.5, pan=(-1.0, 0.0))}
mi('MI_Lab_LaserLocked', (1.0, 0.05, 0.05), emit=20.0)
mi('MI_Lab_LaserOpen', (0.1, 0.9, 1.0), emit=8.0)
LAB_COL = [(0.10, 0.80, 0.30), (0.10, 0.55, 1.00), (0.95, 0.35, 0.05), (0.70, 0.15, 1.00), (1.00, 0.80, 0.05), (0.00, 0.85, 0.85), (1.00, 0.15, 0.45), (0.55, 0.95, 0.10)]
for k, c in enumerate(LAB_COL): mi(f'MI_Lab_Accent_{k}', c, emit=0.15, t='Metal'); mi(f'MI_Lab_Glow_{k}', c, emit=2.0)

# ---- meshes
tasks = []
for folder, name in MESHES:
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
    ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
    sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
    sm.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    sm.set_editor_property('build_nanite', False)   # Nanite fallback is what performance-mode/mobile players see: it cut the pod 74k -> 5.6k tris
    t = X.AssetImportTask(); t.filename = f'{B}{folder}/{name}.fbx'; t.destination_path = D; t.destination_name = name
    t.automated = True; t.save = False; t.replace_existing = True; t.options = ui; tasks.append(t)
at.import_asset_tasks(tasks)
for folder, name in MESHES:
    s = X.load_asset(f'{D}/{name}')
    mats = s.static_materials
    for k, sm in enumerate(mats):
        slot = str(sm.material_slot_name).split('_')[0]
        if slot in SLOT: sm.material_interface = SLOT[slot]
        mats[k] = sm
    s.static_materials = mats
    bs = s.get_editor_property('body_setup')
    bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    s.set_editor_property('body_setup', bs)
    # UEFN still builds a Nanite fallback; performance-mode/mobile players see that fallback, so keep it at full detail
    ns = sml.get_nanite_settings(s); ns.set_editor_property('fallback_target', X.NaniteFallbackTarget.PERCENT_TRIANGLES)
    ns.set_editor_property('fallback_percent_triangles', 1.0); ns.set_editor_property('keep_percent_triangles', 1.0)
    sml.set_nanite_settings(s, ns, apply_changes=True)
    EAL.save_asset(f'{D}/{name}', only_if_is_dirty=False)
    b = s.get_bounding_box()
    P(name, 'size', round(b.max.x - b.min.x), round(b.max.y - b.min.y), round(b.max.z - b.min.z), 'x', round(b.min.x), round(b.max.x),
      'y', round(b.min.y), round(b.max.y), 'slots', [str(x.material_slot_name) for x in mats])
