"""Takes the six class photos (this year = 0, the hall's = 1..5) of the built cast on the school steps, four sharp tiles each,
ages the older ones, and uploads them.  photos.py take | photos.py upload   -> assets/roblox/class-photo/year<N>.png, ids.json"""
import functools, http.server, json, math, os, re, sys, threading
import cv2, numpy as np
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
S = "projects/class-photo/studio/"; D = os.path.abspath("assets/roblox/class-photo"); os.makedirs(D, exist_ok=True)
rd = lambda n: open(S + n + ".luau", encoding="utf-8").read(); s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=90)
W, H, EYE, AIM, TALL = 1440, 1020, np.array([400.3, 6.0, 34.0]), np.array([400.1, 4.9, -10.0]), 12.0
def basis(yaw, pitch):   # camera axes for the aim turned by yaw / pitch (radians): right, down, forward
    f = AIM - EYE; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
    f = f + r * math.tan(yaw) + u * math.tan(pitch); f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); return np.array([r, -np.cross(r, f), f])
try:
    if sys.argv[1] == "take":
        F = H / 2 / (TALL / 2 / np.linalg.norm(AIM - EYE)); K = np.array([[F, 0, W / 2], [0, F, H / 2], [0, 0, 1]]); R0 = basis(0, 0)
        for year in range(6):
            print(s.luau(f"local YEAR = {year}\n" + rd("kit") + rd("poser") + rd("photo_steps"))); out = np.zeros((H, W, 3), np.uint8)
            for yaw in (-0.068, 0.068):
                for pitch in (-0.062, 0.062):
                    R = basis(yaw, pitch); f = R[2]; e = EYE; fov = 8.6
                    s.luau(f"local c = workspace.CurrentCamera; c.CameraType = Enum.CameraType.Scriptable; c.FieldOfView = {fov}; c.CFrame = CFrame.lookAt(Vector3.new({e[0]},{e[1]},{e[2]}), Vector3.new({e[0] + f[0] * 10},{e[1] + f[1] * 10},{e[2] + f[2] * 10})); task.wait(0.35)")
                    im = cv2.imdecode(np.frombuffer(s.capture("photo"), np.uint8), 1); h, w = im.shape[:2]; g = h / 2 / math.tan(math.radians(fov / 2))
                    M = K @ R0 @ R.T @ np.linalg.inv(np.array([[g, 0, w / 2], [0, g, h / 2], [0, 0, 1]])); t = cv2.warpPerspective(im, M, (W, H), flags=cv2.INTER_CUBIC); m = cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, (W, H)) > 250; out[m] = t[m]
            print("empty pixels", int((out.max(2) == 0).sum())); a = [0, .1, .3, .5, .7, .95][year]; out = np.clip(255 * (out / 255.0) ** 0.78 * 1.12, 0, 255)   # age: paler, yellower, softer blacks; his red fades least
            x = out.astype(np.float32) / 255; sep = x.mean(2, keepdims=True) * np.array([0.62, 0.86, 1.0]) + np.array([0.06, 0.1, 0.13]); red = np.clip((x[..., 2:] - x[..., 1:2] * 1.6 - 0.1) * 5, 0, 1); k = 0.62 * a * (1 - 0.7 * red); x = x * (1 - k) + sep * k
            im = np.clip(x * 255, 0, 255).astype(np.uint8); im = cv2.copyMakeBorder(im[24:-24, 24:-24], 24, 24, 24, 24, cv2.BORDER_CONSTANT, value=(214 - 50 * a, 236 - 16 * a, 246)); cv2.imwrite(f"{D}/year{year}.png", cv2.resize(im, (1024, 725), interpolation=cv2.INTER_AREA))
        ims = [cv2.resize(cv2.imread(f"{D}/year{y}.png"), (640, 453)) for y in range(6)]; cv2.imwrite("out/class-photo/photos.jpg", np.vstack([np.hstack(ims[:2]), np.hstack(ims[2:4]), np.hstack(ims[4:])]), [1, 88])
    else:
        class Quiet(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start(); p = D + "/ids.json"; ids = json.load(open(p)) if os.path.exists(p) else {}
        for n in sys.argv[2:] or [f"year{y}" for y in range(6)]:
            t = s.text(s.call("upload_image", {"imagePaths": [f"http://127.0.0.1:{srv.server_address[1]}/{n}.png"]})); m = re.search(r"rbxassetid://(\d+)", t) or re.search(r"\b(\d{9,})\b", t); print(n, t[:160].replace("\n", " "))
            if m: ids[n] = "rbxassetid://" + m.group(1); json.dump(ids, open(p, "w"), indent=1)
        srv.shutdown()
finally:
    s.luau("workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed"); s.close()
