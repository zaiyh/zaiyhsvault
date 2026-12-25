# Playtest 5 (zaiyh 2026-12-23, "very low quality", "goofy looking models"): Fortnite on Performance mode / low meshes shows the LAST detail copy (LOD2, a quarter of the
# triangles) of every model, even up close: proven by forcing LOD2 in the editor, it matched his video. One-off models now have no smaller copies, models that repeat keep
# half. Run again after any mesh import (UEFN makes the 1 / .5 / .25 copies by itself).
X = unreal; R = '/501b7e32-197f-4918-85fb-e556f28c8ee5/StealTycoon'; reg = X.AssetRegistryHelpers.get_asset_registry(); L = X.get_editor_subsystem(X.StaticMeshEditorSubsystem)
ONE = ('SM_SaturdayBoard', 'SM_ShopStore', 'SM_KeypadStand', 'SM_GearStall', 'SM_RebirthShop', 'SM_FuseMachine', 'SM_WavePortal', 'SM_StarGate', 'SM_WheelStand', 'SM_LuckyWheel', 'SM_SlapPaw', 'SM_SnowCover', 'SM_BeltEnd', 'SM_SkyPlanet', 'SM_SkyMoon', 'SM_Universe',
       'SM_StarGalaxy', 'SM_StarLane', 'SM_BossRing', 'SM_MiniUniverse', 'SM_WaveWall', 'SM_Geyser', 'SM_Bolt', 'SM_Meteor', 'SM_Aura', 'SM_ShopPad', 'SM_SkyIslandA', 'SM_SkyIslandB', 'SM_SkyIslandC', 'SM_SkylineA', 'SM_SkylineB', 'SM_SkylineC', 'SM_TurretHead')
def one(n): return n in ONE or n.startswith(('SM_Hand_', 'SM_HandBits', 'SM_Jar', 'SM_Trap', 'SM_Turret', 'SM_StunTurret'))
def step(p, s): q = X.EditorScriptingMeshReductionSettings(); q.percent_triangles = p; q.screen_size = s; return q
out = []
for a in reg.get_assets_by_path(R, True):
    n = str(a.asset_name)
    if str(a.asset_class_path.asset_name) != 'StaticMesh': continue
    m = a.get_asset(); k = m.get_num_lods()
    if k < 2: continue
    half = n.startswith(('SM_LabPod', 'SM_Look'))
    if not one(n) and not half: continue
    was = [m.get_num_triangles(i) for i in range(k)]; m.modify(); ns = L.get_nanite_settings(m)
    if ns.enabled and ns.fallback_percent_triangles < 1: ns.set_editor_property('fallback_percent_triangles', 1.0); L.set_nanite_settings(m, ns, True)
    o = X.EditorScriptingMeshReductionOptions(); o.auto_compute_lod_screen_size = False; o.reduction_settings = [step(1.0, 1.0)] if one(n) else [step(1.0, 1.0), step(.5, .2)]; L.set_lods(m, o); X.EditorAssetLibrary.save_loaded_asset(m, False)
    out.append(f'{n} {was} -> {[m.get_num_triangles(i) for i in range(m.get_num_lods())]}')
P(len(out), 'models'); [P(q) for q in out]
