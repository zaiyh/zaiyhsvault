X=unreal
n=0;h=0
for a in X.EditorLevelLibrary.get_all_level_actors():
    if a.get_actor_label().startswith('THUMB_'): a.destroy_actor(); n+=1
    else:
        try: bb=a.get_class().get_name()=='Device_Billboard_V2_C'
        except Exception: bb=False
        if bb: a.set_is_temporarily_hidden_in_editor(False); h+=1
P('removed',n,'unhidden',h)
