"""Painted pictures into F Class's Studio: pics_push.py name ...  (out/f-class/pics/<name>.png -> ServerStorage.Pics.<name>). setkit.luau `pic(...)` hangs them. They live only while Studio is open: run again after a restart."""
import base64, sys; from pathlib import Path; import cv2
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
for n in sys.argv[1:]:
    a = cv2.imread(str(V / f"out/f-class/pics/{n}.png"), -1); a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA if a.shape[2] == 4 else cv2.COLOR_BGR2RGB); b = base64.b64encode(a.tobytes()).decode(); C = [b[i:i + 150000] for i in range(0, len(b), 150000)]
    for t in range(4):
        try:
            s = find("f-class"); s.timeout = 20; s.luau(f'local S=game.ServerStorage local P=S:FindFirstChild("Pics") or Instance.new("Folder",S) P.Name="Pics" local o=P:FindFirstChild("{n}") if o then o:Destroy() end o=Instance.new("Folder") o.Name="{n}" o:SetAttribute("w",{a.shape[1]}) o:SetAttribute("h",{a.shape[0]}) o:SetAttribute("ch",{a.shape[2]}) o.Parent=P return 1')
            for j in range(0, len(C), 4): s.luau(f'local P=game.ServerStorage.Pics["{n}"]\n' + "\n".join(f'do local v=Instance.new("StringValue") v.Name="{j + i:03d}" v.Value="{c}" v.Parent=P end' for i, c in enumerate(C[j:j + 4])) + "\nreturn 1")
            s.close(); print("pic", n, a.shape, flush=True); break
        except Exception as e: print("again:", type(e).__name__, flush=True)
    else: sys.exit("not sent: " + n)
