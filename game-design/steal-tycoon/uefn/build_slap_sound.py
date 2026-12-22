# Slap glove hit sound (2026-12-21): uefn/sfx/Slap_Hit.mp3 (ElevenLabs SFX v3, 8 credits), trimmed to 0.72 s WAV, on one Audio Player
# ML2_AudioSlap wired to the game device's SlapSound. Verse moves it to the slapped player before each Play. Same setup as
# build_alarm.py with a shorter range. Run via MCP python.
import json
X = unreal
AP = '/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer'
AUD = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Audio'
WAV = 'C:/Users/isaia/AppData/Local/Temp/claude/s/162848382622/scratchpad/Slap_Hit.wav'
OPTS = {'Enabled During Phase': 'ALWAYS', 'Visible in Game': 'OFF', 'Can be Heard By': 'NON-REGISTERED PLAYERS ONLY',
        'Restart Audio when Activated': 'ON', 'Sync Player Audio': 'OFF', 'Auto Play - Create': 'OFF',
        'Auto Play - Gameplay': 'OFF', 'Loop Audio': 'OFF', 'Enable Attenuation Visuals': 'OFF',
        'Play Location': 'DEVICE', 'Enable Spatialization': 'ON', 'Enable Volume Attenuation': 'ON',
        'Attenuation Min Distance': '800.0', 'Attenuation Falloff Distance': '2500.0', 'Volume': '1.0'}
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
t = X.AssetImportTask(); t.filename = WAV; t.destination_path = AUD; t.destination_name = 'Slap_Hit'
t.automated = True; t.save = True; t.replace_existing = True; X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
S = X.get_editor_subsystem(X.EditorActorSubsystem)
def lab(a):
    try: return a.get_actor_label()
    except Exception: return ''
for a in S.get_all_level_actors():
    if lab(a) == 'ML2_AudioSlap': S.destroy_actor(a)
r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=AP, name='ML2_AudioSlap',
                      xform={'translation': {'x': -3600, 'y': -1100, 'z': 352}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0},
                             'scale3D': {'x': 1, 'y': 1, 'z': 1}}))
ref = r['refPath']
ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
meta = {o['displayName']: (o['name'], {v['label']: v['value'] for v in (o['allowedValues'] or [])}) for o in ol}
errs = []
for k, v in OPTS.items():
    n, vals = meta[k]
    rr = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref}, optionName=n, value=vals.get(v, v))
    if isinstance(rr, str) and 'rror' in rr: errs.append(f'{k}: {rr[:100]}')
act = [a for a in S.get_all_level_actors() if a.get_path_name() == ref][0]
act.modify(); act.set_editor_property('audio', X.load_asset(f'{AUD}/Slap_Hit'))
dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
dev.modify()
sp = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, values=json.dumps({'SlapSound': {'refPath': ref}}), bOverrideUnchangedValues=True)
chk = await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['SlapSound', 'StealAlarm', 'UseItemTrigger'])
P('errs', errs, 'audio', act.get_editor_property('audio'), 'wired', str(chk)[:600])
