# Map design A-D (zaiyh 2026-12-23, "let's do it"; picture: refs/map_choices_2026-12-23.jpg). Run inside UEFN. Idempotent: clears ML2_Design_* first.
# AFTER running this: run uefn/build_boss.py PART place, then PART wire. The boss event needs its own statue prop, not the plain one built here.
# A = giant Spiral Man behind the end wall, breathing slowly. B = four huge specimen tanks along the end wall. C = a mutant tree in every
# gap between labs, on the side without the outside staircase. D = paving (blender/shop_pad.py) under the six hub shops.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; D = R + '/Map'; EAL = X.EditorAssetLibrary
S = X.get_editor_subsystem(X.EditorActorSubsystem); sml = X.get_editor_subsystem(X.StaticMeshEditorSubsystem)
FBX = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/blender/out/shoppad/SM_ShopPad.fbx'
MATS = {'Floor': 'MI_Lab_Floor', 'Trim': 'MI_Lab_Trim', 'Glow': 'MI_Lab_Glow_5', 'Accent': 'MI_Lab_Accent_3'}

if not EAL.does_asset_exist(D + '/SM_ShopPad'):          # same import settings as import_map.py
    ui = X.FbxImportUI(); ui.import_mesh = True; ui.import_as_skeletal = False; ui.import_materials = False; ui.import_textures = False
    ui.mesh_type_to_import = X.FBXImportType.FBXIT_STATIC_MESH
    d = ui.static_mesh_import_data; d.combine_meshes = True; d.auto_generate_collision = False; d.generate_lightmap_u_vs = True
    d.set_editor_property('normal_import_method', X.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS); d.set_editor_property('build_nanite', False)
    t = X.AssetImportTask(); t.filename = FBX; t.destination_path = D; t.destination_name = 'SM_ShopPad'
    t.automated = True; t.save = False; t.replace_existing = True; t.options = ui; X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
    m = X.load_asset(D + '/SM_ShopPad'); ms = m.static_materials
    for k, s in enumerate(ms): s.material_interface = X.load_asset(D + '/' + MATS[str(s.material_slot_name).split('_')[0]]); ms[k] = s
    m.static_materials = ms
    b = m.get_editor_property('body_setup'); b.set_editor_property('collision_trace_flag', X.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); m.set_editor_property('body_setup', b)
    n = sml.get_nanite_settings(m); n.set_editor_property('fallback_target', X.NaniteFallbackTarget.PERCENT_TRIANGLES)
    n.set_editor_property('fallback_percent_triangles', 1.0); n.set_editor_property('keep_percent_triangles', 1.0); sml.set_nanite_settings(m, n, apply_changes=True)
    EAL.save_asset(D + '/SM_ShopPad', only_if_is_dirty=False)

for a in S.get_all_level_actors():
    if a.get_actor_label().startswith('ML2_Design_'): S.destroy_actor(a)
def put(label, path, loc, yaw, scale, always=False, shadow=True):
    a = S.spawn_actor_from_object(X.load_asset(R + path), X.Vector(*loc), X.Rotator(0, 0, yaw)); a.modify()
    a.set_actor_label('ML2_Design_' + label); a.set_folder_path('MonsterLab/Map/Design'); a.set_actor_scale3d(X.Vector(scale, scale, scale))
    if always: a.set_editor_property('is_spatially_loaded', False)      # seen from the far end of the map, so never streamed out
    c = a.get_component_by_class(X.MeshComponent); c.set_editor_property('cast_shadow', shadow); return a

g = put('Giant', '/Spiralord_Meshy/SK_SpiralordMeshy', (15300, -2300, 1000), 90, 22, always=True, shadow=False)
c = g.skeletal_mesh_component; c.set_editor_property('animation_mode', X.AnimationMode.ANIMATION_SINGLE_NODE)
an = c.get_editor_property('animation_data'); an.set_editor_property('anim_to_play', X.load_asset(R + '/Spiralord_Meshy/SK_SpiralordMeshy_Anim'))
an.set_editor_property('saved_play_rate', 0.15); c.set_editor_property('animation_data', an)      # 2 s idle -> 13 s, so it feels huge
for i, y in enumerate((-3050, -1850, 1850, 3050)): put(f'Tank{i}', '/Props/SM_SpecTank', (13250, y, 1152), 90, 4.6, always=True)
for i, x in enumerate((2900, 6100, 9300)):
    for s in (-1, 1):
        put(f'Tree{i}{"L" if s < 0 else "R"}', '/Props/SM_MutantTree', (x + (140 if s < 0 else -140), s * 2350, 1140), (90 if (i + s) % 2 else 270), 1.0)
        put(f'Pad{i}{"L" if s < 0 else "R"}', '/Map/SM_ShopPad', (x, s * 1250, 1152), 0, 1.0, shadow=False)
L = [a for a in S.get_all_level_actors() if a.get_actor_label().startswith('ML2_Design_')]
P(len(L), 'placed;', len(S.get_all_level_actors()), 'actors in all')
