# UEFN takes a mostly light-blue colour picture for a bump map on import and drops its blue (the Frozen hand came out green).
# Finds every texture stored as a bump map whose name doesn't say so and puts it back to colour. Run after importing blue pictures.
import re
X = unreal; EAL = X.EditorAssetLibrary; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5'; n = 0; bad = []
for d in X.AssetRegistryHelpers.get_asset_registry().get_assets_by_path(R, recursive=True):
    if str(d.asset_class_path.asset_name) != 'Texture2D': continue
    t = d.get_asset(); n += 1
    if t.compression_settings == X.TextureCompressionSettings.TC_NORMALMAP and not re.search(r'(_n\d?|_normal|_nrm)$', str(d.asset_name).lower()): bad.append(t)
for t in bad:
    t.modify(); t.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_DEFAULT); t.set_editor_property('srgb', True); t.set_editor_property('lod_group', X.TextureGroup.TEXTUREGROUP_WORLD); t.set_editor_property('flip_green_channel', False); EAL.save_loaded_asset(t, False)
P('textures', n, 'fixed', [t.get_name() for t in bad])
