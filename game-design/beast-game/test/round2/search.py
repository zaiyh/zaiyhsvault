import json, sys
from mcp import call
sys.stdout.reconfigure(encoding="utf-8")
for q in sys.argv[1:]:
    r = call("call_tool", {"toolset_name": "SemanticSearchToolset.SemanticSearchToolset", "tool_name": "Search", "arguments": {"query": q, "classFilter": [], "pathRegexes": [], "k": 10}})
    print("##", q)
    try:
        for x in json.loads(r)["returnValue"]: print("  ", x["path"]["refPath"], "|", x["class"]["refPath"].split(".")[-1], "|", (x["caption"] or "")[:90])
    except Exception: print("  ", r[:400])
