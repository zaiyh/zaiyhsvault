# 2026-12-22 zaiyh: "lighting looks kind of dull and dark" + "more design to the sky". Clear late-morning light on ML2_BaseSky:
# high near-white sun (the default hour gave a low yellow-green one), strong cool fill so shadows keep their colour, a deep
# blue-to-violet sky and real clouds. MODE 'old' puts back what was there. Golden-hour try + why it failed: sky_golden_hour.py.
import json
MODE = globals().get('MODE', 'new')
NEW = {'Sunlight Rotation Z': '90', 'Day Night Cycle Mode': 'FIXED TIME', 'Day Night Cycle Time': '10.5', 'Sunlight Intensity': '9.5', 'Sunlight Color': '(R=1.0,G=0.93,B=0.80,A=1.0)',
       'Skylight Intensity': '1.8', 'Skylight Color': '(R=0.90,G=0.92,B=1.0,A=1.0)', 'Override Sky': 'True', 'Sky Gradient Blend': '1.0',
       'Sky Gradient Low Color': '(R=0.30,G=0.70,B=1.0,A=1.0)', 'Sky Gradient Mid Color': '(R=0.05,G=0.22,B=0.90,A=1.0)', 'Sky Gradient High Color': '(R=0.07,G=0.05,B=0.42,A=1.0)',
       'Sun Color': '(R=1.0,G=0.95,B=0.85,A=1.0)', 'Star Brightness': '0.0', 'Override Clouds': 'True', 'Cloud Coverage': '0.38', 'Cloud Opacity': '1.0', 'Cloud Lighting Brightness': '5.0',
       'Cloud Light Color': '(R=1.0,G=0.98,B=1.0,A=1.0)', 'Cloud Shadow Color': '(R=0.42,G=0.44,B=0.85,A=1.0)', 'Cloud Speed': '1.0',
       'Fog Density': '0.004', 'Fog Max Opacity': '0.10', 'Fog Color': '(R=0.35,G=0.50,B=0.90,A=1.0)', 'Fog Directional Inscattering Color': '(R=0.6,G=0.6,B=0.7,A=1.0)'}
OLD = {'Sunlight Rotation Z': '0', 'Day Night Cycle Mode': 'DEFAULT', 'Sunlight Intensity': '6.5', 'Sunlight Color': '(R=1.0,G=1.0,B=1.0,A=0.0)', 'Skylight Intensity': '0.8', 'Skylight Color': '(R=1.0,G=1.0,B=1.0,A=1.0)',
       'Override Sky': 'False', 'Override Clouds': 'False', 'Fog Max Opacity': '0.12', 'Fog Color': '(R=0.351686,G=0.432443,B=0.656250,A=1.0)', 'Fog Directional Inscattering Color': '(R=0.666667,G=0.481005,B=0.302083,A=1.0)'}
NEW.update(globals().get('TRY', {}))
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
a = [a for a in S.get_all_level_actors() if a.get_actor_label() == 'ML2_BaseSky'][0]; d = {'refPath': a.get_path_name()}; bad = []
for k, v in (NEW if MODE == 'new' else OLD).items():
    o = {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}[k]
    val = {str(x['label']).lower(): x['value'] for x in (o['allowedValues'] or [])}.get({'True': 'on', 'False': 'off'}.get(v, v).lower(), v)
    try: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=val)
    except Exception as e: bad.append((k, str(e)[:80]))
P(MODE, 'problems', bad)
