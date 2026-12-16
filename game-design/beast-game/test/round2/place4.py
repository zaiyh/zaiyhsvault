from ue import *
A="EditorToolset.AssetToolset"
L=[l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if "grandstation" in l.lower().split("|")[0] or "TrainStation" in l.split("|")[0]]
ex=[p for p in L if t(A,"Exists",{"path":p.split(".")[0]})[0]]
print(len(L),"station pieces,",len(ex),"exist"); print([p.split("_Comp_")[-1] for p in L if p not in ex][:12])
for i,p in enumerate(ex[:3]+[q for q in open("exists.txt").read().split("\n") if "CP_TRV_Chandelier" in q][:1]):
    for form in (p, p.split(".")[0]):
        try:
            a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":form,"name":f"TEMP_palette_{i}","xform":xf(i*1500,30000,0)})
            print("PLACED",form[-60:],a); print("   bounds",t(ACTOR,"GetActorBounds",{"actor":a})[0]); break
        except Exception as e: print("ERR",form[-70:],str(e)[:200])
