import time
from ue import *
from station import old
import os
DONE=set(open('saved_ok.txt').read().split()) if os.path.exists('saved_ok.txt') else set()   # labels are unique per build, so reruns resume
log=open('saved_ok.txt','a')
ok=bad=0
for a in old()+t(LEVEL,"FindActors",{"filter":{"name":"STD_"}})[0]+t(LEVEL,"FindActors",{"filter":{"name":"STL_"}})[0]:
    p=a["actorPath"]; key=str(a.get('guid'))
    if key in DONE: continue
    for k in range(30):
        try: t(LEVEL,"SaveActor",{"actor":p if isinstance(p,dict) else {"refPath":p}}); ok+=1; log.write(key+'\n'); log.flush(); break
        except Exception as e:
            if "slow task" not in str(e) or k==29: bad+=1; print(str(e)[:200]); break
            time.sleep(1)
print("saved",ok,"failed",bad)
