X=unreal
HIDE=False
n=0
for a in X.EditorLevelLibrary.get_all_level_actors():
    if a.get_actor_label().startswith('ML2_BeltSeg') or a.get_actor_label()=='MLM_BeltEndCap': a.set_is_temporarily_hidden_in_editor(HIDE); n+=1
P('belt',HIDE,n)
