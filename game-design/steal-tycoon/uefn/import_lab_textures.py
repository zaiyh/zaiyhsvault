# The sharper 2048 lab textures (blender/lab_textures.py) over the old 1024 ones.
# (Streaming distance can't be raised: Fortnite validation refuses StreamingDistanceMultiplier.) Run via MCP python; safe to run again.
X = unreal; EAL = X.EditorAssetLibrary; at = X.AssetToolsHelpers.get_asset_tools(); R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
SRC = 'C:/Users/isaia/AppData/Local/Temp/claude/s/162848382622/scratchpad/labtex/'; out = []
for n in ('Panel', 'Metal', 'Floor', 'Slime'):
    for s in ('', '_N'):
        t = X.AssetImportTask(); t.filename = f'{SRC}T_{n}{s}.png'; t.destination_path = R + '/Map/Textures'; t.destination_name = f'T_{n}{s}'; t.automated = True; t.replace_existing = True; t.save = False
        assert EAL.does_asset_exist(f'{R}/Map/Textures/T_{n}{s}'), n; at.import_asset_tasks([t]); x = X.load_asset(f'{R}/Map/Textures/T_{n}{s}')
        if s:
            x.set_editor_property('compression_settings', X.TextureCompressionSettings.TC_NORMALMAP); x.set_editor_property('srgb', False); x.set_editor_property('lod_group', X.TextureGroup.TEXTUREGROUP_WORLD_NORMAL_MAP); x.set_editor_property('flip_green_channel', False)
        x.set_editor_property('max_texture_size', 1024 if s and n in ('Metal', 'Slime') else 0); EAL.save_loaded_asset(x, False); out.append((n + s, x.blueprint_get_size_x()))
P(out)
