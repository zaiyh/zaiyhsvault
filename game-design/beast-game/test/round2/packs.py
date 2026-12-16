from ue import *
import collections, re
A="EditorToolset.AssetToolset"; res=collections.defaultdict(lambda:[0,0,""])
qs=["train","train car interior","station arch","stone wall","floor tile","pillar column","door","window","hanging light","lantern","bench","sign","railing","gothic castle wall","brick wall","platform","chandelier","crate barrel","clock","rails track","prefab building","gallery"]
ok=[]
for q in qs:
    for x in t("SemanticSearchToolset.SemanticSearchToolset","Search",{"query":q,"classFilter":[],"pathRegexes":[],"k":40})[0]:
        p=x["path"]["refPath"]; root=p.split("/")[1]
        try: e=t(A,"Exists",{"path":p.split(".")[0]})[0]
        except Exception: e=False
        r=res[(root,x["class"]["refPath"].split(".")[-1])]; r[0]+=1; r[1]+=bool(e)
        if e: ok.append(p); r[2]=p
for k,v in sorted(res.items(), key=lambda kv:-kv[1][1])[:40]: print(k, "found",v[0],"exists",v[1], v[2][:110])
open("exists.txt","w").write("\n".join(sorted(set(ok))))
try: print("roots:", str(t(A,"GetAssetContentRoots",{})[0])[:1500])
except Exception as e: print(e)
