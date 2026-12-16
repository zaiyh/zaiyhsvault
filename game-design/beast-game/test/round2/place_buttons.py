# Chest height (spawn point is ~90 cm up, +30 = ~1.2 m off the floor) so the third-person aim lands on them. Lines up the Easy/Medium/Hard buttons 4 m in front of the player spawn pad, facing it (left to right: Easy, Medium, Hard).
import unreal, math
acts = unreal.EditorLevelLibrary.get_all_level_actors()
spawn = [a for a in acts if "PlayerSpawn" in a.get_class().get_name() or "Spawn_Pad" in a.get_class().get_name() or "PlayerStart" in a.get_class().get_name()]
unreal.log("BTPY btn spawns %s" % [(a.get_actor_label(), a.get_class().get_name(), str(a.get_actor_location())) for a in spawn])
btn = {a.get_actor_label(): a for a in acts if a.get_actor_label() in ("Button", "Button2", "Button3")}
unreal.log("BTPY btn found %s" % sorted(btn))
if spawn and len(btn) == 3:
    s = spawn[0]
    p = s.get_actor_location(); yaw = s.get_actor_rotation().yaw
    f = unreal.Vector(math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0)
    r = unreal.Vector(-f.y, f.x, 0)
    for i, name in enumerate(("Button", "Button2", "Button3")):
        off = (i - 1) * 250.0
        loc = unreal.Vector(p.x + f.x * 400 + r.x * off, p.y + f.y * 400 + r.y * off, p.z + 30.0)
        btn[name].set_actor_location(loc, False, False)
        btn[name].set_actor_rotation(unreal.Rotator(0, 0, yaw + 180), False)
        unreal.log("BTPY btn %s -> %s" % (name, loc))
unreal.log("BTPY btn done")
