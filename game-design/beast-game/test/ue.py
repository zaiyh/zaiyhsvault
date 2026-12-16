"""one MCP session, reused. from ue import t; t(toolset, tool, args) -> (json value or text, [PIL images])"""
import base64, io, json, time
from mcp import post
_, SID = post({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"claude-code","version":"1"}}})
post({"jsonrpc":"2.0","method":"notifications/initialized"}, SID)
LEVEL, ACTOR, RENDER = "EditorToolset.LevelToolset", "EditorToolset.ActorToolset", "SemanticSearchToolset.RenderToolset"
def _t(ts, tool, args):
    r, _ = post({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"call_tool","arguments":{"toolset_name":ts,"tool_name":tool,"arguments":args}}}, SID)
    if "error" in r: raise RuntimeError(str(r["error"])[:500])
    imgs, txt = [], ""
    for c in r["result"]["content"]:
        if c["type"] == "image":
            from PIL import Image
            imgs.append(Image.open(io.BytesIO(base64.b64decode(c["data"]))).convert("RGB"))
        else: txt += c.get("text", "")
    if r["result"].get("isError"): raise RuntimeError(f"{tool}: {txt[:500]}")
    try: txt = json.loads(txt); txt = txt.get("returnValue", txt) if isinstance(txt, dict) else txt
    except ValueError: pass
    return txt, imgs
def t(ts, tool, args):
    for k in range(90):                                 # autosave blocks the editor for a while: wait it out
        try: return _t(ts, tool, args)
        except RuntimeError as e:
            if "slow task" not in str(e) or k == 89: raise
            time.sleep(1)
def xf(x, y, z, yaw=0, s=1):
    s = s if isinstance(s, (list, tuple)) else (s, s, s)
    return {"translation":{"x":x,"y":y,"z":z},"rotation":{"pitch":0,"yaw":yaw,"roll":0},"scale3D":{"x":s[0],"y":s[1],"z":s[2]}}
