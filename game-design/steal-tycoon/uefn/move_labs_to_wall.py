# 2026-12-21 (zaiyh: labs all the way back = out to the side walls). Already applied: DRY=True by default; set False only on a fresh level.
import os
X=unreal; S=X.get_editor_subsystem(X.EditorActorSubsystem)
D=1040.0; DRY=True
labsx=[(243,2357),(3443,5557),(6643,8757),(9843,11957)]
n=0; cnt={}
for a in S.get_all_level_actors():
    try: l=a.get_actor_label()
    except Exception: continue
    t=a.get_actor_location()
    if t.z<0 or abs(t.y)<=420 or abs(t.y)>3600 or l.startswith('ML2_Border') or 'SkySign' in l: continue
    if not any(x0-300<t.x<x1+300 for x0,x1 in labsx): continue
    k=l.rstrip('0123456789')[:14]; cnt[k]=cnt.get(k,0)+1; n+=1
    if not DRY:
        a.set_actor_location(X.Vector(t.x, t.y+(D if t.y>0 else -D), t.z), False, False)
P('moved' if not DRY else 'would move', n)
P(sorted(cnt.items()))
