# Lobby: 3 mode pads at y=450 (Easy/Medium/Hard), a START pad at y=-450 so walking to START never crosses a mode pad,
# and a billboard label floating above each pad. The text widget sits 90 deg from the actor (widget forward = actor yaw - 90),
# so actor yaw 0 faces the pad labels at the spawn and yaw 180 the START label.
import unreal
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
acts = eas.get_all_level_actors()
by = {a.get_actor_label(): a for a in acts}
if "StartPad" not in by:
    sp = eas.duplicate_actor(by["MediumPad"])
    sp.set_actor_label("StartPad")
    by["StartPad"] = sp
by["StartPad"].set_actor_location(unreal.Vector(0.0, -450.0, 0.0), False, False)
bbs = sorted([a for a in eas.get_all_level_actors() if "Billboard" in a.get_class().get_name() or a.get_actor_label().endswith("Label")], key=lambda a: a.get_actor_label())
unreal.log("BTPY lobby billboards %s" % [(a.get_actor_label(), a.get_class().get_name()) for a in bbs])
spots = (("EasyLabel", -300.0, 540.0, 0.0), ("MediumLabel", 0.0, 540.0, 0.0), ("HardLabel", 300.0, 540.0, 0.0), ("StartLabel", 0.0, -540.0, 180.0))
# Already labelled: match by name (sorting by label would swap Hard and Medium). First run: the 4 new billboards in order.
named = {a.get_actor_label(): a for a in bbs}
pairs = [(named[s[0]], s) for s in spots] if all(s[0] in named for s in spots) else list(zip(bbs, spots))
for b, (name, x, y, yaw) in pairs:
    b.set_actor_label(name)
    b.set_actor_location(unreal.Vector(x, y, 120.0), False, False)
    b.set_actor_rotation(unreal.Rotator(0.0, 0.0, yaw), False)
    b.modify()
    unreal.log("BTPY lobby %s at %s rot %s" % (name, b.get_actor_location(), b.get_actor_rotation()))
unreal.log("BTPY lobby done")
