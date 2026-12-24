# Playtest 5: imports the texture-free props from blender/crisp_props.py (SM_ShopStore, SM_KeypadStand) and builds their one material.
# 2026-12-24: the keypad stand comes from out/crisp_slim, without the faces nobody can see (blender/drop_hidden.py). The store stays whole: slim, its jars threw less light on the counter.
# M_Solid = flat colour x soft shadow from the vertex colours; one instance per slot name. No texture, so it is sharp on Textures LOW too.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools()
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/crisp/'
#        colour, roughness, metal, glow
COL = {'Purple': ((.16, .02, .42), .42, 0, 0), 'Violet': ((.42, .09, .85), .42, 0, 0), 'Night': ((.03, .012, .08), .5, 0, 0), 'Teal': ((.01, .40, .40), .42, 0, 0), 'Brass': ((.80, .40, .05), .35, .35, 0), 'Steel': ((.27, .30, .38), .42, .2, 0),
       'Cream': ((.85, .77, .60), .5, 0, 0), 'Red': ((.70, .03, .03), .45, 0, 0), 'Orange': ((.95, .24, .01), .45, 0, 0), 'Leaf': ((.07, .52, .03), .45, 0, 0),
       'GGreen': ((.20, 1, .06), .5, 0, 1.3), 'GPink': ((1, .08, .60), .5, 0, 1.1), 'GCyan': ((.05, .70, 1), .5, 0, 1.2), 'GGold': ((1, .55, .06), .5, 0, 1.6), 'GCream': ((1, .90, .72), .5, 0, .55)}
p = R + '/Materials/M_Solid'
if True:
    m = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset('M_Solid', R + '/Materials', X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m)
    E = lambda c, **k: [e := ML.create_material_expression(m, getattr(X, 'MaterialExpression' + c)), [e.set_editor_property(a, v) for a, v in k.items()]][0]
    LK = ML.connect_material_expressions; TO = lambda e, pin, prop: ML.connect_material_property(e, pin, getattr(X.MaterialProperty, 'MP_' + prop))
    col = E('VectorParameter', parameter_name='Color'); vc = E('VertexColor'); lo = E('ScalarParameter', parameter_name='Shade', default_value=.30); one = E('Constant', r=1.0); mix = E('LinearInterpolate'); mul = E('Multiply'); gl = E('ScalarParameter', parameter_name='Glow', default_value=0.0); em = E('Multiply')
    ok = [LK(lo, '', mix, 'A'), LK(one, '', mix, 'B'), LK(vc, 'R', mix, 'Alpha'), LK(col, '', mul, 'A'), LK(mix, '', mul, 'B'), LK(col, '', em, 'A'), LK(gl, '', em, 'B'), TO(mul, '', 'BASE_COLOR'), TO(em, '', 'EMISSIVE_COLOR'),
          TO(E('ScalarParameter', parameter_name='Rough', default_value=.45), '', 'ROUGHNESS'), TO(E('ScalarParameter', parameter_name='Metal', default_value=0.0), '', 'METALLIC')]
    ML.recompile_material(m); EAL.save_loaded_asset(m, False); P('M_Solid links', ok)
m = X.load_asset(p); mats = {'Glass': X.load_asset(R + '/Map/Materials/M_LabGlassClear')}
for n, (c, r, me, g) in COL.items():
    q = f'{R}/Materials/MI_Solid_{n}'; i = X.load_asset(q) if EAL.does_asset_exist(q) else at.create_asset('MI_Solid_' + n, R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(i, m); ML.set_material_instance_vector_parameter_value(i, 'Color', X.LinearColor(*c, 1)); [ML.set_material_instance_scalar_parameter_value(i, k, v) for k, v in (('Rough', r), ('Metal', me), ('Glow', g))]
    ML.update_material_instance(i); EAL.save_loaded_asset(i, False); mats[n] = i
ss = X.get_editor_subsystem(X.StaticMeshEditorSubsystem)
for f, n in (('SM_LabStoreStall', 'SM_ShopStore'), ('../crisp_slim/SM_KeypadStand', 'SM_KeypadStand')):
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False; d = ui.static_mesh_import_data; d.combine_meshes = True; d.auto_generate_collision = False
    d.set_editor_property('vertex_color_import_option', X.VertexColorImportOption.REPLACE); d.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS); d.set_editor_property('build_nanite', False)
    t = X.AssetImportTask(); t.filename = V + f + '.fbx'; t.destination_path = R + '/Props'; t.destination_name = n; t.automated = True; t.replace_existing = True; t.save = False; t.options = ui; at.import_asset_tasks([t])
    sm = X.load_asset(f'{R}/Props/{n}'); miss = []
    for k, s in enumerate(sm.static_materials):
        want = mats.get(str(s.material_slot_name).split('_')[0]); miss += [] if want else [str(s.material_slot_name)]
        sm.set_material(k, want)
    if ss.get_simple_collision_count(sm) == 0: ss.add_simple_collisions(sm, X.ScriptCollisionShapeType.BOX)
    EAL.save_loaded_asset(sm, False); P(n, 'tris', sm.get_num_triangles(0), 'slots', len(sm.static_materials), 'no material', miss, 'shapes', ss.get_simple_collision_count(sm), 'vertex colours', ss.has_vertex_colors(sm))
