# One siren per lab (2026-12-21): 8 copies of ML2_AudioAlarm (same options + Alarm_Steal sound) as ML2_AudioAlarm0-7,
# wired to the game device's StealAlarms list. Verse teleports each to its lab's sign before playing. Idempotent.
import json
X = unreal
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
S = X.get_editor_subsystem(X.EditorActorSubsystem)
acts = S.get_all_level_actors()
for a in acts:
    if a.get_actor_label().startswith('ML2_AudioAlarm') and a.get_actor_label() != 'ML2_AudioAlarm': S.destroy_actor(a)
src = [a for a in S.get_all_level_actors() if a.get_actor_label() == 'ML2_AudioAlarm'][0]
refs = []
for i in range(8):
    d = S.duplicate_actor(src, None, X.Vector(0, 120 * (i + 1), 0))
    d.set_actor_label(f'ML2_AudioAlarm{i}')
    refs.append(d.get_path_name())
dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
g = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))
sp = g['Script']['refPath']
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, values=json.dumps({'StealAlarms': []}), bOverrideUnchangedValues=True)
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp},
                values=json.dumps({'StealAlarms': [{'refPath': r} for r in refs]}), bOverrideUnchangedValues=True)
chk = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['StealAlarms']))
n = len(chk['StealAlarms']) if isinstance(chk, dict) else chk
snd = [str(a.get_editor_property('audio').get_name()) for a in S.get_all_level_actors() if a.get_actor_label().startswith('ML2_AudioAlarm')]
P('wired', n, 'sirens', len(snd), set(snd))
