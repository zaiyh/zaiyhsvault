# Editor pictures (SceneCapture) get small, blurry copies of streamed textures, so a model looks worse in them than it is (found 2026-12-21).
# DANGER: while this is on zaiyh can NOT launch (the launch saves it into the project and validation fails, 2026-12-23): on, photos, off in ONE command.
# FULL = True before taking close-up pictures, then run again with FULL = False. Changes nothing on disk: never save while it is True
# (all 38 monsters always loaded at full size would cost phones too much memory). Put `FULL = True` or `FULL = False` in front.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; n = 0; big = 0
for d in X.AssetRegistryHelpers.get_asset_registry().get_assets_by_path(R, True):
    if str(d.asset_class_path.asset_name) != 'Texture2D' or str(d.asset_name).startswith('T_Book_'): continue
    t = d.get_asset()
    if t.never_stream != FULL: t.set_editor_property('never_stream', FULL); n += 1
    big += t.never_stream
P('changed', n, '| textures always loaded now:', big)
