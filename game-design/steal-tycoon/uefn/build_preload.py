# Lag fixes in the level (2026-12-22). 1) ML2_Preload holds every material the Verse code can switch to, so none loads in the middle of a game (run again after
# adding one: blender/preload.py with the new count first). 2) Flat floor tiles, pads and screen pictures stop casting shadows nobody can see. Safe to run again.
import re, glob
X = unreal; EAL = X.EditorAssetLibrary; S = X.get_editor_subsystem(X.EditorActorSubsystem); at = X.AssetToolsHelpers.get_asset_tools()
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
names = sorted({n for f in glob.glob(V + 'verse/*.verse') for n in re.findall(r'Materials\.(M\w+)', open(f, encoding='utf-8').read())})
paths = {p.split('.')[-1]: p for p in EAL.list_assets(R + '/Materials', recursive=True)}; P('not found', [n for n in names if n not in paths])
o = X.FbxImportUI(); o.import_mesh = True; o.import_materials = False; o.import_textures = False; o.import_as_skeletal = False; o.static_mesh_import_data.combine_meshes = True; o.static_mesh_import_data.set_editor_property('auto_generate_collision', False)
t = X.AssetImportTask(); t.filename = V + 'blender/out/SM_Preload.fbx'; t.destination_path = R + '/Props'; t.destination_name = 'SM_Preload'; t.automated = True; t.replace_existing = True; t.save = False; t.options = o; at.import_asset_tasks([t]); sm = X.load_asset(R + '/Props/SM_Preload')
n = len(sm.get_editor_property('static_materials')); P('slots', n, 'materials', len(names))
for i, m in enumerate(names[:n]): sm.set_material(i, X.load_asset(paths[m]))
EAL.save_loaded_asset(sm, False)
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
if 'ML2_Preload' not in A: a = S.spawn_actor_from_object(sm, X.Vector(5000, 0, -1500)); a.set_actor_label('ML2_Preload')
# Never drawn, and its materials may not move it: the rain materials threw its triangles across the map as long coloured lines (seen 2026-12-22).
h = [a for a in S.get_all_level_actors() if a.get_actor_label() == 'ML2_Preload'][0]; c = h.get_component_by_class(X.StaticMeshComponent); h.modify(); c.modify()
c.set_editor_property('evaluate_world_position_offset', False); c.set_editor_property('visible', False); P('preload drawn', c.get_editor_property('visible'), 'moves', c.get_editor_property('evaluate_world_position_offset'))
off = 0
for a in S.get_all_level_actors():
    for c in a.get_components_by_class(X.StaticMeshComponent):
        if c.static_mesh and c.static_mesh.get_name() in ('SM_LaneTile', 'SM_LockPad', 'SM_IconPlane', 'SM_Preload') and c.get_editor_property('cast_shadow'): a.modify(); c.modify(); c.set_editor_property('cast_shadow', False); off += 1
P('shadows off on', off, type([a for a in S.get_all_level_actors() if a.get_actor_label() == 'ML2_Preload'][0]).__name__, [m.material_interface.get_name() for m in sm.get_editor_property('static_materials')][:3])
