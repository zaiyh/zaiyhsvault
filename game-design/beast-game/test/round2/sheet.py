"""contact sheet of assets matching a regex: python sheet.py out.png "regex" """
import base64, io, json, re, sys
from mcp import post
from PIL import Image, ImageDraw
out, rx = sys.argv[1], re.compile(sys.argv[2], re.I)
rows = [l.split("|") for l in open("rrails.txt", encoding="utf-8") if rx.search(l.split("|")[0].split(".")[-1])][:48]
_, sid = post({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"claude-code","version":"1"}}})
post({"jsonrpc":"2.0","method":"notifications/initialized"}, sid)
S, C = 230, 8
sheet = Image.new("RGB", (C*S, -(-len(rows)//C)*(S+16)), "black"); d = ImageDraw.Draw(sheet); bad = 0
for i, r in enumerate(rows):
    x, y = i % C * S, i // C * (S+16)
    try:
        res, _ = post({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"call_tool","arguments":{"toolset_name":"SemanticSearchToolset.RenderToolset","tool_name":"RenderAsset","arguments":{"assetPath":r[0],"render":{"resolution":256}}}}}, sid)
        im = next(c for c in res["result"]["content"] if c["type"] == "image")
        sheet.paste(Image.open(io.BytesIO(base64.b64decode(im["data"]))).convert("RGB").resize((S,S)), (x,y))
    except Exception as e:
        bad += 1
        if bad == 1: print("first failure:", repr(e), str(res)[:400])
    d.text((x+3, y+S+2), re.sub(r".*RRails_Comp_(BP_)?|_[0-9a-f]{8}$", "", r[0].split(".")[-1])[:36], fill="white")
sheet.save(out); print(len(rows), "pieces,", bad, "failed")
