"""Probe Shots.lua in the open Studio: load it as a ModuleScript, pose the middle frame of every shot (first frame warms
OSCam), and print each shot's OSCam choice + where every head lands (% from top, % from left). No recording.
usage: python projects/eyes-down/studio/probe/v1_probe.py [frame ...]"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(here))))
sys.path.insert(0, os.path.join(root, "scripts", "roblox"))
from studio_mcp import Studio
src = open(os.path.join(here, "..", "Shots.lua"), encoding="utf-8").read()
assert "]=====]" not in src
frames = sys.argv[1:] or ["16", "55", "112", "172", "217", "270"]
lua = f'''local SS = game:GetService("ServerStorage")
local m = SS:FindFirstChild("EDShots") or Instance.new("ModuleScript"); m.Name = "EDShots"; m.Parent = SS
m.Source = [=====[{src}]=====]
local M = require(m:Clone())
local out = {{}}
for _, i in {{ {", ".join(frames)} }} do
  local ok, e = pcall(M.faces, i)
  out[#out + 1] = i .. ": " .. (ok and e or ("ERROR " .. tostring(e)))
end
out[#out + 1] = M.camlog()
return table.concat(out, "\\n")'''
s = Studio(studio_id=os.environ.get("REC_STUDIO", "f4cf2f1f-115b-4c76-bc50-bb78e3e86d65"), timeout=600)
try: print(s.luau(lua))
finally: s.close()
