# 2026-12-22: upstairs doors + 16 lock pads into the game device, Star Side speed, trap buttons out; the 48 monster cries
# re-imported loud (sfx: scratch cries/, made by sfx/even_cries.py) and played only in the buyer's ears.
import json, glob, os
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); EAL = X.EditorAssetLibrary
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
OBJ = 'EditorToolset.ObjectToolset.'; DEV = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
ref = lambda n: {'refPath': A[n].get_path_name()}
async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
new = {'Doors2': [ref(f'ML2_L{L}_Door2') for L in range(8)],
       'LockPads': [ref(f'ML2_L{L}_LockPad') for L in range(8)] + [ref(f'ML2_L{L}_LockPadUp') for L in range(8)], 'TrapButtons': []}
await setp({k: [] for k in new}); await setp({**new, 'StarEvery': 10.0})
for L in range(8):
    if f'ML2_L{L}_TrapBtn' in A: S.destroy_actor(A.pop(f'ML2_L{L}_TrapBtn'))
got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=['Doors2', 'LockPads', 'TrapButtons', 'StarEvery', 'SpawnEvery', 'BeltButtons']))
P({k: (len(v) if isinstance(v, list) else v) for k, v in got.items()})
W = 'C:/Users/isaia/AppData/Local/Temp/claude/s/162848382622/scratchpad/cries/'
cries = [a for n, a in A.items() if n.startswith('ML2_AudioCry')]
D = None; nm = None; tasks = []
for a in cries:
    ol = J(await call_tool(DEV + 'ListClassicDeviceOptions', devicePath={'refPath': a.get_path_name()}))
    o = {q['displayName']: q for q in ol}; D = str(o['Audio']['currentValue']).rsplit('/', 1)[0]
    for k, v in (('Can be Heard By', 'INSTIGATOR ONLY'), ('Enable Volume Attenuation', 'False'), ('Enable Spatialization', 'False')):
        val = {str(x['label']).lower(): x['value'] for x in (o[k]['allowedValues'] or [])}.get({'False': 'off'}.get(v, v.lower()), v)
        await call_tool(DEV + 'SetClassicDeviceOption', devicePath={'refPath': a.get_path_name()}, optionName=o[k]['name'], value=val)
for f in glob.glob(W + 'Cry_*.wav'):
    t = X.AssetImportTask(); t.filename = f; t.destination_path = D; t.destination_name = os.path.basename(f)[:-4]; t.automated = True; t.save = True; t.replace_existing = True; tasks.append(t)
X.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
o = {q['displayName']: q['currentValue'] for q in J(await call_tool(DEV + 'ListClassicDeviceOptions', devicePath={'refPath': A['ML2_AudioCryGloop'].get_path_name()}))}
P(len(cries), 'cries;', len(tasks), 'files into', D, '| Gloop:', {k: o[k] for k in ('Can be Heard By', 'Enable Volume Attenuation', 'Enable Spatialization', 'Volume')})
