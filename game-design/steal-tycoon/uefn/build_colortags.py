# Rarity-coloured monster tags (zaiyh 2026-12-19: "the lettering needs to be in the colour of the rarity").
# A billboard's text colour is a device option Verse can't change, so: one pool of pre-coloured billboards per rarity
# (Common..Mythic; Secret uses the white ML2_Tag* tags). Verse (ColorTags + TagPoolSizes, same order) lends a tag from
# the roll's pool and falls back to the slot's white tag when a pool runs dry. Same look options as place_tags.py.
# Idempotent (removes ML2_TagC* first). Run with MCP execute_python: exec(open(<this file>).read()); `await main()` last.
import json
X = unreal
BILL = '/CreativeCoreDevices/SetupAssets/PID_Device_Billboard.PID_Device_Billboard'
POOLS = [('Common', 50, (0.85, 0.85, 0.85)), ('Uncommon', 40, (0.3, 1.0, 0.35)), ('Rare', 30, (0.3, 0.6, 1.0)),
         ('Epic', 20, (0.78, 0.38, 1.0)), ('Legendary', 14, (1.0, 0.78, 0.1)), ('Mythic', 10, (1.0, 0.2, 0.25))]
OPTS = {'Font': 'Burbank', 'Show Border': 'OFF', 'Display Mode': 'TWO SIDED', 'Text Justification': 'CENTER',
        'View Distance': 'INIFINITE', 'Outline': 'THICK', 'Shadow': 'LOWERRIGHT', 'Text Size': '18', 'Resolution Multiplier': '3.0'}

def J(r):
    return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r

async def main():
    S = X.get_editor_subsystem(X.EditorActorSubsystem)
    for a in S.get_all_level_actors():
        if a.get_actor_label().startswith('ML2_TagC'): S.destroy_actor(a)
    tags, errs, meta = [], [], {}
    for r, count, (cr, cg, cb) in POOLS:
        for i in range(count):
            res = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=BILL, name=f'ML2_TagC{r}{i}',
                                    xform={'translation': {'x': -3700, 'y': -2000 + 25 * len(tags), 'z': 200}, 'rotation': {'pitch': 0, 'yaw': 90, 'roll': 0},
                                           'scale3D': {'x': 1.4, 'y': 1.4, 'z': 1.4}}))
            ref = res['refPath']
            if not meta:
                ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
                meta.update({o['displayName']: (o['name'], {v['label']: v['value'] for v in (o['allowedValues'] or [])}) for o in ol})
            for k, v in list(OPTS.items()) + [('Text Color', f'(R={cr},G={cg},B={cb},A=1.0)')]:
                nm, vals = meta[k]
                rr = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref}, optionName=nm, value=vals.get(v, v))
                if isinstance(rr, str) and 'rror' in rr: errs.append(f'{k}: {rr[:100]}')
            tags.append({'refPath': ref})
    dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name()
           and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    g = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': g['Script']['refPath']},
                    values=json.dumps({'ColorTags': tags}), bOverrideUnchangedValues=True)
    return len(tags), errs[:5]
