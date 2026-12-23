# Item Shop stall (zaiyh 2026-12-22): its own shop, apart from the Luck Lab, at the free spot x 9300 on the left of the belt.
# The old rebirth-shop booth (out of the labs since item 13) with the five hands on show, one button and one sign in front.
# Then wires ItemButtons / ItemSign on the game device. Safe to run again.
import json
X = unreal
R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon/'
sub = X.get_editor_subsystem(X.EditorActorSubsystem)
A = {a.get_actor_label(): a for a in sub.get_all_level_actors()}
for n in list(A):
    if n.startswith('ML2_Item'): sub.destroy_actor(A[n])
CX, CY, G, K = 9300.0, -1250.0, 1152.0, 1.25
def mesh(name, path, x, y, z, yaw=0.0, k=1.0, roll=0.0, pitch=0.0):
    a = sub.spawn_actor_from_object(X.load_asset(R + path), X.Vector(x, y, z), X.Rotator(roll=roll, pitch=pitch, yaw=yaw))
    a.modify(); a.set_actor_scale3d(X.Vector(k, k, k)); a.set_actor_label(name); a.set_folder_path('ML2_Hub'); return a
st = mesh('ML2_ItemStall', 'Props/SM_RebirthShop', CX, CY, G, 0.0, K)
o, e = st.get_actor_bounds(False); front = o.y + e.y
P('stall', [round(v) for v in (o.x, o.y, o.z, e.x * 2, e.y * 2, e.z * 2)], 'front y', round(front))
for i, n in enumerate(('SlapPaw', 'Hand_Frozen', 'Hand_Void', 'Hand_Demon', 'Hand_Spiral')):   # fingers up, back of the hand to the belt
    mesh('ML2_ItemHand%d' % i, 'Props/SM_' + n, CX - 168 + 84 * i, front + 8, G + 186, 0.0, 1.05, pitch=90.0)
def dup(src, name, y, z):
    d = sub.duplicate_actor(A[src]); d.set_actor_label(name); d.modify()
    for c in d.get_components_by_class(X.SceneComponent): c.modify()
    d.set_actor_location(X.Vector(CX, y, z), False, False); d.set_folder_path('ML2_Hub'); return d
b = dup('ML2_Shop0', 'ML2_ItemBtn0', front + 40, 1252.0)
s = dup('ML2_ShopSign0', 'ML2_ItemSign', front + 30, o.z + e.z - 80)
P('button', b.get_actor_location(), b.get_actor_rotation().yaw, 'sign', s.get_actor_location(), s.get_actor_rotation().yaw)

OBJ = 'EditorToolset.ObjectToolset.'; J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
dev = [a for a in A.values() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
sp = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
async def setp(v): await call_tool(OBJ + 'SetProperties', instance={'refPath': sp}, values=json.dumps(v), bOverrideUnchangedValues=True)
await setp({'ItemButtons': []}); await setp({'ItemButtons': [{'refPath': b.get_path_name()}], 'ItemSign': {'refPath': s.get_path_name()}})
got = J(await call_tool(OBJ + 'GetProperties', instance={'refPath': sp}, properties=['ItemButtons', 'ItemSign', 'TrapProp', 'TrapStun'])); P({k: str(v)[-60:] for k, v in got.items()})
