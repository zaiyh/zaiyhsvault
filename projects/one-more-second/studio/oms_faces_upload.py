"""Upload the One More Second emotion faces through the Studio MCP upload_image tool and print what it returns.
The tool only takes http URLs: first serve the folder, python -m http.server 8777 --bind 127.0.0.1 --directory assets/roblox/talkfaces/oms
usage: python projects/one-more-second/studio/oms_faces_upload.py Eli_alarm Eli_strain ..."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
D = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "roblox", "talkfaces", "oms"))
s = Studio(os.environ["REC_STUDIO"], timeout=300)
for n in sys.argv[1:]:
    r = s.call("upload_image", {"imagePaths": ["http://127.0.0.1:8777/" + n + ".png"]})
    print(n, "=>", s.text(r)[:400], flush=True)
