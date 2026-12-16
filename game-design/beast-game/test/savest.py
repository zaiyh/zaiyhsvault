import time
from ue import *
from station import old
ok=bad=0
for a in old()+t(LEVEL,"FindActors",{"filter":{"name":"STD_"}})[0]:
    p=a["actorPath"]
    for k in range(30):
        try: t(LEVEL,"SaveActor",{"actor":p if isinstance(p,dict) else {"refPath":p}}); ok+=1; break
        except Exception as e:
            if "slow task" not in str(e) or k==29: bad+=1; print(str(e)[:200]); break
            time.sleep(1)
print("saved",ok,"failed",bad)
