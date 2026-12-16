from ue import *
import time
s=time.time(); r=t(LEVEL,"FindActors",{"filter":{"name":"TEMP_palette"}})[0]; print(len(r),"temp pieces in level;",round(time.time()-s,1),"s per call"); print([x.get("label") for x in r][-3:])
