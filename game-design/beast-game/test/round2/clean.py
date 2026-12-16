from ue import *
L=t(LEVEL,"FindActors",{"filter":{"name":"TEMP_palette"}})[0]
for a in L:
    p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
print("removed",len(L),"left",len(t(LEVEL,"FindActors",{"filter":{"name":"TEMP_palette"}})[0]))
