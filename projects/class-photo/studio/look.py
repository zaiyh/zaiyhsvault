"""Pictures from any lens in Class Photo's place: look.py <out.jpg> "x,y,z>ax,ay,az,fov" ...  (Roblox coordinates; wide=1 env keeps the full width)"""
import os, sys
import cv2, numpy as np
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60); ims = []
try:
    assert "true" in s.luau("return tostring(workspace:GetAttribute('ClassPhoto'))"), "not Class Photo's place"
    for a in sys.argv[2:]:
        p, q = a.split(">"); *t, f = q.split(",")
        s.luau(f"local c = workspace.CurrentCamera; c.CameraType = Enum.CameraType.Scriptable; c.FieldOfView = {f}; c.CFrame = CFrame.lookAt(Vector3.new({p}), Vector3.new({','.join(t)})); task.wait(0.5)")
        im = cv2.imdecode(np.frombuffer(s.capture("look"), np.uint8), 1); h, w = im.shape[:2]
        if not os.environ.get("wide"): k = int(h * 9 / 16); im = im[:, (w - k) // 2:(w + k) // 2]
        ims.append(im)
finally:
    s.luau("workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed"); s.close()
cv2.imwrite(sys.argv[1], (np.vstack if os.environ.get("wide") else np.hstack)(ims), [1, 88])
