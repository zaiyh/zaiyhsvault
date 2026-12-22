# Makes the MUSIC / SFX switches work (2026-12-21): every ML2_Audio* device is heard by non-registered players only, and the
# game device's MusicPlayer points at the ML2_AudioMusic that is in the level. Run via MCP python; safe to repeat.
import json
X = unreal
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
S = X.get_editor_subsystem(X.EditorActorSubsystem); acts = S.get_all_level_actors()
def lab(a):
    try: return a.get_actor_label()
    except Exception: return ''
A = {lab(a): a for a in acts if lab(a).startswith('ML2_Audio')}
for a in A.values():
    a.modify()
    await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': a.get_path_name()},
                    optionName='Can Be Heard By', value='Non-Registered Players Only')
dev = [a for a in acts if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
dev.modify()
sp = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp},
                values=json.dumps({'MusicPlayer': {'refPath': A['ML2_AudioMusic'].get_path_name()}}), bOverrideUnchangedValues=True)
m = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['MusicPlayer']))['MusicPlayer']['refPath']
P(len(A), 'devices', {str(a.get_editor_property('can_be_heard_by')) for a in A.values()}, 'music link ok:', m == A['ML2_AudioMusic'].get_path_name())
