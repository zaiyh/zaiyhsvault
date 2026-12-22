# Valerie's own blood-red aura (Secret, 2026-12-22): MI_Aura_Secret's movement in red, deeper and faster than Mythic's red. Run in UEFN python.
X = unreal; ML = X.MaterialEditingLibrary; EAL = X.EditorAssetLibrary; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Materials/MI_Aura_'
m = X.load_asset(R + 'Valerie') if EAL.does_asset_exist(R + 'Valerie') else EAL.duplicate_asset(R + 'Secret', R + 'Valerie')
m.modify(); ML.set_material_instance_vector_parameter_value(m, 'Color', X.LinearColor(0.85, 0.0, 0.02, 1.0))
for k, v in (('Glow', 2.2), ('Speed', 2.6), ('Bolts', 1.2)): ML.set_material_instance_scalar_parameter_value(m, k, v)
ML.update_material_instance(m); EAL.save_loaded_asset(m, False)
OUT = [round(v, 2) for v in ML.get_material_instance_vector_parameter_value(m, 'Color').to_tuple()], EAL.does_asset_exist(R + 'Valerie')
