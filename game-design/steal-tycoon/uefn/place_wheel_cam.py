# The camera that pulls you into the Lucky Wheel while its screen is open, and the wheel's ticking (zaiyh 2026-12-22: "a wheel spinning animation
# that pulls you into a screen to spin"). Verse: OpenSpin / SpinLoop / SpinWheel. Sound: sfx/wheel_sound.py. Safe to run again.
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem); D = 'CreativeDeviceTools.CreativeDeviceSubsystem.'; OBJ = 'EditorToolset.ObjectToolset.'
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; V = 'C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/'
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {a.get_actor_label(): a for a in S.get_all_level_actors()}; c = A['ML2_WheelDisc'].get_actor_location(); bad = []
for l in ('ML2_WheelCam', 'ML2_AudioWheel'):
    if l in A: S.destroy_actor(A.pop(l))
# the panel fills the bottom half of the screen, so the wheel (153 cm radius) sits in the top half: 790 cm away, camera 155 cm under its middle
cam = S.spawn_actor_from_class(X.load_object(None, '/CRD_CameraModes/Device_CameraModes_FixedPoint.Device_CameraModes_FixedPoint_C'), X.Vector(c.x, c.y - 860, c.z - 155), X.Rotator(0, 0, 90)); cam.set_actor_label('ML2_WheelCam')
t = X.AssetImportTask(); t.filename = V + 'uefn/sfx/Wheel_Spin.wav'; t.destination_path = R + '/Audio'; t.destination_name = 'Wheel_Spin'; t.automated = True; t.replace_existing = True; t.save = True; X.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
snd = S.duplicate_actor(A['ML2_AudioSlap']); snd.set_actor_label('ML2_AudioWheel'); snd.modify(); snd.set_editor_property('audio', X.load_asset(R + '/Audio/Wheel_Spin')); snd.set_actor_location(X.Vector(c.x, c.y - 100, c.z), False, False)
for a, want in ((cam, {'Add to Players on Start': 'off', 'Remove on Elimination': 'on', 'Field Of View': 80, 'Priority': 10, 'Transition In Time': .7, 'Transition Out Time': .5}), (snd, {'Volume': .8, 'Attenuation Min Distance': 12.0, 'Attenuation Falloff Distance': 35.0})):
    d = {'refPath': a.get_path_name()}; o = {q['displayName']: q for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}
    for k, v in want.items():
        val = {str(x['label']).lower(): x['value'] for x in (o[k]['allowedValues'] or [])}.get(str(v), str(v))
        try: await call_tool(D + 'SetClassicDeviceOption', devicePath=d, optionName=o[k]['name'], value=val)
        except Exception as e: bad.append((k, str(e)[:80]))
    o = {q['displayName']: q['currentValue'] for q in J(await call_tool(D + 'ListClassicDeviceOptions', devicePath=d))}; P(a.get_actor_label(), {k: o[k] for k in want})
dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
new = {'WheelCam': {'refPath': cam.get_path_name()}, 'WheelSound': {'refPath': snd.get_path_name()}}
await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(new), bOverrideUnchangedValues=True)
P('bad', bad, {k: str(v)[-60:] for k, v in J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=list(new))).items()})
