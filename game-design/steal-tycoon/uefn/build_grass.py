# Grass ground instead of the green Creative grid: imports tex/T_GrassGround.png (make_grass_tex.py), builds M_GrassGround
# (world-aligned UVs, 12 m per repeat, so the huge BuilderGridPlane scale doesn't matter), puts it on every
# BuilderGridPlane, and scatters Fortnite Creative grass-blade patches on the open ground for depth.
# Run with the MCP execute_python tool: exec(open(<this file>).read()); OUT
import random
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
PNG = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/tex/T_GrassGround.png'
EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); ML = X.MaterialEditingLibrary
S = X.get_editor_subsystem(X.EditorActorSubsystem)
OUT = []
t = X.AssetImportTask(); t.filename = PNG; t.destination_path = R + '/Materials'; t.destination_name = 'T_GrassGround'
t.automated = True; t.replace_existing = True; t.save = True
at.import_asset_tasks([t])
tex = X.load_asset(R + '/Materials/T_GrassGround')

m = X.load_asset(R + '/Materials/M_GrassGround')
if m:
    ML.delete_all_material_expressions(m)
else:
    m = at.create_asset('M_GrassGround', R + '/Materials', X.Material, X.MaterialFactoryNew())
E = lambda cls, x, y: ML.create_material_expression(m, cls, x, y)
wp = E(X.MaterialExpressionWorldPosition, -800, 0)
xy = E(X.MaterialExpressionComponentMask, -650, 0); xy.set_editor_property('r', True); xy.set_editor_property('g', True); xy.set_editor_property('b', False)
ML.connect_material_expressions(wp, '', xy, '')
sc = E(X.MaterialExpressionDivide, -500, 0); sc.set_editor_property('const_b', 1200.0)
ML.connect_material_expressions(xy, '', sc, 'A')
ts = E(X.MaterialExpressionTextureSample, -300, 0); ts.set_editor_property('texture', tex)
ML.connect_material_expressions(sc, '', ts, 'UVs')
ML.connect_material_property(ts, 'RGB', X.MaterialProperty.MP_BASE_COLOR)
rough = E(X.MaterialExpressionConstant, -300, 250); rough.set_editor_property('r', 0.95)
ML.connect_material_property(rough, '', X.MaterialProperty.MP_ROUGHNESS)
ML.recompile_material(m); EAL.save_loaded_asset(m)

n = 0
for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('BuilderGridPlane'):
        for c in a.get_components_by_class(X.StaticMeshComponent):
            if c.get_editor_property('static_mesh'):
                c.set_material(0, m); n += 1
OUT.append(('grid planes', n))

# Blade patches REMOVED 2026-12-19: /Game/Creative/.../GrassPatch meshes fail UEFN validation (disallowed /Game reference).
# If tufts come back, use /FortniteFoliage/Meshes/CP_CH4_GrassPlants_0x (made for UEFN) and validate before telling zaiyh.
