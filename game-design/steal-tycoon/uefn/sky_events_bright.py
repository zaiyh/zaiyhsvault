# 2026-12-22 zaiyh: the game looked "dull and dark". Five of the six event skies were set to 22:30, and events are on most of the
# time in the test schedule. Now each event is a bright, strongly coloured sky: its own sun colour and lots of fill light.
# Fill raised and paler the same night: a pure red fill on green grass is black (3-6% of the picture was pure black, 0.6% on the normal sky).
# Clouds stay almost off: a thick layer turned every coloured sky grey (seen 2026-12-22).
import json
EV = {  # hour, sun strength + colour, fill strength + colour, sky low / mid / high, fog colour, stars, moon size, cloud light + shadow, cloud cover
  0: ('17.2', 10.2, (1, .42, .34), 5.5, (1, .68, .64), (1, .20, .04), (.72, .03, 0), (.24, 0, 0), (.7, .08, .08), 1.5, .9, (1, .35, .30), (.45, .02, .08), .04),    # BLOOD MOON
  1: ('16.5', 10.9, (.80, 1, .45), 3.0, (.62, 1, .55), (.62, 1, .12), (.12, .55, .10), (.02, .20, .10), (.25, .75, .15), 0, .1, (.75, 1, .45), (.10, .40, .12), .04),  # TOXIC STORM
  2: ('17.4', 10.9, (1, .55, .22), 5.0, (1, .74, .60), (1, .38, .04), (.50, .05, .02), (.14, 0, .06), (.7, .18, .03), 0, .5, (1, .55, .20), (.40, .05, .02), .04),   # DEMON NIGHT
  3: ('17.4', 10.2, (1, .72, .55), 4.8, (.80, .80, 1), (1, .42, .16), (.20, .10, .62), (.03, .02, .22), (.35, .20, .50), 4, .5, (1, .62, .45), (.22, .12, .55), .04), # METEOR SHOWER
  4: ('16.0', 9.4, (.72, .86, 1), 4.0, (.68, .82, 1), (.35, .62, 1), (.10, .20, .55), (.04, .05, .24), (.25, .38, .70), 0, .1, (.70, .85, 1), (.12, .18, .42), .04), # LAB LIGHTNING
  5: ('17.0', 10.9, (1, .60, .95), 4.8, (.92, .84, 1), (.62, 1, .20), (.82, .06, .62), (.25, 0, .40), (.55, .20, .55), 2, .5, (1, .60, .92), (.45, .06, .50), .04)}  # LAB MELTDOWN
col = lambda c: f'(R={c[0]},G={c[1]},B={c[2]},A=1.0)'
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {a.get_actor_label(): a for a in S.get_all_level_actors() if 'EventSky' in a.get_actor_label()}; bad = []
for i, (hr, sun, sc, fill, fc, lo, mi, hi, fog, stars, moon, cl, cs, cov) in EV.items():
    want = {'Day Night Cycle Mode': 'FIXED TIME', 'Day Night Cycle Time': hr, 'Override Sunlight': 'on', 'Sunlight Intensity': sun, 'Sunlight Color': col(sc), 'Override Skylight': 'on', 'Skylight Intensity': fill, 'Skylight Color': col(fc),
            'Override Sky': 'on', 'Sky Gradient Blend': 1.0, 'Sky Gradient Low Color': col(lo), 'Sky Gradient Mid Color': col(mi), 'Sky Gradient High Color': col(hi), 'Fog Color': col(fog), 'Fog Density': .006, 'Fog Max Opacity': .22,
            'Star Brightness': stars, 'Moon Size': moon, 'Override Clouds': 'on', 'Cloud Light Color': col(cl), 'Cloud Shadow Color': col(cs), 'Cloud Coverage': cov, 'Cloud Lighting Brightness': 1.5}
    d = {'refPath': A[f'ML2_EventSky{i}'].get_path_name()}
    for only in ({'Day Night Cycle Mode', 'Override Sunlight', 'Override Skylight', 'Override Sky', 'Override Clouds'}, None):      # switches first: they un-grey the rest
        ol = {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}
        for k, v in want.items():
            if only and k not in only: continue
            o = ol[k]; val = {str(x['label']).lower(): x['value'] for x in (o['allowedValues'] or [])}.get(str(v).lower(), str(v))
            try: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=val)
            except Exception as e: bad.append((i, k, str(e)[:60]))
P('problems', bad)
