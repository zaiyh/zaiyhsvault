# Read-only: where each label's text widget sits and which way it faces.
import unreal
eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in eas.get_all_level_actors():
    if a.get_actor_label().endswith("Label"):
        for c in a.get_components_by_class(unreal.SceneComponent):
            n = c.get_name()
            if "Widget" in n or "Backface" in n or "Static" in n:
                unreal.log("BTPY lab %s %s loc=%s fwd=%s hidden=%s" % (a.get_actor_label(), n, c.get_world_location(), c.get_forward_vector(), c.is_visible()))
unreal.log("BTPY lab done")
