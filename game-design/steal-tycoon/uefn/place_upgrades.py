# Weapon upgrade station per lab: a button beside the lab's spawn (mirror of the spawn across the door) and a sign over it.
# Wires UpgradeButtons / UpgradeSigns on the game device. Idempotent (removes ML2_Upg* first).
# Run with the MCP execute_python tool: exec(open(<this file>).read()) then `await main()`.
import json
X = unreal
BTN = '/CreativeCoreDevices/SetupAssets/PID_Device_Button.PID_Device_Button'
BILL = '/CreativeCoreDevices/SetupAssets/PID_Device_Billboard.PID_Device_Billboard'
SIGN = {'Font': 'Burbank', 'Show Border': 'ON', 'Display Mode': 'TWO SIDED', 'Text Justification': 'CENTER',
        'View Distance': 'INIFINITE', 'Outline': 'THICK', 'Text Size': '24', 'Resolution Multiplier': '3.0',
        'Text Color': '(R=1.0,G=0.78,B=0.24,A=1.0)'}

def J(r):
    return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r

async def put(asset, name, x, y, z, yaw):
    r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=asset, name=name,
                          xform={'translation': {'x': x, 'y': y, 'z': z}, 'rotation': {'pitch': 0, 'yaw': yaw, 'roll': 0},
                                 'scale3D': {'x': 1, 'y': 1, 'z': 1}}))
    return r['refPath']

async def opts(ref, kv):
    ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
    val = {o['displayName']: {v['label']: v['value'] for v in (o['allowedValues'] or [])} for o in ol}
    name = {o['displayName']: o['name'] for o in ol}
    for k, v in kv.items():
        await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref},
                        optionName=name[k], value=val.get(k, {}).get(v, v))

async def main():
    S = X.get_editor_subsystem(X.EditorActorSubsystem)
    for a in S.get_all_level_actors():
        if a.get_actor_label().startswith('ML2_Upg'): S.destroy_actor(a)
    acts = {a.get_actor_label(): a for a in S.get_all_level_actors()}
    out = {'UpgradeButtons': [], 'UpgradeSigns': []}
    for L in range(8):
        d = acts[f'ML2_L{L}_Door'].get_actor_location()
        side = -1 if d.y < 0 else 1
        x, y, z = d.x - 320, d.y - side * 220, d.z    # spawn is at door x + 320, 220 toward the hub
        yaw = 90 if side < 0 else -90                  # face the hub
        out['UpgradeButtons'].append({'refPath': await put(BTN, f'ML2_Upg{L}', x, y, z, yaw)})
        s = await put(BILL, f'ML2_UpgSign{L}', x, y, z + 260, yaw)
        await opts(s, SIGN)
        out['UpgradeSigns'].append({'refPath': s})
    dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name()
           and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    script = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': script}, values=json.dumps(out), bOverrideUnchangedValues=True)
    return {k: len(v) for k, v in out.items()}
