# Points train_test_device.EndGame at the End Game device in the level.
import unreal
acts = unreal.EditorLevelLibrary.get_all_level_actors()
dev = [a for a in acts if "train_test" in a.get_class().get_name().lower() or "train_test" in a.get_actor_label().lower()]
unreal.log("BTPY wire verse actors %s" % [(a.get_actor_label(), a.get_class().get_name()) for a in acts if "verse" in a.get_class().get_name().lower() or "train" in a.get_actor_label().lower()])
end = [a for a in acts if "EndGame" in a.get_class().get_name() or a.get_actor_label().startswith("End Game")]
unreal.log("BTPY wire dev=%s end=%s" % ([a.get_actor_label() for a in dev], [(a.get_actor_label(), a.get_class().get_name()) for a in end]))
if len(dev) == 1 and len(end) == 1:
    for name in ("EndGame", "end_game"):
        try:
            dev[0].set_editor_property(name, end[0])
            unreal.log("BTPY wire set %s -> %s" % (name, dev[0].get_editor_property(name)))
            break
        except Exception as e:
            unreal.log("BTPY wire fail %s: %s" % (name, e))
unreal.log("BTPY wire done")
