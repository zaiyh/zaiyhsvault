# Thief highlight (look plan 7): SM_ThiefBeam = a copy of SM_Aura with its own red MI_Aura_Thief. Verse (thief_glow.verse) puts it above
# a thief who is carrying a monster. Run via MCP python; safe to run again.
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
mi = X.load_asset(f'{R}/Materials/MI_Aura_Thief') if EAL.does_asset_exist(f'{R}/Materials/MI_Aura_Thief') else EAL.duplicate_asset(f'{R}/Materials/MI_Aura_Mythic', f'{R}/Materials/MI_Aura_Thief')
mi.modify()
ML.set_material_instance_vector_parameter_value(mi, 'Color', X.LinearColor(1.0, 0.0, 0.01, 1.0))
for k, v in (('Glow', 2.6), ('Speed', 2.0), ('Bolts', 0.0), ('Opacity', 1.0)): ML.set_material_instance_scalar_parameter_value(mi, k, v)
ML.update_material_instance(mi); EAL.save_loaded_asset(mi, False)
m = X.load_asset(f'{R}/Props/SM_ThiefBeam') if EAL.does_asset_exist(f'{R}/Props/SM_ThiefBeam') else EAL.duplicate_asset(f'{R}/Props/SM_Aura', f'{R}/Props/SM_ThiefBeam')
m.modify(); m.set_material(0, mi); EAL.save_loaded_asset(m, False)
b = m.get_bounding_box(); P('beam', m.get_material(0).get_name(), 'size cm', [round(b.max.x - b.min.x), round(b.max.y - b.min.y), round(b.min.z), round(b.max.z)], 'slots', len(m.static_materials))
