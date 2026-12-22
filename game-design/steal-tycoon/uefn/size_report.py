# Real download size of every file in the LAST UPLOAD (not the project on disk). Run twice: the first run only asks Epic for the numbers.
X = unreal
if not hasattr(X, '_pss'): X._pss = X.get_editor_subsystem(X.ValkyrieProjectSize).fetch_project_size_stats(False); P('asked, run again in a few seconds')
else:
    m = [x for x in X._pss.get_editor_property('value').get_editor_property('module_sizes') if x.get_editor_property('is_owned_by_root_project')][0]
    d = m.get_editor_property('cooked_size').get_editor_property('per_package_sizes_bytes')
    s = sorted(((d[k].get_editor_property('download_size') / 1048576, str(k).split('/', 2)[2]) for k in d.keys()), reverse=True); del X._pss
    P('total MB', round(sum(a for a, _ in s), 1), 'files', len(s)); P([(round(a, 2), n) for a, n in s[:60]])
