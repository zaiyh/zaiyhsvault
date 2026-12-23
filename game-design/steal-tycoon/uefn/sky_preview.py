# The editor always shows the strongest sky device, so pictures show TOXIC STORM (ML2_EventSky1), not the normal sky.
# SHOW = -1: normal sky; 0-6: that event's sky; 'w0'-'w2': the Toxic / Frozen / Shadow wave's sky; 'game': the real priorities again (ALWAYS run this before saving).
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {a.get_actor_label(): a for a in S.get_all_level_actors() if 'Sky' in a.get_actor_label()}; out = {}
for i, l in [(i, f'ML2_EventSky{i}') for i in range(7)] + [(f'w{i}', f'ML2_WaveSky{i}') for i in range(3)]:
    d = {'refPath': A[l].get_path_name()}; o = {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}['Priority']
    v = ('5000' if isinstance(i, int) else '4000') if SHOW == 'game' or i == SHOW else '1'
    if str(o['currentValue']) != v: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=v)
    out[i] = {q['displayName']: q['currentValue'] for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}['Priority']
P('showing', SHOW, out)
