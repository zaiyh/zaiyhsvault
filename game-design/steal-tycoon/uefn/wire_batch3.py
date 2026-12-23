# Batch 3 (9 monsters, 2026-12-22): places their cry speakers (copies of an existing one) and appends them to the game
# device's lists, monsters 38-48 (Valerie = 47, Yetling = 48). Safe to run again. Run via MCP python.
import json
X = unreal; AUD = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Audio/'; J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
NEW9 = ['Chompvine', 'Shockfin', 'Scalpede', 'Vialwidow', 'Shardhulk', 'Dreadlure', 'Plaguebeak', 'Rustreaper', 'Cryotitan', 'Valerie', 'Yetling', 'Gutterling', 'Crickneck', 'Lockergeist', 'Gravelynx', 'Hollowsuit', 'Blinkless']
MUTS = ['Radiant', 'Toxic', 'Frozen', 'Molten', 'Shadow', 'Ghost', 'Cosmic', 'Glitch', 'Prism', 'Candy', 'Crystal', 'Crimson']
PM = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Props/Monsters/'
S = X.get_editor_subsystem(X.EditorActorSubsystem)
by = {}
for a in S.get_all_level_actors(): by[a.get_actor_label()] = a
cries = []; ot = 'EditorToolset.ObjectToolset.'; src = by['ML2_AudioCryVoltjaw']
for i, n in enumerate(NEW9):   # a copy of a working cry speaker, so every setting is the same; only the sound changes
    name = f'ML2_AudioCry{n}'
    if name in by: S.destroy_actor(by[name])
    c = S.duplicate_actor(src); c.set_actor_label(name); c.modify(); c.set_folder_path(src.get_folder_path())
    c.set_actor_location(X.Vector(-3600, -1200 - 150 * (38 + i), 352), False, True); c.set_editor_property('audio', X.load_asset(f'{AUD}Cry_{n}'))
    cries.append({'refPath': c.get_path_name()})
dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
sp = {'refPath': J(await call_tool(ot + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']}
A = lambda n, d='': {'refPath': f'{PM}{d}{n}.{n}_C'}
want = {'MonsterAssets': (1, [A(f'PB_Mon_{n}') for n in NEW9]), 'WalkAssets': (1, [A(f'PB_Mon_{n}_Walk') for n in NEW9]),
        'VariantAssets': (12, [A(f'PB_Mon_{n}_{m}', 'Variants/') for n in NEW9 for m in MUTS]),
        'VariantWalkAssets': (12, [A(f'PB_Mon_{n}_Walk_{m}', 'Variants/') for n in NEW9 for m in MUTS]), 'MonsterCries': (1, cries)}
now = J(await call_tool(ot + 'GetProperties', instance=sp, properties=list(want)))
for k, (per, add) in want.items():
    full = now[k][:38 * per] + add; assert len(now[k]) >= 38 * per, k
    if k != 'MonsterCries':
        miss = [x['refPath'] for x in add if not X.EditorAssetLibrary.does_asset_exist(x['refPath'].split('.')[0])]; assert not miss, miss[:3]
    # a list that changes length must be emptied first
    for v in ([], full): await call_tool(ot + 'SetProperties', instance=sp, values=json.dumps({k: v}), bOverrideUnchangedValues=True)
now = J(await call_tool(ot + 'GetProperties', instance=sp, properties=list(want))); lab = {a.get_path_name(): a.get_actor_label() for a in S.get_all_level_actors()}
short = lambda x: lab.get(x['refPath'], x['refPath'].split('.')[-1]).removesuffix('_C').replace('PB_Mon_', '').replace('ML2_AudioCry', '')
P('AFTER', {k: (len(v), sum(1 for x in v if not x or not x.get('refPath') or x['refPath'] == 'None')) for k, v in now.items()})
P('NAMES', [short(x) for x in now['MonsterAssets']] == [short(x) for x in now['MonsterCries']], [short(x) for x in now['WalkAssets']] == [short(x) + '_Walk' for x in now['MonsterAssets']],
  all(short(x) == f"{short(now['MonsterAssets'][i // 12])}_{MUTS[i % 12]}" for i, x in enumerate(now['VariantAssets'])), all(short(x) == f"{short(now['MonsterAssets'][i // 12])}_Walk_{MUTS[i % 12]}" for i, x in enumerate(now['VariantWalkAssets'])))
P([short(x) for x in now['MonsterAssets']][36:])
