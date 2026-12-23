# One material per monster and special version (48 x 12) with the monster's own colour + bump on M_Mut_<Version>, then onto the
# 1,152 variant props. PART = 'mi' (instances) or 'bp' (props); NAMES picks monsters. Run mutations_keep.py first; safe to run again.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; at = X.AssetToolsHelpers.get_asset_tools(); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
MUTS = ['Radiant', 'Toxic', 'Frozen', 'Molten', 'Shadow', 'Ghost', 'Cosmic', 'Glitch', 'Prism', 'Candy', 'Crystal', 'Crimson']
D = {str(a.asset_name): str(a.package_name) for a in X.AssetRegistryHelpers.get_asset_registry().get_assets_by_path(R, True)}
ALLN = sorted(k[7:] for k in D if k.startswith('PB_Mon_') and k.count('_') == 2 and not k.endswith('_Walk'))
NAMES = globals().get('NAMES', ALLN); PART = globals().get('PART', 'mi'); sub = X.get_engine_subsystem(X.SubobjectDataSubsystem); FL = X.SubobjectDataBlueprintFunctionLibrary; done = 0; bad = []
def comp(bp):
    for h in sub.k2_gather_subobject_data_for_blueprint(bp):
        o = FL.get_object(FL.get_data(h))
        if isinstance(o, X.SkeletalMeshComponent): return o
for n in NAMES:
    c, b = (X.load_asset(D[f'T_{n}Meshy_{k}']) for k in ('Color', 'Normal'))
    for mu in MUTS:
        nm = f'MI_{n}_{mu}'; p = f'{R}/Materials/Mut/{nm}'
        if PART == 'mi':
            mi = X.load_asset(p) if EAL.does_asset_exist(p) else at.create_asset(nm, R + '/Materials/Mut', X.MaterialInstanceConstant, X.MaterialInstanceConstantFactoryNew())
            ML.set_material_instance_parent(mi, X.load_asset(f'{R}/Materials/M_Mut_{mu}')); ML.set_material_instance_texture_parameter_value(mi, 'Color', c); ML.set_material_instance_texture_parameter_value(mi, 'Normal', b)
            if ML.get_material_instance_texture_parameter_value(mi, 'Color') != c: bad.append(nm)
            EAL.save_loaded_asset(mi, False); done += 1; continue
        mi = X.load_asset(p)
        for kind in ('', '_Walk'):
            bp = X.load_asset(f'{R}/Props/Monsters/Variants/PB_Mon_{n}{kind}_{mu}'); o = comp(bp) if bp else None
            if not o or not mi: bad.append((n, kind, mu)); continue
            if [m.get_name() if m else None for m in o.get_editor_property('override_materials')] == [nm]: done += 1; continue
            bp.modify(); o.modify(); o.set_editor_property('override_materials', [mi]); X.BlueprintEditorLibrary.compile_blueprint(bp); EAL.save_loaded_asset(bp, False); done += 1
P(PART, len(NAMES), 'done', done, 'bad', bad[:5], len(bad))
