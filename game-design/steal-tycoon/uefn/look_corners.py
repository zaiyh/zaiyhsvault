# zaiyh 2026-12-22: the lab-look trees/crystals (Hero3, Hero4) stood at the back wall around the book and rebirth pictures
# like frames. They move into the two back corners (x +-870, 1440 deep). Set on the PB_Look_<Theme> class, not the placed copies.
X = unreal; sds = X.get_engine_subsystem(X.SubobjectDataSubsystem); L = X.SubobjectDataBlueprintFunctionLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; reg = X.AssetRegistryHelpers.get_asset_registry()
for a in reg.get_assets_by_path(R, True):
    n = str(a.asset_name)
    if not n.startswith('PB_Look_') or 'Blueprint' not in str(a.asset_class_path.asset_name): continue
    bp = a.get_asset(); bp.modify(); hit = []
    for h in sds.k2_gather_subobject_data_for_blueprint(bp):
        o = L.get_object(sds.k2_find_subobject_data_from_handle(h))
        if o and o.get_name().replace('_GEN_VARIABLE', '') in ('Hero3', 'Hero4'):
            o.modify(); q = o.get_editor_property('relative_location'); side = -1 if 'Hero3' in o.get_name() else 1
            o.set_editor_property('relative_location', X.Vector(870 * side, q.y / abs(q.y) * 1440, q.z)); hit.append((o.get_name()[:5], round(q.x), round(q.y)))
    X.BlueprintEditorLibrary.compile_blueprint(bp); P(n, hit, X.EditorAssetLibrary.save_loaded_asset(bp, False))
