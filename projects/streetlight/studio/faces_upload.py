"""Upload Streetlight's drawn textures (faces, the cobweb) through the Studio MCP upload_image tool and record their ids.
The tool only takes http URLs, so this serves the folder on 127.0.0.1 for as long as the upload runs.
usage: python projects/streetlight/studio/faces_upload.py Pike_tired Pike_relief ...
  -> assets/roblox/talkfaces/streetlight/ids.json  { "Pike_tired": "rbxassetid://..." }  (names already in it are skipped)"""
import os, sys, json, re, threading, functools, http.server
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
D = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "roblox", "talkfaces", "streetlight"))
IDS = os.path.join(D, "ids.json")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


if __name__ == "__main__":
    ids = json.load(open(IDS, encoding="utf-8")) if os.path.exists(IDS) else {}
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=D)); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    s = Studio(os.environ["REC_STUDIO"], timeout=300)
    try:
        for n in sys.argv[1:]:
            if n in ids: print(n, "already", ids[n]); continue
            assert os.path.exists(os.path.join(D, n + ".png")), "no " + n + ".png in " + D
            t = s.text(s.call("upload_image", {"imagePaths": ["http://127.0.0.1:%d/%s.png" % (port, n)]}))
            m = re.search(r"rbxassetid://(\d+)", t) or re.search(r"\b(\d{9,})\b", t)
            print(n, "=>", t[:300].replace("\n", " "), flush=True)
            if m: ids[n] = "rbxassetid://" + m.group(1); json.dump(ids, open(IDS, "w", encoding="utf-8"), indent=1)
    finally:
        s.close(); srv.shutdown()
