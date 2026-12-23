# Playtest 5 (zaiyh 2026-12-23): "nothing should be inside the monster lab, it should just be the monsters". Benches, tanks, trees and planters go,
# inside, at the doors and on the grass. A second collect pad just inside the upstairs door. New Lab Store and keypad stand (import_crisp.py).
# Each lab look keeps 4 pieces, one per corner ("keep them more organized"). Run after the Verse compile that dropped CodeDials. Safe to run again.
import json
X = unreal; EAL = X.EditorAssetLibrary; S = X.get_editor_subsystem(X.EditorActorSubsystem); T = 'CreativeDeviceTools.CreativeDeviceSubsystem.'
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
A = {str(a.get_actor_label()): a for a in S.get_all_level_actors()}
async def opts(a, want):
    d = {'refPath': a.get_path_name()}; nm = {o['displayName']: o for o in J(await call_tool(T + 'ListClassicDeviceOptions', devicePath=d))}
    for k, v in want.items():
        o = nm[k]; val = {str(x['label']).lower(): x['value'] for x in (o['allowedValues'] or [])}.get(str(v).lower(), str(v)); await call_tool(T + 'SetClassicDeviceOption', devicePath=d, optionName=o['name'], value=val)
gone = [l for l in A if l.startswith(('MLD_L', 'ML2_Design_Tank', 'ML2_Design_Tree', 'ML2_CodeDial'))]
for l in gone: S.destroy_actor(A.pop(l))
P('removed', len(gone))
def move(a, loc, yaw=0.0, sc=None):
    a.modify(); [c.modify() for c in a.get_components_by_class(X.SceneComponent)]; a.set_actor_location(loc, False, False); a.set_actor_rotation(X.Rotator(roll=0, pitch=0, yaw=yaw), False)
    if sc: a.set_actor_scale3d(X.Vector(*sc))
def copy(src, label):
    if label in A: S.destroy_actor(A.pop(label))
    d = S.duplicate_actor(A[src]); d.set_actor_label(label); A[label] = d; return d
pads = []
for n in range(8):
    f = A[f'MLM_L{n}_LaserFrame2'].get_actor_location(); side = 1 if f.x > A[f'MLM_L{n}_Pod'].get_actor_location().x else -1; at = X.Vector(f.x - side * 190, f.y, 1582)
    move(copy(f'MLM_L{n}_CollectZone', f'MLM_L{n}_CollectZoneUp'), at, 90.0, (2.0, 2.2, 1)); z = copy(f'ML2_L{n}_Collect', f'ML2_L{n}_CollectUp'); move(z, at); await opts(z, {'Zone Width': 0.4, 'Zone Depth': 0.5}); pads.append(z)
def mesh(l, asset, sc):
    a = A[l]; a.modify(); c = a.get_component_by_class(X.StaticMeshComponent); c.modify(); c.set_editor_property('override_materials', []); c.set_static_mesh(X.load_asset(f'{R}/Props/{asset}')); a.set_actor_scale3d(X.Vector(sc, sc, sc))
mesh('ML2_LabStoreStall', 'SM_ShopStore', .8); mesh('ML2_StandShopHub', 'SM_KeypadStand', .72)
move(A['ML2_CodeEnter'], X.Vector(5100, -1160, 1290), 90.0); await opts(A['ML2_CodeEnter'], {'Visible During Game': 'NO', 'Interaction Radius': 1.5})
A['ML2_CodeSign'].modify(); move(A['ML2_CodeSign'], X.Vector(5100, -1250, 1500), A['ML2_CodeSign'].get_actor_rotation().yaw)
# looks: four corners
sds = X.get_engine_subsystem(X.SubobjectDataSubsystem); L = X.SubobjectDataBlueprintFunctionLibrary; SPOT = {'Hero0': (-870, 260), 'Hero1': (-870, 1430), 'Hero2': (870, 260), 'Hero3': (870, 1430)}
for th in ('Spiral', 'BloodMoon', 'DragonForge', 'Toxic'):
    bp = X.load_asset(f'{R}/Looks/PB_Look_{th}'); bp.modify(); hs = sds.k2_gather_subobject_data_for_blueprint(bp); hit = []; drop = []
    for h in hs:
        o = L.get_object(sds.k2_find_subobject_data_from_handle(h)); n = o.get_name().replace('_GEN_VARIABLE', '') if o else ''
        if n in SPOT: o.modify(); q = o.get_editor_property('relative_location'); x, y = SPOT[n]; o.set_editor_property('relative_location', X.Vector(x, -y, q.z)); o.set_editor_property('relative_rotation', X.Rotator(roll=0, pitch=0, yaw=-90 if x < 0 else 90)); hit.append(n)
        elif n == 'Hero4': drop.append(h)
    k = sds.delete_subobjects(hs[0], drop, bp) if drop else 0; X.BlueprintEditorLibrary.compile_blueprint(bp); P(th, hit, 'dropped', k, EAL.save_loaded_asset(bp, False))
# wire
OBJ = 'EditorToolset.ObjectToolset.'; dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]; dev.modify()
sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
want = [{'refPath': A[f'ML2_L{n}_Collect'].get_path_name()} for n in range(8)] + [{'refPath': z.get_path_name()} for z in pads]
for v in ([], want): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps({'CollectPads': v}), bOverrideUnchangedValues=True)
P('collect pads wired', len(J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=['CollectPads']))['CollectPads']))
