# The editor always shows the strongest sky device, so pictures show TOXIC STORM (ML2_EventSky1), not the normal sky.
# SHOW = -1: normal sky; 0-5: that event's sky; 'game': the real priorities again (ALWAYS run this before saving).
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {a.get_actor_label(): a for a in S.get_all_level_actors() if 'Sky' in a.get_actor_label()}; out = {}
for i in range(6):
    d = {'refPath': A[f'ML2_EventSky{i}'].get_path_name()}; o = {q['displayName']: q for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}['Priority']
    v = '5000' if SHOW == 'game' or i == SHOW else '1'
    if str(o['currentValue']) != v: await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=v)
    out[i] = {q['displayName']: q['currentValue'] for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}['Priority']
P('showing', SHOW, out)
