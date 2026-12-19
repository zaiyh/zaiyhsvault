# Rarity aura instead of the jar: imports SM_Aura (blender/aura_mesh.py), builds M_Aura (translucent unlit, fades up
# with UV V), MI_Aura_<Rarity> with each MI_Rarity_<Rarity>'s Color/Glow, and puts SM_Aura (no collision) on PB_Jar.
# Run with the MCP execute_python tool: exec(open(<this file>).read()); returns OUT.
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
FBX = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/SM_Aura.fbx'
EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); ML = X.MaterialEditingLibrary
OUT = []
t = X.AssetImportTask(); t.filename = FBX; t.destination_path = R + '/Props'; t.destination_name = 'SM_Aura'
t.automated = True; t.replace_existing = True; t.save = True
ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
ui.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
t.options = ui
at.import_asset_tasks([t])
mesh = X.load_asset(R + '/Props/SM_Aura')
OUT.append(('mesh', bool(mesh)))

mp = R + '/Materials/M_Aura'
m = X.load_asset(mp)
if m:
    ML.delete_all_material_expressions(m)   # rebuild in place: the MI_Aura_* instances keep pointing at it
else:
    m = at.create_asset('M_Aura', R + '/Materials', X.Material, X.MaterialFactoryNew())
m.set_editor_property('blend_mode', X.BlendMode.BLEND_TRANSLUCENT)
m.set_editor_property('shading_model', X.MaterialShadingModel.MSM_UNLIT)
m.set_editor_property('two_sided', True)
E = lambda cls, x, y: ML.create_material_expression(m, cls, x, y)
col = E(X.MaterialExpressionVectorParameter, -900, 0); col.set_editor_property('parameter_name', 'Color')
glow = E(X.MaterialExpressionScalarParameter, -900, 200); glow.set_editor_property('parameter_name', 'Glow'); glow.set_editor_property('default_value', 0.2)
k8 = E(X.MaterialExpressionMultiply, -700, 200); k8.set_editor_property('const_b', 1.0)
ML.connect_material_expressions(glow, '', k8, 'A')
add2 = E(X.MaterialExpressionAdd, -550, 200); add2.set_editor_property('const_b', 1.5)
ML.connect_material_expressions(k8, '', add2, 'A')
emis = E(X.MaterialExpressionMultiply, -350, 0)
ML.connect_material_expressions(col, '', emis, 'A'); ML.connect_material_expressions(add2, '', emis, 'B')
uvx = E(X.MaterialExpressionTextureCoordinate, -900, 400)
mask = E(X.MaterialExpressionComponentMask, -750, 400); mask.set_editor_property('r', False); mask.set_editor_property('g', True)
ML.connect_material_expressions(uvx, '', mask, '')
# UE flips V on FBX import, so V is already 1 at the floor, 0 at the top: alpha = V^2
sq = E(X.MaterialExpressionMultiply, -450, 400)
ML.connect_material_expressions(mask, '', sq, 'A'); sq.set_editor_property('const_b', 1.0)   # linear fade: stays solid colour low down
# vertical streaks like Fortnite's loot beams: 0.35..1 from a sine around the column (U)
ux = E(X.MaterialExpressionComponentMask, -900, 700); ux.set_editor_property('r', True); ux.set_editor_property('g', False)
ML.connect_material_expressions(uvx, '', ux, '')
u12 = E(X.MaterialExpressionMultiply, -750, 700); u12.set_editor_property('const_b', 10.0)
ML.connect_material_expressions(ux, '', u12, 'A')
sn = E(X.MaterialExpressionSine, -600, 700); sn.set_editor_property('period', 1.0)
ML.connect_material_expressions(u12, '', sn, '')
s1 = E(X.MaterialExpressionMultiply, -450, 700); s1.set_editor_property('const_b', 0.325)
ML.connect_material_expressions(sn, '', s1, 'A')
s2 = E(X.MaterialExpressionAdd, -300, 700); s2.set_editor_property('const_b', 0.675)
ML.connect_material_expressions(s1, '', s2, 'A')
sqs = E(X.MaterialExpressionMultiply, -300, 500)
ML.connect_material_expressions(sq, '', sqs, 'A'); ML.connect_material_expressions(s2, '', sqs, 'B')
sq = sqs
op = E(X.MaterialExpressionScalarParameter, -450, 560); op.set_editor_property('parameter_name', 'Opacity'); op.set_editor_property('default_value', 1.0)
fade = E(X.MaterialExpressionMultiply, -300, 400)
ML.connect_material_expressions(sq, '', fade, 'A'); ML.connect_material_expressions(op, '', fade, 'B')
v3 = E(X.MaterialExpressionMultiply, -200, 300); v3.set_editor_property('const_b', 3.0)
ML.connect_material_expressions(sq, '', v3, 'A')
v4 = E(X.MaterialExpressionAdd, -100, 300); v4.set_editor_property('const_b', 1.0)
ML.connect_material_expressions(v3, '', v4, 'A')
emis2 = E(X.MaterialExpressionMultiply, -50, 100)
ML.connect_material_expressions(emis, '', emis2, 'A'); ML.connect_material_expressions(v4, '', emis2, 'B')
ML.connect_material_property(emis2, '', X.MaterialProperty.MP_EMISSIVE_COLOR)
ML.connect_material_property(fade, '', X.MaterialProperty.MP_OPACITY)
ML.recompile_material(m); EAL.save_loaded_asset(m)

for r in ['Common', 'Uncommon', 'Rare', 'Epic', 'Legendary', 'Mythic', 'Secret']:
    src = X.load_asset(f'{R}/Materials/MI_Rarity_{r}')
    p = f'{R}/Materials/MI_Aura_{r}'
    mi = X.load_asset(p) or at.create_asset(f'MI_Aura_{r}', R + '/Materials', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(mi, m)
    c = [v.parameter_value for v in src.get_editor_property('vector_parameter_values') if str(v.parameter_info.name) == 'Color']
    g = [v.parameter_value for v in src.get_editor_property('scalar_parameter_values') if str(v.parameter_info.name) == 'Glow']
    if c: ML.set_material_instance_vector_parameter_value(mi, 'Color', c[0])
    if g: ML.set_material_instance_scalar_parameter_value(mi, 'Glow', g[0])
    EAL.save_loaded_asset(mi)
    OUT.append((r, [round(x, 2) for x in (c[0].r, c[0].g, c[0].b)] if c else None, round(g[0], 2) if g else None))

# PB_Jar (the pooled ShelfJars/BeltJars props) shows SM_Aura through the class's StaticMesh setting
# (a creative prop's StaticMeshComponent0 takes its mesh from the class default, not the component template).
cdo = X.get_default_object(X.load_object(None, R + '/Props/PB_Jar.PB_Jar_C'))
cdo.set_editor_property('static_mesh', mesh)
EAL.save_loaded_asset(X.load_asset(R + '/Props/PB_Jar'))
OUT
