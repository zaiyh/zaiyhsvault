from ue import *
A="EditorToolset.AssetToolset"
p="/RRails_Comp/SetupAssets/Maps/PPIDs/PPID_RRails_Comp_BP_GrandStation_Arch_A_A_A_4062a2f2"
def tr(ts,tool,a):
    try: v=t(ts,tool,a)[0]; print("OK ",tool,"->",str(v)[:1200]); return v
    except Exception as e: print("ERR",tool,str(a)[:90],"->",str(e)[:300])
for k in ("assetPath","path"):
    for tool in ("GetDependencies","GetAssetTags","Exists"): tr(A,tool,{k:p})
for k in ("paths","assetPaths","internalPaths"): tr(A,"GetVirtualPaths",{k:[p]})
