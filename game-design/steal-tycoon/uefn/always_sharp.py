# Playtest 5 (zaiyh plays on Performance mode, Textures LOW, where Fortnite only loads tiny versions of world textures): the colour pictures of the machines,
# shops, wheel, boss, monsters, hands, lab decorations and the ground / walls are always loaded in full, like the UI icons (r.Streaming.MipBias is 16 on LOW: every
# streamed picture drops to about 64-128 px, however close he stands). Normal maps stay streamed. Costs memory (printed at the end), not download size. Undo: ON = False.
X = unreal; ON = globals().get('ON', True); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; reg = X.AssetRegistryHelpers.get_asset_registry(); mb = 0; done = []
WANT = ('T_SaturdayBoard', 'T_SpiralordHD', 'T_UniStars', 'T_WheelFace', 'T_StarCarpet', 'T_RebirthShop_C') + tuple(f'T_{m}_C{i}' for m in ('WheelStand', 'FuseMachine', 'WavePortal', 'GearStall', 'StarGate') for i in range(4)) + (
    'T_Panel', 'T_Floor', 'T_Metal', 'T_Slime', 'T_GrassGround', 'T_Snow', 'T_Galaxy_Arms', 'T_SkyPlanet', 'T_SkyMoon', 'T_SlapPaw_C', 'T_StunTurret_C', 'T_Jar_Color', 'T_Jar_Mask', 'T_WaveFlow', 'T_Universe', 'T_Galaxy_Stars', 'T_AuraBolts', 'T_Grinbat_Paint')
def want(n): return n in WANT or n.endswith(('Meshy_Color', 'Meshy_Emissive')) or n.startswith('T_Screen_') or n.startswith('T_Hand') and n.endswith(('_C', '_E')) or n.startswith('T_Look') and n.endswith('_C')
for a in reg.get_assets_by_path(R, True):
    if str(a.asset_class_path.asset_name) != 'Texture2D' or not want(str(a.asset_name)): continue
    n = str(a.asset_name); used = [str(r) for r in reg.get_referencers(a.package_name, X.AssetRegistryDependencyOptions())]
    if not used: done.append(n + ' UNUSED'); continue
    t = a.get_asset(); t.modify(); t.set_editor_property('never_stream', ON); t.set_editor_property('lod_group', X.TextureGroup.TEXTUREGROUP_UI if ON else X.TextureGroup.TEXTUREGROUP_WORLD); t.set_editor_property('mip_gen_settings', X.TextureMipGenSettings.TMGS_SIMPLE_AVERAGE if ON else X.TextureMipGenSettings.TMGS_FROM_TEXTURE_GROUP)
    if n.endswith('Meshy_Emissive'): t.set_editor_property('max_texture_size', 1024)
    elif t.blueprint_get_size_x() > 2048 and n not in ('T_RebirthShop_C', 'T_Universe'): t.set_editor_property('max_texture_size', 2048)
    X.EditorAssetLibrary.save_loaded_asset(t, False); k = min(t.get_editor_property('max_texture_size') or 9999, t.blueprint_get_size_x()); mb += k * k * .5 * 1.333 / 1e6; done.append(n)
P(len(done), 'pictures, about', round(mb), 'MB always loaded if BC1; unused:', [d for d in done if 'UNUSED' in d])
