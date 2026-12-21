# Look plan 6: warm light where the monsters stand. The stand rings (SM_SpecimenPlinth, Glow slot) and the ceiling lamps go warm
# white so the room stops being lit green (many monsters are green). Material/mesh level only, no actor edits. MODE='old' undoes it.
MODE = 'new'
X = unreal; EAL = X.EditorAssetLibrary; ML = X.MaterialEditingLibrary; D = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Map'
w = X.load_asset(f'{D}/MI_Stand_Warm') or EAL.duplicate_asset(f'{D}/MI_Lab_Glow', f'{D}/MI_Stand_Warm')
ML.set_material_instance_vector_parameter_value(w, 'Color', X.LinearColor(1.0, 0.62, 0.28, 1.0)); ML.set_material_instance_scalar_parameter_value(w, 'Emit', 1.4)
ML.update_material_instance(w); EAL.save_loaded_asset(w)
l = X.load_asset(f'{D}/MI_Lab_Lamp'); ML.set_material_instance_scalar_parameter_value(l, 'Emit', 2.6 if MODE == 'new' else 0.9)
ML.update_material_instance(l); EAL.save_loaded_asset(l)
s = X.load_asset(f'{D}/SM_SpecimenPlinth'); mats = s.static_materials
for k, q in enumerate(mats):
    if str(q.material_slot_name).startswith('Glow'): q.material_interface = w if MODE == 'new' else X.load_asset(f'{D}/MI_Lab_Glow'); mats[k] = q
s.modify(); s.static_materials = mats; EAL.save_loaded_asset(s, False); P([(str(q.material_slot_name), q.material_interface.get_name()) for q in mats])
P([(str(q.parameter_info.name), str(q.parameter_value)[-70:]) for q in w.vector_parameter_values], [(str(q.parameter_info.name), round(q.parameter_value, 2)) for q in w.scalar_parameter_values][:2])
for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors():     # the viewport keeps the old material until the component refreshes
    try: L = a.get_actor_label()
    except Exception: continue
    if '_Plinth' in L: a.set_is_temporarily_hidden_in_editor(True); a.set_is_temporarily_hidden_in_editor(False)
