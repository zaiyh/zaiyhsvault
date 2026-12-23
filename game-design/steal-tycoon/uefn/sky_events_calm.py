# Playtest 5 (zaiyh 2026-12-23): events changed the screen too much (Toxic "unbearable"); "keep the lab lighting correctly because the labs are a main spot".
# Every event and wave now has the normal day's own light (all settings copied from ML2_BaseSky); only the sun keeps a hint of the colour. The mood is the
# painted dome (event_sky_dome.py), the rain and the belt. DEEP FREEZE keeps its own winter sky instead of a dome.
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
SUN = {'EventSky0': (1, .86, .73), 'EventSky1': (.95, .95, .74), 'EventSky2': (1, .87, .70), 'EventSky3': (1, .90, .80), 'EventSky4': (.93, .93, .88), 'EventSky5': (1, .88, .84), 'EventSky6': (.95, .88, .90), 'EventSky7': (1, .93, .84),
       'WaveSky0': (.95, .95, .74), 'WaveSky1': (.93, .95, .90), 'WaveSky2': (.95, .86, .88)}
A = {str(a.get_actor_label()): a for a in S.get_all_level_actors()}; bad = []
async def read(l): return {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath={'refPath': A[l].get_path_name()}))}
base = await read('ML2_BaseSky'); LIGHT = [k for k in base if k.startswith(('Override', 'Enable S', 'Enable F', 'Sunlight', 'Skylight', 'Sky Gradient', 'Fog', 'Cloud', 'Day Night'))]
for k, sun in SUN.items():
    a = A['ML2_' + k]; a.modify(); d = {'refPath': a.get_path_name()}; winter = k == 'EventSky7'; want = {n: base[n]['currentValue'] for n in LIGHT if not (winter and n.startswith(('Sky Gradient', 'Cloud')))}
    want['Sunlight Color'] = f'(R={sun[0]},G={sun[1]},B={sun[2]},A=1.0)'
    for only in (True, False):   # switches first: they un-grey the rest
        now = await read('ML2_' + k)
        for n, v in want.items():
            if only != n.startswith(('Override', 'Day Night Cycle Mode')) or str(now[n]['currentValue']) == str(v): continue
            try: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=now[n]['name'], value=str(v))
            except Exception as e: bad.append((k, n, str(e)[:60]))
P('copied', len(LIGHT), 'settings; problems', bad)
