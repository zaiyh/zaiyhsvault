"""Build projects/shield-summon/studio/V1Shots.lua: GateStills.lua's rigs, props and weapon poses (everything above its
"sets" section) + every face id in assets/roblox/talkfaces/shield/ids.json + the V1 shot list in v1_body.lua.
usage: python projects/shield-summon/studio/build_v1.py   then record V1Shots.lua with studio_rec.py"""
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(os.path.dirname(here)))
src = open(os.path.join(here, "GateStills.lua"), encoding="utf-8-sig").read()
head = src.split("---------------------------------------------------------------- sets")[0]
ids = json.load(open(os.path.join(root, "assets/roblox/talkfaces/shield/ids.json")))
faces = "local FACES = { " + ", ".join(f'{k} = "{v}"' for k, v in sorted(ids.items())) + " }"
head, n = re.subn(r"^local FACES = \{.*\}$", lambda m: faces, head, count=1, flags=re.M)
assert n == 1, "FACES line not found"
# face(): every cast face accessory (heroes' and maids' are named differently); no emo = the face as drawn
old = head[head.index("local function face(r, who, emo)"):head.index("---------------------------------------------------------------- weapon poses")]
head = head.replace(old, '''local FACE_ACC = { ["Accessory (Face)"] = true, ["Accessory (Blue Girl)"] = true, ["Accessory (Blue Face)"] = true,
  ["Accessory (Meshes/NormalheadXXAccessory)"] = true, ["Accessory (Meshes/miyabledAccessory)"] = true }
local function face(r, who, emo)
  local id = emo and FACES[who .. "_" .. emo]
  for _, a in r:GetChildren() do
    if a:IsA("Accessory") and FACE_ACC[a.Name] then
      local h = a:FindFirstChild("Handle"); local mesh = h and h:FindFirstChildOfClass("SpecialMesh")
      local obj, prop = (h and h:IsA("MeshPart")) and h or mesh, (h and h:IsA("MeshPart")) and "TextureID" or "TextureId"
      if obj then
        local base = obj:GetAttribute("Tex0"); if not base then base = obj[prop]; obj:SetAttribute("Tex0", base) end
        obj[prop] = id or base
      end
    end
  end
end

''')
body = open(os.path.join(here, "v1_body.lua"), encoding="utf-8").read()
out = os.path.join(here, "V1Shots.lua")
open(out, "w", encoding="utf-8").write(head + body)
print("wrote", out, len(ids), "faces")
