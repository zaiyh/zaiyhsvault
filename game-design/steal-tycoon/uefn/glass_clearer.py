# Glass lab (2026-12-21): see-through glass. M_LabGlassClear was opacity 0.18 with a bright blue base, which read milky
# from outside in daylight (sky reflection). Darker tint, lower opacity, a little rougher so the sky glare softens.
X = unreal; ML = X.MaterialEditingLibrary
m = X.load_asset('/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map/Materials/M_LabGlassClear')
VAL = {X.MaterialProperty.MP_BASE_COLOR: X.LinearColor(0.18, 0.32, 0.40, 1), X.MaterialProperty.MP_OPACITY: 0.10,
       X.MaterialProperty.MP_ROUGHNESS: 0.18}
for p, v in VAL.items():
    e = ML.get_material_property_input_node(m, p)
    e.set_editor_property('constant' if isinstance(e, X.MaterialExpressionConstant3Vector) else 'r', v)
ML.recompile_material(m); X.EditorAssetLibrary.save_loaded_asset(m, False)
P('glass', {str(p).split('.')[-1]: str(v)[:40] for p, v in VAL.items()})
