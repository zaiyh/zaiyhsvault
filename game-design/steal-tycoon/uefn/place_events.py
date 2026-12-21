# Event set dressing (2026-12-20): belt -> 13 PB_BeltSeg props (Verse recolours them), skies 3-5 (meteor, storm, meltdown),
# giant sky countdown sign over the hub, and wiring of BeltSegs/SkySign/EventSkies/MeteorProp/BoltProp. Idempotent.
# Run through the MCP execute_python (mcp.py py place_events.py).
import json
X = unreal; S = X.get_editor_subsystem(X.EditorActorSubsystem)
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'
BILL = '/CreativeCoreDevices/SetupAssets/PID_Device_Billboard.PID_Device_Billboard'
def J(r): return json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
errs = []
async def opts(ref, kv):
    ol = J(await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.ListClassicDeviceOptions', devicePath={'refPath': ref}))
    VAL = {o['displayName']: {v['label']: v['value'] for v in (o['allowedValues'] or [])} for o in ol}
    NAME = {o['displayName']: o['name'] for o in ol}
    for k, v in kv.items():
        if k not in NAME: errs.append('no option ' + k); continue
        rr = await call_tool('CreativeDeviceTools.CreativeDeviceSubsystem.SetClassicDeviceOption', devicePath={'refPath': ref}, optionName=NAME[k], value=VAL.get(k, {}).get(v, v))
        if isinstance(rr, str) and 'rror' in rr: errs.append(f'{k}: {rr[:100]}')
async def place(asset, name, t, yaw=0, s=1.0):
    r = J(await call_tool('EditorToolset.LevelToolset.AddToSceneFromAsset', assetPath=asset, name=name,
        xform={'translation': {'x': t[0], 'y': t[1], 'z': t[2]}, 'rotation': {'pitch': 0, 'yaw': yaw, 'roll': 0}, 'scale3D': {'x': s, 'y': s, 'z': s}}))
    if isinstance(r, dict) and 'refPath' in r: return r['refPath']
    errs.append(f'{name}: {str(r)[:120]}')

acts = S.get_all_level_actors()
# 1. belt: static SM_ConveyorSeg actors -> PB_BeltSeg props at the same spots (sorted along the belt)
old = [a for a in acts if a.get_actor_label().startswith('MLM_Belt') and getattr(a, 'static_mesh_component', None)
       and a.static_mesh_component.static_mesh and a.static_mesh_component.static_mesh.get_name() == 'SM_ConveyorSeg']
spots = sorted((a.get_actor_location().x, a.get_actor_location().y, a.get_actor_location().z) for a in old)
if not spots:   # already converted: reuse the props' spots
    segs = sorted([a for a in acts if a.get_actor_label().startswith('ML2_BeltSeg')], key=lambda a: a.get_actor_location().x)
    spots = [(a.get_actor_location().x, a.get_actor_location().y, a.get_actor_location().z) for a in segs]
for a in acts:
    if a.get_actor_label().startswith('ML2_BeltSeg') or a.get_actor_label().startswith('ML2_SkySign') or a.get_actor_label() in ('ML2_EventSky3', 'ML2_EventSky4', 'ML2_EventSky5'):
        S.destroy_actor(a)
for a in old: S.destroy_actor(a)
segs = []
for i, t in enumerate(spots):
    ref = await place(R + '/Props/PB_BeltSeg.PB_BeltSeg', f'ML2_BeltSeg{i}', t)
    if ref: segs.append({'refPath': ref})

# 2. new skies: copies of the Blood Moon sky with their own colours
acts = S.get_all_level_actors()
src = [a for a in acts if a.get_actor_label() == 'ML2_EventSky0'][0]
SKY = {
 'ML2_EventSky3': {'Fog Color': '(R=0.05,G=0.04,B=0.12,A=1.0)', 'Fog Directional Inscattering Color': '(R=1.0,G=0.45,B=0.08,A=1.0)', 'Fog Density': '0.02',
    'Skylight Color': '(R=0.55,G=0.6,B=1.0,A=1.0)', 'Sky Gradient Low Color': '(R=0.55,G=0.2,B=0.04,A=1.0)', 'Sky Gradient Mid Color': '(R=0.04,G=0.03,B=0.14,A=1.0)',
    'Sky Gradient High Color': '(R=0.0,G=0.0,B=0.03,A=1.0)', 'Moon Color': '(R=1.0,G=0.9,B=0.7,A=1.0)', 'Star Brightness': '3.0'},
 'ML2_EventSky4': {'Fog Color': '(R=0.12,G=0.14,B=0.2,A=1.0)', 'Fog Directional Inscattering Color': '(R=0.4,G=0.6,B=1.0,A=1.0)', 'Fog Density': '0.06',
    'Fog Max Opacity': '0.7', 'Skylight Color': '(R=0.6,G=0.75,B=1.0,A=1.0)', 'Skylight Intensity': '0.8', 'Sky Gradient Low Color': '(R=0.16,G=0.2,B=0.3,A=1.0)',
    'Sky Gradient Mid Color': '(R=0.06,G=0.08,B=0.14,A=1.0)', 'Sky Gradient High Color': '(R=0.01,G=0.02,B=0.05,A=1.0)', 'Moon Intensity': '0.0', 'Moon Halo Intensity': '0.0', 'Star Brightness': '0.0'},
 'ML2_EventSky5': {'Fog Color': '(R=0.2,G=0.5,B=0.05,A=1.0)', 'Fog Directional Inscattering Color': '(R=1.0,G=0.1,B=0.7,A=1.0)', 'Fog Density': '0.045',
    'Skylight Color': '(R=0.7,G=1.0,B=0.5,A=1.0)', 'Sky Gradient Low Color': '(R=0.5,G=1.0,B=0.1,A=1.0)', 'Sky Gradient Mid Color': '(R=0.5,G=0.02,B=0.35,A=1.0)',
    'Sky Gradient High Color': '(R=0.05,G=0.0,B=0.06,A=1.0)', 'Moon Color': '(R=0.6,G=1.0,B=0.2,A=1.0)', 'Star Brightness': '1.0'}}
skyrefs = []
for name, kv in SKY.items():
    d = S.duplicate_actor(src); d.set_actor_label(name)
    await opts(d.get_path_name(), kv); skyrefs.append({'refPath': d.get_path_name()})

# 3. sky sign: huge two-sided billboard high over the belt start, seen from the spawn and the labs
sign = await place(BILL, 'ML2_SkySign', (2500, 0, 5600), yaw=90, s=28.0)
if sign:
    await opts(sign, {'Font': 'Burbank', 'Show Border': 'OFF', 'Display Mode': 'TWO SIDED', 'Text Justification': 'CENTER',
        'View Distance': 'INIFINITE', 'Outline': 'THICK', 'Shadow': 'LOWERRIGHT', 'Text Size': '24', 'Resolution Multiplier': '3.0',
        'Text Color': '(R=1.0,G=0.85,B=0.2,A=1.0)', 'Text': 'NEXT EVENT 6:00'})

# 4. wire the game device
dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
script = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
cur = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': script}, properties=['EventSkies']))['EventSkies']
cur = [c for c in cur if not any(n in c['refPath'] for n in ('EventSky3', 'EventSky4', 'EventSky5'))][:3] + skyrefs
for k, v in (('BeltSegs', []), ('EventSkies', [])):
    await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': script}, values=json.dumps({k: v}), bOverrideUnchangedValues=True)
vals = {'BeltSegs': segs, 'EventSkies': cur, 'SkySign': {'refPath': sign} if sign else None,
        'MeteorProp': {'refPath': R + '/Props/PB_Meteor.PB_Meteor_C'}, 'BoltProp': {'refPath': R + '/Props/PB_Bolt.PB_Bolt_C'}}
rr = await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': script}, values=json.dumps(vals), bOverrideUnchangedValues=True)
chk = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': script}, properties=['BeltSegs', 'EventSkies', 'SkySign', 'MeteorProp', 'BoltProp']))
P('segs', len(segs), 'skies', len(chk.get('EventSkies', [])), 'sign', bool(chk.get('SkySign')), 'met', str(chk.get('MeteorProp'))[-30:], 'bolt', str(chk.get('BoltProp'))[-30:], 'set', str(rr)[:150], 'errs', errs[:6])
