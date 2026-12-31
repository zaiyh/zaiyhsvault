"""Makes the plain cast and the four sets in this video's own Studio, kept in ServerStorage.   build_world.py [CAST] [HOME] [PORCH] [ROOMS] [CLASS] [PARK] [SHOP] [PHOTO] [OTHER]   (none = all). Run from the vault root."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
rd = lambda f: (D / f).read_text(encoding="utf8"); s = find("three-knocks"); s.timeout = 55; want = sys.argv[1:] or ["CAST", "HOME", "PORCH", "ROOMS", "CLASS", "PARK", "SHOP", "PHOTO", "OTHER"]
for n in ("Strong", "Faces", "Rig", "World"): s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Worlds") then local f=Instance.new("Folder") f.Name="Worlds" f.Parent=S end local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(n + ".luau")}]=====] m.Parent=S return 1')
if "CAST" in want: print(s.luau(rd("cast.luau")), flush=True)
for n in want:
    if n == "CAST": continue
    print(n, s.luau(f'_G.SET="{n}"\n' + rd("setkit.luau") + "\n" + rd(n.lower() + "_ref.luau") + f'\nfor _,p in {{SS.Worlds,workspace}} do local o=p:FindFirstChild("SET_{n}") if o then o:Destroy() end end W.save(K) K.Parent=SS.Worlds return #K:GetChildren().." parts"'), flush=True)
s.close()
