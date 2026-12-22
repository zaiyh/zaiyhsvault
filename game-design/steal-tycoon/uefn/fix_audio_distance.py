# 2026-12-22: Audio Player distances are in METERS (default 4 and 32), not cm. The build scripts had written 800-5000, so every cry, siren and slap
# played at full volume across the whole map. Safe to run again: only touches values over 100.
X = unreal; n = 0
for a in X.get_editor_subsystem(X.EditorActorSubsystem).get_all_level_actors():
    if 'Device_CRD_AudioPlayer' not in a.get_path_name(): continue
    near, far = a.get_editor_property('attenuation_min_distance'), a.get_editor_property('attenuation_falloff_distance')
    if near > 100:
        a.modify(); a.set_editor_property('attenuation_min_distance', near / 100); a.set_editor_property('attenuation_falloff_distance', far / 100); n += 1
P('fixed', n)
