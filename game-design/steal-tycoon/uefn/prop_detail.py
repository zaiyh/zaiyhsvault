# Detail split for the 14 big Meshy props (2026-12-22). Performance mode has no Nanite: those players (zaiyh too) see the FALLBACK mesh, so give the
# triangles to the fallback and keep the Nanite copy small. (Nanite share of the 200k source, fallback share of that.) Props placed dozens of times stay low.
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/'
JOBS = {'StarGate': .4, 'GearStall': .6, 'LabStoreStall': .6, 'SlimeFountain': .5, 'FuseMachine': .5, 'WavePortal': .4, 'WheelStand': .3,
        'RebirthShop': .4, 'MutantTree': .45, 'MutantPlanter': .44, 'SpecTank': .2, 'LabLamp': .2, 'LabBench': .16, 'Kiosk': .16}
sub = X.get_editor_subsystem(X.StaticMeshEditorSubsystem); save = lambda a: X.EditorAssetLibrary.save_loaded_asset(a, False)
for k, fb in JOBS.items():
    m = X.load_asset(R + 'SM_' + k); m.modify(); ns = sub.get_nanite_settings(m)
    ns.set_editor_property('keep_percent_triangles', .25); ns.set_editor_property('fallback_target', X.NaniteFallbackTarget.PERCENT_TRIANGLES)
    ns.set_editor_property('fallback_percent_triangles', fb); sub.set_nanite_settings(m, ns, apply_changes=True)
    t = X.load_asset(R + 'T_%s_N' % k); t.modify(); t.set_editor_property('max_texture_size', 1024)
    P(k, 'nanite', m.get_num_nanite_triangles(), 'fallback', [m.get_num_triangles(i) for i in range(m.get_num_lods())], save(m), save(t))
