# 2026-12-21: Python edits to existing actors were never saved (no modify()), so sessions loaded the old level.
# This marks every actor modified so "save dirty" writes the editor state to disk. Run savedirty after.
X=unreal
n=0
for a in X.EditorLevelLibrary.get_all_level_actors():
    try:
        a.modify(); n+=1
        for c in a.get_components_by_class(X.SceneComponent): c.modify()
    except Exception: pass
P('marked',n)
