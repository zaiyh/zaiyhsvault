# Music + monster cries + rare-spawn alert. Sounds: uefn/sfx/*.mp3 (ElevenLabs, made 2026-12-19), converted to WAV
# and imported to StealTycoon/Audio (Music_Lab loops). Places Audio Player devices (ML2_Audio*), wires MonsterCries
# (same order as MonsterNames) and RareAlert on the game device, and deletes the old Radio ML2_Music.
# NON-REGISTERED: Settings mutes a player by registering them (ToggleMusic, ToggleSfx); EVERYONE breaks the switches.
# Music is the exception (Verse Play / Stop per player): run uefn/music_per_player.py after this file.
# Idempotent. Run with the MCP execute_python tool: exec(open(<this file>).read()); `await main()` last.
import json
X = unreal
AP = '/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer'
AUD = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/Audio/'
NAMES = ["Bootcrab", "Brainstalker", "Coatrat", "Fungo", "Gloop", "Gogtoad", "Grinbat", "Hexhound", "Kraklaw",
         "Lampgrub", "Mothrax", "Pogoblin", "Stitchy", "Voltjaw", "Wraplet",
         # 2026-12-20: cries for the 23 newer monsters, pitch-shifted from the first 15 (uefn/sfx, see LESSONS/audit #21)
         "Cogwraith", "Flaskmaw", "Voidling", "Hydragoo", "Spiralord", "Hexeye", "Pyrowyrm", "Fangrave", "Howlgrim",
         "Beakerbug", "Sludgepup", "Boltmouse", "Petriblob", "Syringler", "Coilsnake", "Moldmunch", "Gaugeowl",
         "Vatgator", "Clonekin", "Magnetmaw", "ReactorRex", "Hazbrute", "Plasmaray"]
BASE = {'Enabled During Phase': 'ALWAYS', 'Visible in Game': 'OFF', 'Can be Heard By': 'NON-REGISTERED PLAYERS ONLY',
        'Restart Audio when Activated': 'ON', 'Sync Player Audio': 'OFF', 'Auto Play - Create': 'OFF',
        'Auto Play - Gameplay': 'OFF', 'Loop Audio': 'OFF', 'Enable Attenuation Visuals': 'OFF'}
GLOBAL = {'Play Location': 'LOCAL PLAYER', 'Enable Spatialization': 'OFF', 'Enable Volume Attenuation': 'OFF'}
MUSIC = dict(BASE, **GLOBAL, **{'Auto Play - Gameplay': 'ON', 'Auto Play - Create': 'ON', 'Loop Audio': 'ON',
                                'Volume': '0.45', 'Fade in Duration': '3.0'})
ALERT = dict(BASE, **GLOBAL, **{'Volume': '1.0'})
CRY = dict(BASE, **{'Play Location': 'DEVICE', 'Enable Spatialization': 'ON', 'Enable Volume Attenuation': 'ON',
                    'Attenuation Min Distance': '15.0', 'Attenuation Falloff Distance': '50.0', 'Volume': '1.0'})

def J(r):
    return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r

async def main():
    S = X.get_editor_subsystem(X.EditorActorSubsystem)
    for a in S.get_all_level_actors():
        l = a.get_actor_label()
        if l.startswith('ML2_Audio') or l in ('ML2_Music', 'ML2_MusicPlayer'): S.destroy_actor(a)
    errs, meta = [], {}
    async def place(name, y, sound, opts):
        r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=AP, name=name,
                              xform={'translation': {'x': -3600, 'y': y, 'z': 352}, 'rotation': {'pitch': 0, 'yaw': 0, 'roll': 0},
                                     'scale3D': {'x': 1, 'y': 1, 'z': 1}}))
        ref = r['refPath']
        if not meta:
            ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
            meta.update({o['displayName']: (o['name'], {v['label']: v['value'] for v in (o['allowedValues'] or [])}) for o in ol})
        for k, v in opts.items():
            n, vals = meta[k]
            rr = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref}, optionName=n, value=vals.get(v, v))
            if isinstance(rr, str) and 'rror' in rr: errs.append(f'{name} {k}: {rr[:100]}')
        # The Audio option only lists built-in sounds; a project sound goes on the actor's `audio` property.
        act = [a for a in S.get_all_level_actors() if a.get_path_name() == ref][0]
        act.set_editor_property('audio', X.load_asset(f'{AUD}{sound}'))
        return {'refPath': ref}
    music = await place('ML2_AudioMusic', -800, 'Music_Lab', MUSIC)
    alert = await place('ML2_AudioAlert', -1000, 'Alert_Rare', ALERT)
    cries = [await place(f'ML2_AudioCry{n}', -1200 - 150 * i, f'Cry_{n}', CRY) for i, n in enumerate(NAMES)]
    dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name()
           and 'monster_lab' in str(a.get_editor_property('Script'))][0]
    g = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))
    # A list that changes length must be emptied first (the tool won't replace a list of a different size).
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': g['Script']['refPath']},
                    values=json.dumps({'MonsterCries': []}), bOverrideUnchangedValues=True)
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': g['Script']['refPath']},
                    values=json.dumps({'MonsterCries': cries, 'RareAlert': alert, 'MusicPlayer': music}), bOverrideUnchangedValues=True)
    return len(cries), errs[:6]
