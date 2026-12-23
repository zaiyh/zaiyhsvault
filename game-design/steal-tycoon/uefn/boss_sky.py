# Event sky 6 = the boss fight's light (the dome covers the sky itself): violet sun from the side, strong lavender fill so faces and signs
# stay readable, almost no fog so the stars stay crisp. A copy of the Blood Moon sky device. Safe to run again.
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
col = lambda *c: f'(R={c[0]},G={c[1]},B={c[2]},A=1.0)'
A = {a.get_actor_label(): a for a in S.get_all_level_actors() if 'EventSky' in a.get_actor_label()}
a = A.get('ML2_EventSky6') or S.duplicate_actor(A['ML2_EventSky0']); a.modify(); a.set_actor_label('ML2_EventSky6'); d = {'refPath': a.get_path_name()}; bad = []
want = {'Day Night Cycle Mode': 'FIXED TIME', 'Day Night Cycle Time': '16.0', 'Override Sunlight': 'on', 'Sunlight Intensity': 7.5, 'Sunlight Color': col(.72, .62, 1), 'Override Skylight': 'on', 'Skylight Intensity': 4.2,
        'Skylight Color': col(.66, .60, 1), 'Override Sky': 'on', 'Sky Gradient Blend': 1.0, 'Sky Gradient Low Color': col(.10, .03, .25), 'Sky Gradient Mid Color': col(.04, .02, .14), 'Sky Gradient High Color': col(.01, .005, .05),
        'Fog Color': col(.10, .04, .22), 'Fog Density': .001, 'Fog Max Opacity': .03, 'Star Brightness': 0, 'Moon Size': 0, 'Override Clouds': 'on', 'Cloud Coverage': 0}
for only in ({k for k in want if 'Mode' in k or 'Override' in k}, None):
    ol = {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}
    for k, v in want.items():
        if only and k not in only: continue
        o = ol[k]; val = {str(x['label']).lower(): x['value'] for x in (o['allowedValues'] or [])}.get(str(v).lower(), str(v))
        try: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=val)
        except Exception as e: bad.append((k, str(e)[:70]))
P('sky 6', a.get_actor_location(), 'problems', bad)
