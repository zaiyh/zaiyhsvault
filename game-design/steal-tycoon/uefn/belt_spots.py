# zaiyh 2026-12-23: "it needs to drop more" (star machine). The belt had 13 spots and the main belt alone fills 10, so the star machine starved.
# A spot = glow ring (ML2_BeltJar), buy button (ML2_BeltBtn) and name tag (ML2_TagB). Copies the last one up to N, wires the lists, sets the pace.
# N 21: 18 are used at one star monster per 5 s + one main per 3 s. BeltRoom() in Verse still shrinks it in a full server (100-prop limit). Safe to run again.
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; N = 21; OT = 'EditorToolset.ObjectToolset.'
by = {str(a.get_actor_label()): a for a in S.get_all_level_actors()}
for pre in ('ML2_BeltJar', 'ML2_BeltBtn', 'ML2_TagB'):
    for i in range(13, N):
        if f'{pre}{i}' in by: continue
        a = S.duplicate_actor(by[f'{pre}12'], None, X.Vector(-100.0 * (i - 12), 0, 0)); a.modify(); a.set_actor_label(f'{pre}{i}'); by[f'{pre}{i}'] = a
g = J(await call_tool(OT + 'GetProperties', instance={'refPath': by['ML2_MonsterLabGame'].get_path_name()}, properties=['Script'])); sc = {'refPath': g['Script']['refPath']}
new = {k: [{'refPath': by[f'{pre}{i}'].get_path_name()} for i in range(N)] for k, pre in (('BeltJars', 'ML2_BeltJar'), ('BeltButtons', 'ML2_BeltBtn'), ('BeltTags', 'ML2_TagB'))}
await call_tool(OT + 'SetProperties', instance=sc, values=json.dumps({k: [] for k in new}), bOverrideUnchangedValues=True)
await call_tool(OT + 'SetProperties', instance=sc, values=json.dumps(dict(new, StarEvery=5.0, JarChance=0.05)), bOverrideUnchangedValues=True)
r = J(await call_tool(OT + 'GetProperties', instance=sc, properties=list(new) + ['StarEvery', 'JarChance']))
P({k: (len(v), len({x['refPath'] for x in v})) if isinstance(v, list) else v for k, v in r.items()})
for pre in ('ML2_BeltBtn', 'ML2_TagB'):   # do the copies carry the same settings?
    o = [{q['displayName']: q['currentValue'] for q in J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': by[f'{pre}{i}'].get_path_name()}))} for i in (12, 13, N - 1)]
    P(pre, 'same settings', o[0] == o[1] == o[2], len(o[0]), [[round(v) for v in by[f'{pre}{i}'].get_actor_location().to_tuple()] for i in (12, N - 1)])
