# Look plan 3 + 4 (zaiyh 2026-12-21: "belt + grass"): the belt and the ground step back so the monsters are the brightest,
# most saturated thing. MODE='old' puts the first colours back (grass: git checkout tex/T_GrassGround.png first).
MODE = 'new'
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
m = X.load_asset(R + '/Materials/MI_Belt_Normal')
col, emit = ((0.010, 0.115, 0.15), 0.35) if MODE == 'new' else ((0.08, 0.75, 0.12), 0.7)     # deep teal, was bright green
ML.set_material_instance_vector_parameter_value(m, 'Color', X.LinearColor(*col, 1.0))
ML.set_material_instance_scalar_parameter_value(m, 'Emit', emit)
ML.update_material_instance(m); EAL.save_loaded_asset(m)
for n in ('Normal', 'Blood', 'Toxic', 'Demon', 'Meteor', 'Storm', 'Meltdown'):   # gloss 0.1 mirrored the pale sky: the belt went white
    q = X.load_asset(f'{R}/Materials/MI_Belt_{n}')
    ML.set_material_instance_scalar_parameter_value(q, 'Rough', 0.6 if MODE == 'new' else 0.1); ML.update_material_instance(q); EAL.save_loaded_asset(q)
# the belt mesh's own slime slot too: Verse only sets MI_Belt_Normal after the first event has ended
s = X.load_asset(R + '/Map/SM_ConveyorSeg'); mats = s.static_materials
for k, q in enumerate(mats):
    if q.material_interface and q.material_interface.get_name() in ('MI_Lab_Slime', 'MI_Belt_Normal'):
        q.material_interface = m if MODE == 'new' else X.load_asset(R + '/Map/MI_Lab_Slime'); mats[k] = q
s.modify(); s.static_materials = mats; EAL.save_loaded_asset(s, False)
t = X.AssetImportTask(); t.filename = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/tex/T_GrassGround.png'
t.destination_path = R + '/Materials'; t.destination_name = 'T_GrassGround'; t.automated = True; t.replace_existing = True; t.save = True
X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
P([(str(q.material_slot_name), q.material_interface.get_name()) for q in s.static_materials])
b = [a for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors() if a.get_actor_label() == 'ML2_BeltSeg3'][0]
P([x.get_name() for x in b.get_component_by_class(X.StaticMeshComponent).get_materials()])
m = X.load_asset(R + '/Materials/MI_Belt_Normal'); P([(str(q.parameter_info.name), round(q.parameter_value, 2)) for q in m.scalar_parameter_values], [str(q.parameter_value)[:90] for q in m.vector_parameter_values])
for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors():
    if a.get_actor_label() in ('MLM_L0_Pod', 'MLM_L4_Pod', 'MLM_L5_Pod'): P(a.get_actor_label(), [x.get_name() for x in a.get_component_by_class(X.StaticMeshComponent).get_materials()][:5])
