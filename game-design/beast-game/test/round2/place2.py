from ue import *
p="/RRails_Comp/SetupAssets/Maps/PPIDs/PPID_RRails_Comp_BP_GrandStation_Arch_A_A_A_4062a2f2"
def tr(ts,tool,a):
    try: print("OK ",tool,str(a)[:110],"->",str(t(ts,tool,a)[0])[:500])
    except Exception as e: print("ERR",tool,str(a)[:110],"->",str(e)[:260])
tr(LEVEL,"AddToSceneFromAsset",{"assetPath":p,"name":"TEMP_palette_0","xform":xf(0,30000,0)})
for q in ("grand station arch","stone archway","train station chandelier"):
    for cls in ("/Script/Engine.StaticMesh","/Script/Engine.Blueprint"):
        r,_=t("SemanticSearchToolset.SemanticSearchToolset","Search",{"query":q,"classFilter":[{"refPath":cls}],"pathRegexes":[],"k":6})
        print("##",q,cls); [print("   ",x["path"]["refPath"]) for x in r]
print(str(t("SemanticSearchToolset.SemanticSearchToolset","GetSupportedClasses",{})[0])[:900])
