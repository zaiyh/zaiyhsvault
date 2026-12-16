# Mode pads: removes the old mode buttons, lines the 3 Trigger devices up on the floor between the two player spawns.
# Left to right seen from spawn: Easy, Medium, Hard. Labels them EasyPad/MediumPad/HardPad.
import unreal
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
acts = eas.get_all_level_actors()
for a in acts:
    if a.get_actor_label() in ("Button", "Button2", "Button3"):
        unreal.log("BTPY pad removing %s" % a.get_actor_label())
        eas.destroy_actor(a)
trig = [a for a in eas.get_all_level_actors() if "Trigger" in a.get_class().get_name() and "Pulse" not in a.get_class().get_name() and "Input" not in a.get_class().get_name()]
unreal.log("BTPY pad triggers %s" % [(a.get_actor_label(), a.get_class().get_name()) for a in trig])
for t, (name, x) in zip(sorted(trig, key=lambda a: a.get_actor_label()), (("EasyPad", -300.0), ("MediumPad", 0.0), ("HardPad", 300.0))):
    t.set_actor_label(name)
    t.set_actor_location(unreal.Vector(x, 450.0, 0.0), False, False)
    t.modify()
    unreal.log("BTPY pad %s -> %s" % (name, t.get_actor_location()))
unreal.log("BTPY pad done")
