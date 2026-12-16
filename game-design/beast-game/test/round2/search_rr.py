import json, re, sys
from mcp import call
sys.stdout.reconfigure(encoding="utf-8")
seen = {}
for q in ["grand station wall","grand station arch","station floor tile","station roof","station column pillar","station door","station window","station clock","station stairs","station bench","train car","train engine locomotive","station sign","chandelier lamp","station ticket counter","prefab station building","station ceiling","railing","luggage"]:
    r = call("call_tool", {"toolset_name": "SemanticSearchToolset.SemanticSearchToolset", "tool_name": "Search", "arguments": {"query": q, "classFilter": [], "pathRegexes": ["^/RRails_Comp/.*"], "k": 40}})
    try:
        for x in json.loads(r)["returnValue"]: seen[x["path"]["refPath"]] = (x["class"]["refPath"].split(".")[-1], x["caption"] or "")
    except Exception: print(q, r[:200])
with open("rrails.txt", "w", encoding="utf-8") as f:
    for k in sorted(seen): f.write(f"{k}|{seen[k][0]}|{seen[k][1]}\n")
print(len(seen))
for k in sorted(seen): print(re.sub(r"_[0-9a-f]{8}$", "", k.split(".")[-1]).replace("PPID_RRails_Comp_",""), "|", seen[k][1][:70])
