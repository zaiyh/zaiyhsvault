import base64, io, json
from mcp import post
from PIL import Image
p=[l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if "GrandStation_Arch_A_A_A" in l][0]
_, sid = post({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"claude-code","version":"1"}}})
post({"jsonrpc":"2.0","method":"notifications/initialized"}, sid)
def t(ts,tool,args):
    r,_=post({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"call_tool","arguments":{"toolset_name":ts,"tool_name":tool,"arguments":args}}},sid)
    for c in r.get("result",{}).get("content",[]):
        if c["type"]=="image":
            im=Image.open(io.BytesIO(base64.b64decode(c["data"]))); print(tool,im.mode,im.size,im.getextrema())
        else: print(tool,c.get("text","")[:300])
    if "error" in r: print(tool,r["error"])
print(p)
t("SemanticSearchToolset.RenderToolset","RenderAsset",{"assetPath":p})
for k in ("assetPaths","assets"):
    for v in ([p],[{"refPath":p}]): t("EditorToolset.EditorAppToolset","GetAssetThumbnails",{k:v})
