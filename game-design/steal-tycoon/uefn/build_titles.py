# Monster titles (zaiyh 2026-12-22): Steal the Brainrot stacks a character's text as name / rank word in its own colour / money. Ours is the same: the tag
# leaves its second line empty and one of these billboards fills it. A billboard's colour can't be changed in Verse, so each title has its own small pool.
# Also adds belt slots 10-12 (ring, button, tag): 10 slots were fewer than the belt + Star Side need. PART: 'place' | 'wire'. Safe to run again.
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r; D = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
PART = globals().get('PART', 'place'); A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
TITLES = [('Destroyer', 12, (1, .36, .03)), ('Demon', 8, (1, .03, .06)), ('Angel', 6, (.62, .92, 1)), ('Omnipotent', 4, (1, .80, .08))]; SIZE = '24'
async def opts(a, want):
    d = {'refPath': a.get_path_name()}; o = {q['displayName']: q for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}
    for k, v in want.items():
        val = {str(x['label']): x['value'] for x in (o[k]['allowedValues'] or [])}.get(str(v), str(v)); r = await call_tool(D + 'SetClassicDeviceOption', devicePath=d, optionName=o[k]['name'], value=val)
        if isinstance(r, str) and 'rror' in r: P(k, r[:100])
if PART == 'place':
    for l, a in A.items():
        if l.startswith('ML2_Title'): S.destroy_actor(a)
    n = 0
    for t, count, c in TITLES:
        for i in range(count):
            a = S.duplicate_actor(A['ML2_TagB0'], None, X.Vector(-3200, -1500 + 25 * n, 748)); a.set_actor_label(f'ML2_Title{t}{i}'); a.modify(); n += 1; await opts(a, {'Text Size': SIZE, 'Text Color': f'(R={c[0]},G={c[1]},B={c[2]},A=1.0)'})
    for i in (10, 11, 12):
        for l in ('BeltJar', 'BeltBtn', 'TagB'):
            if f'ML2_{l}{i}' not in A: a = S.duplicate_actor(A[f'ML2_{l}9'], None, X.Vector(-100 * (i - 9), 0, 0)); a.set_actor_label(f'ML2_{l}{i}'); a.modify()
    B = {a.get_actor_label(): a for a in S.get_all_level_actors()}; P({l: [round(v) for v in B[l].get_actor_location().to_tuple()] for l in ('ML2_TitleDestroyer0', 'ML2_TitleOmnipotent3', 'ML2_BeltJar12', 'ML2_BeltBtn12', 'ML2_TagB12')}, sum(l.startswith('ML2_Title') for l in B))
if PART == 'wire':
    OBJ = 'EditorToolset.ObjectToolset.'; ref = lambda n: {'refPath': A[n].get_path_name()}
    dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
    new = {'TitleTags': [ref(f'ML2_Title{t}{i}') for t, n, _ in TITLES for i in range(n)], 'BeltJars': [ref(f'ML2_BeltJar{i}') for i in range(21)], 'BeltButtons': [ref(f'ML2_BeltBtn{i}') for i in range(21)], 'BeltTags': [ref(f'ML2_TagB{i}') for i in range(13)]}
    await setp({k: [] for k in new}); await setp(new); got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=list(new))); P({k: (len(v), all('ML2' in str(x) or 'refPath' in str(x) for x in v)) for k, v in got.items()})
