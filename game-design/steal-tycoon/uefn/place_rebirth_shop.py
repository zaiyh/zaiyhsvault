YAW = 180
# Rebirth Shop stall (zaiyh 2026-12-21: shop models "super undetailed"): Meshy text-to-3D 4K (meshy/meshy_text.py rebirth_shop),
# 200k tris via blender/meshy_static.py, imported with import_static.py, Nanite on. Replaces the small kiosk (parked under the map).
ITEMS = [('rebirth_shop', 'SM_RebirthShop')]
exec(open('C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/steal-tycoon/uefn/import_static.py').read())
m = X.load_asset(f'{D}/SM_RebirthShop')
ns = m.get_editor_property('nanite_settings'); ns.enabled = True; m.set_editor_property('nanite_settings', ns); EAL.save_asset(f'{D}/SM_RebirthShop', only_if_is_dirty=False)
S = X.get_editor_subsystem(X.EditorActorSubsystem); A = {}
for a in S.get_all_level_actors():
    try: A[a.get_actor_label()] = a
    except Exception: pass
if 'ML2_RebirthShop' in A: S.destroy_actor(A['ML2_RebirthShop'])
sh = S.spawn_actor_from_object(m, X.Vector(2900, 1300, 1152), X.Rotator(0, 0, YAW)); sh.set_actor_label('ML2_RebirthShop')
for l in ('ML2_StandShopHub', 'ML2_ScreenShopHub'):
    t = A[l].get_actor_location(); A[l].set_actor_location(X.Vector(t.x, t.y, -5000), False, False)
o, e = sh.get_actor_bounds(False)
A['ML2_StandShopHubBtn'].set_actor_location(X.Vector(2900, o.y - e.y - 25, 1252), False, False)
A['ML2_StandShopHubText'].set_actor_location(X.Vector(2900, o.y - e.y + 40, o.z + e.z + 80), False, False)
P('shop', [round(o.x - e.x), round(o.x + e.x), round(o.y - e.y), round(o.y + e.y), round(o.z + e.z)])
