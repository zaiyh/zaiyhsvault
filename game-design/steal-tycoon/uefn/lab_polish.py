X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem)
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
c=A['MLM_L1_LockPad'].get_components_by_class(X.StaticMeshComponent)[0]
P('plate slots',[(str(s.material_slot_name),c.get_material(i).get_name()) for i,s in enumerate(c.static_mesh.static_materials)])
reg=X.AssetRegistryHelpers.get_asset_registry(); R='/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
red=[str(a.package_name) for a in reg.get_assets_by_path(R,True) if 'Lock' in str(a.asset_name) and 'Material' in str(a.asset_class_path.asset_name)]; P(red)
M=[r for r in red if r.endswith('MI_Lock_Red')]
def mod(a): a.modify(); [k.modify() for k in a.get_components_by_class(X.SceneComponent)]
for L in range(8):
    m = 1 if L < 4 else -1; pod = A[f'MLM_L{L}_Pod'].get_actor_location()
    for n in (f'ML2_L{L}_RebirthShopText', f'ML2_StandRebirth{L}Text', f'ML2_StandCollect{L}Text', f'ML2_StandSettings{L}Text', f'ML2_L{L}_LockLabel', f'ML2_L{L}_LockLabelUp'):
        a=A[n]; mod(a); a.set_actor_scale3d(X.Vector(1.25,1.25,1.25)); q=a.get_actor_location(); a.set_actor_location(X.Vector(q.x,q.y,1302+(400 if n.endswith('Up') else 0)),False,False)
    t=A.get(f'MLD_L{L}_MutantTree11') or next((a for k,a in A.items() if k.startswith(f'MLD_L{L}_MutantTree')),None)
    if t: mod(t); t.set_actor_location(X.Vector(pod.x-m*520,pod.y-m*820,t.get_actor_location().z),False,False)
    if M:
        for l in (f'MLM_L{L}_LockPad',f'MLM_L{L}_LockPadUp'):
            a=A[l]; mod(a); k=a.get_components_by_class(X.StaticMeshComponent)[0]
            for i,s in enumerate(k.static_mesh.static_materials):
                if 'low' not in str(s.material_slot_name): k.set_material(i,X.load_asset(M[0]))
