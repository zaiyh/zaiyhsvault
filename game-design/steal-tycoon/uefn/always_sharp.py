# Playtest 5 (zaiyh plays on Performance mode, Textures LOW, where Fortnite only loads tiny versions of world textures): the colour pictures of the machines,
# shops, star gate, wheel, boss and his stars are always loaded in full, like the UI icons. Monsters stay streamed (too many). Undo: ON = False.
X = unreal; ON = globals().get('ON', True); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; reg = X.AssetRegistryHelpers.get_asset_registry(); mb = 0; done = []
WANT = ('T_SpiralordHD', 'T_UniStars', 'T_WheelFace', 'T_StarCarpet', 'T_RebirthShop_C') + tuple(f'T_{m}_C{i}' for m in ('WheelStand', 'FuseMachine', 'WavePortal', 'GearStall', 'StarGate') for i in range(4))
for a in reg.get_assets_by_path(R, True):
    if str(a.asset_class_path.asset_name) != 'Texture2D' or str(a.asset_name) not in WANT: continue
    n = str(a.asset_name); used = [str(r) for r in reg.get_referencers(a.package_name, X.AssetRegistryDependencyOptions())]
    if not used: done.append(n + ' UNUSED'); continue
    t = a.get_asset(); t.modify(); t.set_editor_property('never_stream', ON); t.set_editor_property('lod_group', X.TextureGroup.TEXTUREGROUP_UI if ON else X.TextureGroup.TEXTUREGROUP_WORLD); t.set_editor_property('mip_gen_settings', X.TextureMipGenSettings.TMGS_SIMPLE_AVERAGE if ON else X.TextureMipGenSettings.TMGS_FROM_TEXTURE_GROUP)
    if t.blueprint_get_size_x() > 2048 or n == 'T_RebirthShop_C': t.set_editor_property('max_texture_size', 2048)
    X.EditorAssetLibrary.save_loaded_asset(t, False); k = min(2048, t.blueprint_get_size_x()); mb += k * k * .5 * 1.333 / 1e6; done.append(n)
P(len(done), 'pictures, about', round(mb), 'MB always loaded if BC1', done)
