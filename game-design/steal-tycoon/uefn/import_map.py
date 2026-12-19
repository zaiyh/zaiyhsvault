# Import the Blender map pieces (blender/out/labpod, blender/out/props) as static meshes into StealTycoon/Map,
# build M_LabSurface (+ instances, one accent colour per lab) and give every mesh walk-on (complex-as-simple) collision.
# Run inside UEFN via mcp.py py. Prints one line per mesh.
X = unreal; at = X.AssetToolsHelpers.get_asset_tools(); mel = X.MaterialEditingLibrary; EAL = X.EditorAssetLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Map'
B = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/'
MESHES = [('labpod', 'SM_LabPod')] + [('props', n) for n in ('SM_SpecimenPlinth', 'SM_CollectPad', 'SM_LockPad', 'SM_ConveyorSeg', 'SM_TheMachine', 'SM_LaserFrame', 'SM_LaserBar')]

# ---- parent material: Color -> BaseColor, Color*Emit -> Emissive, Rough -> Roughness, Metal -> Metallic
mp = D + '/M_LabSurface'
m = X.load_asset(mp) or at.create_asset('M_LabSurface', D, X.Material, X.MaterialFactoryNew())
mel.delete_all_material_expressions(m)
def par(cls, name, val, y):
    e = mel.create_material_expression(m, cls, -600, y); e.set_editor_property('parameter_name', name); e.set_editor_property('default_value', val); return e
c = par(X.MaterialExpressionVectorParameter, 'Color', X.LinearColor(0.8, 0.8, 0.8, 1), 0)
em = par(X.MaterialExpressionScalarParameter, 'Emit', 0.0, 200)
ro = par(X.MaterialExpressionScalarParameter, 'Rough', 0.55, 300)
me = par(X.MaterialExpressionScalarParameter, 'Metal', 0.0, 400)
mu = mel.create_material_expression(m, X.MaterialExpressionMultiply, -300, 150)
mel.connect_material_expressions(c, '', mu, 'A'); mel.connect_material_expressions(em, '', mu, 'B')
mel.connect_material_property(c, '', X.MaterialProperty.MP_BASE_COLOR); mel.connect_material_property(mu, '', X.MaterialProperty.MP_EMISSIVE_COLOR)
mel.connect_material_property(ro, '', X.MaterialProperty.MP_ROUGHNESS); mel.connect_material_property(me, '', X.MaterialProperty.MP_METALLIC)
mel.recompile_material(m); EAL.save_asset(mp, only_if_is_dirty=False)

def mi(name, rgb, emit=0.0, rough=0.55, metal=0.0):
    p = f'{D}/{name}'
    i = X.load_asset(p) or at.create_asset(name, D, X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    mel.set_material_instance_parent(i, m)
    mel.set_material_instance_vector_parameter_value(i, 'Color', X.LinearColor(*rgb, 1))
    for k, v in (('Emit', emit), ('Rough', rough), ('Metal', metal)): mel.set_material_instance_scalar_parameter_value(i, k, v)
    EAL.save_asset(p, only_if_is_dirty=False); return i
SLOT = {'Shell': mi('MI_Lab_Shell', (0.82, 0.85, 0.88), rough=0.45), 'Trim': mi('MI_Lab_Trim', (0.10, 0.11, 0.13), rough=0.35, metal=0.6),
        'Floor': mi('MI_Lab_Floor', (0.22, 0.24, 0.27), rough=0.7), 'Glow': mi('MI_Lab_Glow', (0.25, 1.0, 0.55), emit=2.0),
        'Accent': mi('MI_Lab_Accent', (0.10, 0.75, 0.30), emit=0.3), 'Hazard': mi('MI_Lab_Hazard', (1.0, 0.72, 0.05), emit=0.4)}
mi('MI_Lab_Slime', (0.05, 0.55, 0.08), emit=0.6, rough=0.1)
mi('MI_Lab_LaserLocked', (1.0, 0.05, 0.05), emit=20.0)
mi('MI_Lab_LaserOpen', (0.1, 0.9, 1.0), emit=8.0)
LAB_COL = [(0.10, 0.80, 0.30), (0.10, 0.55, 1.00), (0.95, 0.35, 0.05), (0.70, 0.15, 1.00), (1.00, 0.80, 0.05), (0.00, 0.85, 0.85), (1.00, 0.15, 0.45), (0.55, 0.95, 0.10)]
for k, col in enumerate(LAB_COL): mi(f'MI_Lab_Accent_{k}', col, emit=0.4); mi(f'MI_Lab_Glow_{k}', col, emit=2.0)

# ---- import
tasks = []
for folder, name in MESHES:
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
    ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
    sm = ui.static_mesh_import_data; sm.combine_meshes = True; sm.auto_generate_collision = False; sm.generate_lightmap_u_vs = True
    t = X.AssetImportTask(); t.filename = f'{B}{folder}/{name}.fbx'; t.destination_path = D; t.destination_name = name
    t.automated = True; t.save = False; t.replace_existing = True; t.options = ui; tasks.append(t)
at.import_asset_tasks(tasks)
for folder, name in MESHES:
    s = X.load_asset(f'{D}/{name}')
    mats = s.static_materials
    for k, sm in enumerate(mats):
        slot = str(sm.material_slot_name).split('_')[0]
        if name == 'SM_ConveyorSeg' and slot == 'Glow': sm.material_interface = X.load_asset(D + '/MI_Lab_Slime')
        elif slot in SLOT: sm.material_interface = SLOT[slot]
        mats[k] = sm
    s.static_materials = mats
    bs = s.get_editor_property('body_setup')
    bs.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    s.set_editor_property('body_setup', bs)
    EAL.save_asset(f'{D}/{name}', only_if_is_dirty=False)
    b = s.get_bounding_box()
    P(name, 'size', round(b.max.x - b.min.x), round(b.max.y - b.min.y), round(b.max.z - b.min.z), 'minz', round(b.min.z),
      'slots', [str(x.material_slot_name) for x in mats])
