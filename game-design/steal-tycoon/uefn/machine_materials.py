# The dispenser is placed at 2.4x scale, so its UV-in-metres textures came out 2.4x too big (smeared brushed metal).
X=unreal; S=X.get_editor_subsystem(X.EditorActorSubsystem); MEL=X.MaterialEditingLibrary
D='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'; at=X.AssetToolsHelpers.get_asset_tools()
mach=[a for a in S.get_all_level_actors() if a.get_actor_label()=='MLM_TheMachine'][0]; c=mach.static_mesh_component
sc=mach.get_actor_scale3d().x
for k,m in enumerate(c.get_materials()):
    if not m or not m.get_name().startswith('MI_Lab_'): continue
    nm=m.get_name().replace('MI_Lab_','MI_Machine_')
    mi=X.load_asset(f'{D}/{nm}') if X.EditorAssetLibrary.does_asset_exist(f'{D}/{nm}') else at.create_asset(nm,D,X.MaterialInstanceConstant,X.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi,m)
    t=MEL.get_material_instance_scalar_parameter_value(m,'Tile')
    MEL.set_material_instance_scalar_parameter_value(mi,'Tile',t*sc); X.EditorAssetLibrary.save_loaded_asset(mi)
    c.set_material(k,mi); P(k,m.get_name(),'->',nm,'Tile',t,'->',round(t*sc,2))
