# Rarity ladder (look plan 7): Common has no aura, low tiers are faint, top tiers full. Extraordinary moves from gold (same as
# Legendary) to orange. MODE='old' puts the earlier values back. Run via MCP python.
MODE = 'new'
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Materials/MI_Aura_'
NEW = {'Common': 0.0, 'Uncommon': 0.3, 'Rare': 0.45, 'Epic': 0.7}      # Opacity; every other tier stays 1.0
for n in ('Common', 'Uncommon', 'Rare', 'Epic', 'Extraordinary'):
    m = X.load_asset(R + n); m.modify()
    ML.set_material_instance_scalar_parameter_value(m, 'Opacity', NEW.get(n, 1.0) if MODE == 'new' else 1.0)
    if n == 'Extraordinary':
        ML.set_material_instance_vector_parameter_value(m, 'Color', X.LinearColor(1.0, 0.2 if MODE == 'new' else 0.55, 0.0, 1.0))
    ML.update_material_instance(m); P(n, ML.get_material_instance_scalar_parameter_value(m, 'Opacity'), EAL.save_loaded_asset(m, False))
