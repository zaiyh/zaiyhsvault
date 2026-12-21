# 2026-12-21 LOOK-PLAN step 1: warm late-afternoon light on ML2_BaseSky (Day Sequence Modifier device).
# Warm low sun + cool sky light (warm key / cool shadows), a rich gradient sky, light warm fog for depth (kept under the
# 2026-12-21 "washed white" limit: max opacity <= 0.2). MODE='old' puts back the values this replaced.
import json
MODE = 'old'   # 2026-12-21 playtest: whole view washed yellow, monsters unreadable -> reverted
NEW = {'Day Night Cycle Mode': 'FIXED TIME', 'Day Night Cycle Time': '17.25',
       'Sunlight Intensity': '7.5', 'Sunlight Color': '(R=1.0,G=0.80,B=0.58,A=1.0)',
       'Skylight Intensity': '1.0', 'Skylight Color': '(R=0.72,G=0.84,B=1.0,A=1.0)',
       'Override Sky': 'True', 'Sky Gradient Blend': '0.6',
       'Sky Gradient Low Color': '(R=1.0,G=0.62,B=0.38,A=1.0)',
       'Sky Gradient Mid Color': '(R=0.42,G=0.36,B=0.78,A=1.0)',
       'Sky Gradient High Color': '(R=0.05,G=0.07,B=0.28,A=1.0)',
       'Sun Color': '(R=1.0,G=0.78,B=0.52,A=1.0)',
       'Fog Density': '0.012', 'Fog Max Opacity': '0.2', 'Fog Height Falloff': '0.35',
       'Fog Color': '(R=0.42,G=0.40,B=0.62,A=1.0)',
       'Fog Directional Inscattering Color': '(R=1.0,G=0.62,B=0.32,A=1.0)'}
OLD = {'Day Night Cycle Time': '15.5', 'Day Night Cycle Mode': 'DEFAULT',   # time first: it greys out under DEFAULT
       'Sunlight Intensity': '6.5', 'Sunlight Color': '(R=1.0,G=1.0,B=1.0,A=0.0)',
       'Skylight Intensity': '0.8', 'Skylight Color': '(R=1.0,G=1.0,B=1.0,A=1.0)',
       'Override Sky': 'False', 'Sky Gradient Blend': '0.0',
       'Sky Gradient Low Color': '(R=0.408013,G=0.718517,B=0.880208,A=1.0)',
       'Sky Gradient Mid Color': '(R=0.067914,G=0.337830,B=0.947917,A=1.0)',
       'Sky Gradient High Color': '(R=0.003732,G=0.039256,B=0.140625,A=1.0)',
       'Sun Color': '(R=0.906250,G=0.924099,B=1.0,A=1.0)',
       'Fog Density': '0.004', 'Fog Max Opacity': '0.12', 'Fog Height Falloff': '0.5',
       'Fog Color': '(R=0.351686,G=0.432443,B=0.656250,A=1.0)',
       'Fog Directional Inscattering Color': '(R=0.666667,G=0.481005,B=0.302083,A=1.0)'}
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem)
def J(r): return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
async def setopts(a, want):
    ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': a.get_path_name()}))
    meta = {o['displayName']: (o['name'], {str(v['label']).lower(): v['value'] for v in (o['allowedValues'] or [])}, o['currentValue']) for o in ol}
    out = []
    for k, v in want.items():
        nm, vals, cur = meta[k]
        val = vals.get(str(v).lower(), v)
        try: r = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': a.get_path_name()}, optionName=nm, value=val)
        except Exception as e: r = 'error (inactive?) ' + str(e)[:60]   # e.g. the time is greyed out under DEFAULT mode
        out.append((k, 'ERR ' + str(r)[:80]) if isinstance(r, str) and 'rror' in r else None)
    return [o for o in out if o]
for a in S.get_all_level_actors():
    try: l = a.get_actor_label()
    except Exception: continue
    if l == 'ML2_BaseSky':
        P(l, MODE, await setopts(a, NEW if MODE == 'new' else OLD))
