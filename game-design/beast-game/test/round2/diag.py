import time
from ue import *
for a in t(LEVEL,"FindActors",{"filter":{"name":"TEMP_palette"}})[0]:
    print("keys",list(a)[:14]) if a.get("label","").endswith("_0") else None
    for ref in (a.get("actor"),a.get("actorRef"),a.get("path")):
        if ref: t(LEVEL,"RemoveFromScene",{"actor":ref}); print("removed",a["label"]); break
def tm(n,f):
    s=time.time()
    try: r=str(f())[:110]
    except Exception as e: r="ERR "+str(e)[:160]
    print(f"{time.time()-s:6.1f}s {n}: {r}",flush=True)
tm("search",lambda:len(t("SemanticSearchToolset.SemanticSearchToolset","Search",{"query":"giant skull","classFilter":[],"pathRegexes":[],"k":6})[0]))
tm("search+regex",lambda:len(t("SemanticSearchToolset.SemanticSearchToolset","Search",{"query":"giant skull","classFilter":[],"pathRegexes":[".*PPID_.*"],"k":6})[0]))
p=[l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if "GrandStation_Wall" in l]
for q in p[:4]: tm("exists "+q[-34:],lambda:t("EditorToolset.AssetToolset","Exists",{"path":q.split(".")[0]})[0])
