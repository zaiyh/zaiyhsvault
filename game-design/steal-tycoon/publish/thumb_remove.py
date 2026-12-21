X=unreal
n=0
for a in X.EditorLevelLibrary.get_all_level_actors():
    if a.get_actor_label().startswith('THUMB_'): a.destroy_actor(); n+=1
P('removed',n)
