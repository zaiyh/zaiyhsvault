# Floating monster tags: one billboard per shelf (64) and belt slot (10), wired to ShelfTags/BeltTags on the game device.
# Verse moves them and sets their text. Idempotent (removes ML2_Tag* first). Run with the MCP execute_python tool:
#   exec(open(<this file>).read()); then `await main()` is the last expression of the calling script.
import json
X = unreal
BILL = '/CreativeCoreDevices/SetupAssets/PID_Device_Billboard.PID_Device_Billboard'
OPTS = {'Font': 'Burbank', 'Show Border': 'OFF', 'Display Mode': 'TWO SIDED', 'Text Justification': 'CENTER',
        'View Distance': 'INIFINITE', 'Outline': 'THICK', 'Shadow': 'LOWERRIGHT'}
VALS = {'Text Size': '18', 'Resolution Multiplier': '3.0', 'Text Color': '(R=1.0,G=1.0,B=1.0,A=1.0)'}

def J(r):
    return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r

async def main():
    S = X.get_editor_subsystem(X.EditorActorSubsystem)
    for a in S.get_all_level_actors():
        if a.get_actor_label().startswith('ML2_Tag'): S.destroy_actor(a)
    dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name()
           and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    g = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))
    script = g['Script']['refPath']
    p = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': script}, properties=['ShelfJars', 'BeltJars']))
    byname = {a.get_path_name(): a for a in S.get_all_level_actors()}
    out, errs = {'ShelfTags': [], 'BeltTags': []}, []
    for key, src in (('ShelfTags', 'ShelfJars'), ('BeltTags', 'BeltJars')):
        for i, ref in enumerate(p[src]):
            jar = byname[ref['refPath']]
            t = jar.get_actor_location()
            yaw = 90 if t.y < 0 or key == 'BeltTags' else -90
            r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=BILL, name=f'ML2_Tag{key[0]}{i}',
                                xform={'translation': {'x': t.x, 'y': t.y, 'z': t.z + 200}, 'rotation': {'pitch': 0, 'yaw': yaw, 'roll': 0},
                                       'scale3D': {'x': 1.4, 'y': 1.4, 'z': 1.4}}))
            ref2 = r['refPath'] if isinstance(r, dict) and 'refPath' in r else None
            if not ref2: errs.append(str(r)[:120]); continue
            if not out[key] and not errs:   # first tag: resolve option labels to values once
                ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref2}))
                VAL = {o['displayName']: {v['label']: v['value'] for v in (o['allowedValues'] or [])} for o in ol}
                NAME = {o['displayName']: o['name'] for o in ol}
            for k, v in list(OPTS.items()) + list(VALS.items()):
                v = VAL.get(k, {}).get(v, v)
                rr = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref2}, optionName=NAME[k], value=v)
                if isinstance(rr, str) and 'rror' in rr: errs.append(f'{k}: {rr[:100]}')
            out[key].append({'refPath': ref2})
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': script}, values=json.dumps(out), bOverrideUnchangedValues=True)
    return {k: len(v) for k, v in out.items()}, errs[:5]
