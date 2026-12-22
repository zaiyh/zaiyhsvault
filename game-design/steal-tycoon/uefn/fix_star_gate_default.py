# 2026-12-21: the star gate kept falling back to the SM_Aura placeholder. A creative prop takes its mesh from the CLASS's
# static_mesh setting (see build_aura.py); PB_StarGate is a copy of PB_Jar and only the placed copy had been changed, so
# every rebuild of the prop put SM_Aura back. Set it on the class; the placed gate inherits it.
X = unreal; EAL = X.EditorAssetLibrary; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/'
m = X.load_asset(R + 'SM_StarGate'); bp = X.load_asset(R + 'PB_StarGate')
cdo = X.get_default_object(X.load_object(None, R + 'PB_StarGate.PB_StarGate_C'))
bp.modify(); cdo.modify(); cdo.set_editor_property('static_mesh', m)
P('class', cdo.get_editor_property('static_mesh').get_name(), 'saved', EAL.save_loaded_asset(bp, False))
for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors():
    try: l = a.get_actor_label()
    except Exception: continue
    if l == 'ML2_StarGate':
        a.modify(); c = a.get_components_by_class(X.StaticMeshComponent)[0]; c.modify(); c.set_static_mesh(m)
        for k in range(c.get_num_materials()): c.set_material(k, m.get_material(k))
        P('placed', a.get_editor_property('static_mesh').get_name(), c.static_mesh.get_name(), [x.get_name() for x in c.get_materials()], c.get_editor_property('visible'), c.get_editor_property('hidden_in_game'))
