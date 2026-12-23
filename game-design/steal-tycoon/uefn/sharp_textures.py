# Full-size textures (2026-12-21): imported prop textures came in with LODBias 1-2, so the 4K hub props showed at 1024 px
# in game. Sets LODBias 0 on every project texture and saves them. Same fix as beast-game/test/maps/sharp.py.
X = unreal
reg = X.AssetRegistryHelpers.get_asset_registry()
fixed = []
for a in reg.get_assets_by_path('/501b7e32-197f-4918-85fb-e556f28c8ee5', True):
    if str(a.asset_class_path.asset_name) != 'Texture2D': continue
    t = a.get_asset()
    if t.get_editor_property('lod_bias') != 0:
        t.modify(); t.set_editor_property('lod_bias', 0)
        X.EditorAssetLibrary.save_loaded_asset(t, False)
        fixed.append(t.get_name())
P('fixed', len(fixed), fixed)
