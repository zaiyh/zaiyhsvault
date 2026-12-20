# Playtest 2 hub layout (zaiyh 2026-12-20: "put them where STB has them, facing the same way").
# STB: the shops stand in ONE row across the hub end of the carpet, all facing down the carpet; the spin wheel stands
# beside the carpet. Ours: Waves | Fusion | THE MACHINE | Lab Store | Luck Lab in a row on the machine's line (x -1472),
# every front facing +X (down the belt toward the labs); the wheel beside the belt start, facing the belt.
# Each group turns rigidly around its main mesh. Fountain out of the way, random small tree removed, benches turned.
# Run once. exec(open(<this>).read()); main()
import math
X = unreal
ROW_X = -1472.0
# (main mesh, other actors, target x, target y, yaw change so the front faces where we want)
GROUPS = [
    ('ML2_Hub_Wave', ['ML2_Hub_WaveBtn', 'ML2_Hub_WaveText'], ROW_X, -1930.0, -90.0),   # front +Y -> +X
    ('ML2_Hub_Fuse', ['ML2_Hub_FuseBtn', 'ML2_Hub_FuseText'], ROW_X, -1180.0, 180.0),   # front -X -> +X
    ('ML2_LabStoreStall', ['ML2_Shop0', 'ML2_ShopSign0'], ROW_X, 1180.0, 180.0),        # front -X -> +X
    ('ML2_Hub_Gear', ['ML2_Luck0', 'ML2_LuckSign'], ROW_X, 1940.0, 90.0),              # Luck Lab stall, front -Y -> +X
    ('ML2_WheelStand', ['ML2_WheelDisc', 'ML2_Spin0', 'ML2_SpinSign'], -150.0, 1350.0, 90.0),  # front -X -> -Y (faces the belt)
]

def main():
    S = X.get_editor_subsystem(X.EditorActorSubsystem)
    A = {a.get_actor_label(): a for a in S.get_all_level_actors()}
    log = []
    for main_n, others, tx, ty, dyaw in GROUPS:
        m = A[main_n]; o = m.get_actor_location(); c, s = math.cos(math.radians(dyaw)), math.sin(math.radians(dyaw))
        for n in [main_n] + others:
            a = A.get(n)
            if not a: log.append('missing ' + n); continue
            l = a.get_actor_location(); dx, dy = l.x - o.x, l.y - o.y
            a.set_actor_location(X.Vector(tx + dx * c - dy * s, ty + dx * s + dy * c, l.z), False, False)
            r = a.get_actor_rotation(); a.set_actor_rotation(X.Rotator(r.roll, r.pitch, r.yaw + dyaw), False)
    A['ML2_Prop_Fountain'].set_actor_location(X.Vector(-2950.0, -1950.0, 1152.0), False, False)
    if 'ML2_Prop_Tree0' in A: S.destroy_actor(A['ML2_Prop_Tree0'])
    for n in ('ML2_Prop_Bench0', 'ML2_Prop_Bench1'):
        r = A[n].get_actor_rotation(); A[n].set_actor_rotation(X.Rotator(r.roll, r.pitch, r.yaw + 180.0), False)
    return log
