from ue import *
p=[l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if "GrandStation_Arch_A_A_A" in l][0]
a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":p,"name":"TEMP_palette_0","xform":xf(0,30000,0)}); print(a)
