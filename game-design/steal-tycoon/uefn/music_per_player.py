# Playtest 5 (zaiyh 2026-12-23: "no music"): Verse starts / stops the music per player, which Epic only allows on a device that is "Heard by Instigator".
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
a = [q for q in S.get_all_level_actors() if str(q.get_actor_label()) == 'ML2_AudioMusic'][0]; a.modify(); d = {'refPath': a.get_path_name()}
WANT = [('Can be Heard By', 'EVERYONE'), ('Auto Play - Create', 'OFF'), ('Auto Play - Gameplay', 'OFF'), ('Play on Hit', 'OFF'), ('Can be Heard By', 'INSTIGATOR ONLY')]   # auto-play greys out on Instigator Only, so that comes last
for n, w in WANT:
    q = {x['displayName']: x for x in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}[n]
    await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=q['name'], value=str([x['value'] for x in q['allowedValues'] if x['label'] == w][0]))
for q in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d)):
    if q['displayName'] in [n for n, w in WANT] or q['displayName'] in ('Volume', 'Loop Audio', 'Play Location'): P(q['displayName'], q.get('currentLabel') or q['currentValue'])
