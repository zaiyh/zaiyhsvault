from ue import *
from station import old
ok=bad=0
for a in old():
    p=a["actorPath"]
    try: t(LEVEL,"SaveActor",{"actor":p if isinstance(p,dict) else {"refPath":p}}); ok+=1
    except Exception as e:
        bad+=1
        if bad==1: print(str(e)[:300])
print("saved",ok,"failed",bad)
