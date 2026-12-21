# zaiyh 2026-12-21 (playtest 4 at 3:29 "the rebirth shop's supposed to be inside of everybody's lab"; he picked spot A):
# one Rebirth Shop stall per lab, ground floor, BACK-LEFT corner seen from the door, facing into the lab (0.8 scale so it
# fits under the upper floor). Its button stands right in front of the stall at 1 m (kept clear of the jar-6 shelf volume).
# The hub kiosk is parked under the map; ShopKioskButtons = the 8 lab buttons. Idempotent. Run via MCP python (mcp.py py).
import json
X = unreal
J = lambda r: json.loads(r) if isinstance(r, str) and r[:1] in '[{' else r
S = X.get_editor_subsystem(X.EditorActorSubsystem)
def actors():
    A = {}
    for a in S.get_all_level_actors():
        try: A[a.get_actor_label()] = a
        except Exception: pass
    return A
A = actors()
for l in [k for k in A if k.startswith('ML2_L') and '_RebirthShop' in k]: S.destroy_actor(A[l])
A = actors()
def dup(src, label, loc, yaw, sc=None):
    d = S.duplicate_actor(src); d.set_actor_label(label)
    d.set_actor_location(loc, False, False); d.set_actor_rotation(X.Rotator(0, 0, yaw), False)
    if sc: d.set_actor_scale3d(X.Vector(sc, sc, sc))
    return d
SC = 0.8; BY = 4003; BTN_IN = 97; BTN_SIDE = -90
btns = []
for L in range(8):
    pod = A[f'MLM_L{L}_Pod'].get_actor_location(); sg = 1 if pod.y > 0 else -1
    x = pod.x + sg * 877                      # back-left seen from the door (labs on the two sides are mirrored)
    st = dup(A['ML2_RebirthShop'], f'ML2_L{L}_RebirthShop', X.Vector(x, sg * BY, 1152), 0 if sg < 0 else 180, SC)
    o, e = st.get_actor_bounds(False); top = o.z + e.z
    b = dup(A['ML2_StandShopHubBtn'], f'ML2_L{L}_RebirthShopBtn', X.Vector(x + (BTN_SIDE if sg < 0 else -BTN_SIDE), sg * (BY - BTN_IN), 1252), 0)
    t = dup(A['ML2_StandShopHubText'], f'ML2_L{L}_RebirthShopText', X.Vector(x, sg * (BY - 45), top + 25), 180 if sg < 0 else 0)
    btns.append({'refPath': b.get_path_name()})
    P(L, 'stall', [round(v) for v in (o.x - e.x, o.x + e.x, o.y - e.y, o.y + e.y, top)], 'btn', [round(v) for v in (b.get_actor_location().x, b.get_actor_location().y)])
for l in ('ML2_RebirthShop', 'ML2_StandShopHubBtn', 'ML2_StandShopHubText'):
    a = A[l]; a.modify()
    for c in a.get_components_by_class(X.SceneComponent): c.modify()
    p = a.get_actor_location(); a.set_actor_location(X.Vector(p.x, p.y, -5000), False, False)
dev = [a for a in S.get_all_level_actors() if 'VerseDevice_C' in a.get_path_name() and 'monster_lab' in str(a.get_editor_property('Script'))][0]
sp = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': dev.get_path_name()}, properties=['Script']))['Script']['refPath']
before = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['ShopKioskButtons']))
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, values=json.dumps({'ShopKioskButtons': []}), bOverrideUnchangedValues=True)
await call_tool('EditorToolset.ObjectToolset.SetProperties', instance={'refPath': sp}, values=json.dumps({'ShopKioskButtons': btns}), bOverrideUnchangedValues=True)
after = J(await call_tool('EditorToolset.ObjectToolset.GetProperties', instance={'refPath': sp}, properties=['ShopKioskButtons']))
P('before', [str(r)[-30:] for r in before.get('ShopKioskButtons', [])]); P('after', len(after.get('ShopKioskButtons', [])), [str(r)[-28:] for r in after.get('ShopKioskButtons', [])][:2])
