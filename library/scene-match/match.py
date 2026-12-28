"""Scene match: build a scene in Studio, look at it beside the reference, record it, make the side-by-side.
  .venv\\Scripts\\python.exe library/scene-match/match.py --place <placeId> <step> [step ...]
Steps: props (Blender models -> json)  build (rig, models, rooms, acting)  stills  faces  record  video  off (place's own light back)
       new day, same place: build stills faces      after changing only anim.luau: stills
--scene <folder> uses another scene (default: example/, the 4 s test). Everything it writes goes to out/scene-match/<scene>/.
It only talks to the place id you give, and never saves the place. Keep the Studio window visible: a covered window gives empty frames.
The side-by-sides hold reference frames: they stay in out/ (never committed; this repo is public)."""
import argparse, glob, json, os, shutil, subprocess, sys, time
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path.insert(0, os.path.join(ROOT, "scripts", "roblox"))
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--place", type=int); ap.add_argument("--scene", default=os.path.join(H, "example")); ap.add_argument("--reference"); ap.add_argument("steps", nargs="+", choices="props build stills faces record video off".split())
W, HH = 720, 1280; CUT = "crop=trunc(ih*9/32)*2:ih"   # the middle 9:16 of the Studio view

def tool(name, *spots):
    f = shutil.which(name) or next((g for s in spots for g in sorted(glob.glob(os.path.expandvars(s), recursive=True), reverse=True)), None)
    if not f: raise SystemExit(name + " not found")
    return f

class Scene:
    def __init__(self, a):
        self.a = a; self.dir = os.path.abspath(a.scene); self.J = json.load(open(os.path.join(self.dir, "shots.json"), encoding="utf-8")); self.s = None
        self.out = os.path.join(ROOT, "out", "scene-match", os.path.basename(self.dir)); os.makedirs(self.out, exist_ok=True); self.ref = {q["shot"]: q["ref_start"] for q in self.J["shots"]}
        self.video = a.reference or os.path.join(ROOT, self.J["reference"])
    def rd(self, n): return open(os.path.join(self.dir, n), encoding="utf-8").read()
    def p(self, *n): return os.path.join(self.out, *n)
    def lua(self, c):
        if not self.s:
            if not self.a.place: raise SystemExit("give --place <placeId>, so the wrong Studio is never touched")
            from studio_mcp import Studio
            self.s = Studio(timeout=110)
            for _ in range(20):
                L = json.loads(self.s.text(self.s._rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})))["studios"]; m = [x for x in L if x.get("placeId") == self.a.place]
                if m: self.s.sid = m[0]["id"]; break
                time.sleep(1)
            else: raise SystemExit("that place is not open in Studio")
        return self.s.luau(c)
    def ff(self, *a, wait=True):
        q = subprocess.Popen([tool("ffmpeg", r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\**\ffmpeg.exe"), "-v", "error", "-y", *a])
        if wait and q.wait(): raise SystemExit("ffmpeg failed")
        return q
    def module(self, name, src):
        assert "]==]" not in src; self.lua(f'local S=game:GetService("ServerStorage") local m=S:FindFirstChild("{name}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{name}" m.Source=[==[{src}]==] m.Parent=S return 1')
    def anim(self, on=True): self.module("OldSoulsAnims", self.rd("anim.luau")); self.look(on)
    def look(self, on): self.lua(f'require(game:GetService("ServerStorage").OldSoulsAnims:Clone()).look({"true" if on else "false"}) return 1')
    def shot(self, name, i, path, rest=.25):
        self.lua(f'local m=game:GetService("ServerStorage").OldSoulsAnims shared.osa=shared.osa or {{}} if shared.osa.id~=m then shared.osa={{id=m,M=require(m:Clone())}} end shared.osa.M.pose("{name}",{i/30:.5f}) return 1')
        time.sleep(rest); b = b""
        for _ in range(5):
            b = self.s.capture()
            if b and len(b) > 5000: break
            time.sleep(.5)
        else: raise SystemExit("empty picture: is the Studio window covered or minimised?")
        open(path, "wb").write(b)   # Studio hands back JPEG whatever the name says

    def props(self):
        b = tool("blender", r"D:\tools\blender-*\blender.exe", r"C:\Program Files\Blender Foundation\*\blender.exe"); src = os.path.join(self.dir, "props.py"); src = src if os.path.exists(src) else os.path.join(H, "props.py")
        r = subprocess.run([b, "-b", "--factory-startup", "--python-exit-code", "1", "-P", src, "--", self.p("props.json")], capture_output=True, text=True)
        if r.returncode: raise SystemExit(r.stdout[-1500:] + r.stderr[-1500:])
        print(next(l for l in r.stdout.splitlines() if l.startswith("PROPS")))
    def store(self):
        D = json.load(open(self.p("props.json"))); C = []
        self.lua('local S=game:GetService("ServerStorage") for _,n in {"OldSoulsProps","OldSoulsPropsBuilt"} do local f=S:FindFirstChild(n) if f then f:Destroy() end end local f=Instance.new("Folder") f.Name="OldSoulsProps" f.Parent=S return 1')
        for p, L in D.items():
            C.append(f'local f=Instance.new("Folder") f.Name="{p}" f.Parent=R')
            for i, q in enumerate(L):
                n = f'{i:02d}_{q["name"]}'; v3 = lambda k: "Vector3.new(%s,%s,%s)" % tuple(q[k])
                C.append(f'local v=Instance.new("Folder") v.Name="{n}" v.Parent=R["{p}"] v:SetAttribute("mat","{q["mat"]}") v:SetAttribute("col",Color3.fromRGB({",".join(map(str, q["col"]))})) v:SetAttribute("tr",{q["tr"]}) v:SetAttribute("refl",{q["refl"]}) v:SetAttribute("vn",{q["vn"]}) v:SetAttribute("fn",{q["fn"]}) v:SetAttribute("k",{q["k"]!r}) v:SetAttribute("lo",{v3("lo")}) v:SetAttribute("mid",{v3("mid")})')
                C += [f'local x=Instance.new("StringValue") x.Name="{j//150000:03d}" x.Value="{q["b64"][j:j+150000]}" x.Parent=R["{p}"]["{n}"]' for j in range(0, len(q["b64"]), 150000)]
        buf = ""; send = lambda b: self.lua('local R=game:GetService("ServerStorage").OldSoulsProps ' + b + ' return 1')   # a value holds under 200,000 characters
        for c in C:
            c = "do " + c + " end "
            if buf and len(buf) + len(c) > 170000: send(buf); buf = ""
            buf += c
        send(buf); print("models stored:", len(D))
    def build(self):
        if not os.path.exists(self.p("props.json")): self.props()
        print(self.lua('return workspace:FindFirstChild("OldSoulsStudy") and "scene is there, rebuilding rooms and models" or "new scene"'))
        if self.lua('return workspace:FindFirstChild("OldSoulsStudy") and "y" or "n"').strip() == "n": self.lua(self.rd("rig.luau"))
        self.store(); self.module("OldSoulsRoom", self.rd("room.luau")); print(self.lua('return require(game:GetService("ServerStorage").OldSoulsRoom:Clone()).build()')); self.anim()

    def sheet(self, rows, name, crop=None):
        """reference on top, ours below"""
        self.anim(); jobs = []; n = len(rows); os.makedirs(self.p("st"), exist_ok=True)
        for k, r in enumerate(rows): self.shot(r[0], r[1], self.p("st", f"{name}{k}.jpg"))
        for k, r in enumerate(rows):
            z = f"scale=1080:1920:flags=lanczos,crop=560:420:{r[2]}:{r[3]}" if crop else "scale=450:800"
            jobs += [self.ff("-i", self.video, "-vf", f"select=eq(n\\,{self.ref[r[0]]+r[1]}),{z}", "-frames:v", "1", self.p("st", f"{name}{k}_o.png"), wait=False), self.ff("-i", self.p("st", f"{name}{k}.jpg"), "-vf", f"{CUT},{z}", self.p("st", f"{name}{k}_m.png"), wait=False)]
        if any(j.wait() for j in jobs): raise SystemExit("ffmpeg failed")
        f = [x for w in "om" for k in range(n) for x in ("-i", self.p("st", f"{name}{k}_{w}.png"))]; t = lambda a: "".join(f"[{i}]" for i in range(a, a+n)) + (f"hstack={n}" if n > 1 else "copy")
        self.ff(*f, "-filter_complex", f"{t(0)}[a];{t(n)}[b];[a][b]vstack", "-frames:v", "1", self.p(name + ".jpg")); print("look at", self.p(name + ".jpg"))
    def stills(self): self.sheet(self.J["stills"], "stills")
    def faces(self): self.sheet(self.J["faces"], "faces", True)
    def record(self):
        d = self.p("fr"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d); self.anim(); a = time.time(); n = 0
        for q in self.J["shots"]:
            for i in range(q["frames"]): self.shot(q["shot"], i, os.path.join(d, f"{n:04d}.jpg"), .25 if i == 0 else .06); n += 1
        print("frames", n, "in", round(time.time()-a), "s")
        if os.path.exists(os.path.join(self.dir, "clips.luau")): print(self.lua(self.rd("clips.luau")))
        self.look(False)
    def video_(self):
        E = "-c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart".split(); sel = "+".join(f"between(n\\,{q['ref_start']}\\,{q['ref_start']+q['frames']-1})" for q in self.J["shots"])
        self.ff("-framerate", "30", "-i", self.p("fr", "%04d.jpg"), "-vf", f"{CUT},scale={W}:{HH}:flags=lanczos,setsar=1", *E, self.p("copy-only.mp4"))
        self.ff("-i", self.video, "-i", self.p("copy-only.mp4"), "-filter_complex", f"[0:v]select='{sel}',setpts=N/30/TB,scale={W}:{HH}:flags=lanczos,setsar=1,pad={W+12}:{HH}:0:0:white[a];[a][1:v]hstack=shortest=1", "-an", "-r", "30", *E, self.p("side-by-side.mp4"))
        self.ff("-i", self.p("side-by-side.mp4"), "-vf", "setpts=2*PTS", "-r", "30", *E, self.p("side-by-side_half-speed.mp4")); print("made", self.p("side-by-side.mp4"))
    def off(self): self.look(False); print("the place's own light is back")

if __name__ == "__main__":
    a = ap.parse_args(); S = Scene(a)
    try:
        for x in a.steps: getattr(S, "video_" if x == "video" else x)()
    finally:
        if S.s: S.s.close()
