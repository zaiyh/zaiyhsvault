"""Painted props with one colour per corner (<prop>_vc.npz: the dogs) into any open place: push_vc.py <place name> <ServerStorage folder> <prop> [<prop> ...]. Models live only while Studio is open.
The work is done by projects/pie/studio/push_vc.py, here with another place and folder."""
import sys; from pathlib import Path
F = Path(__file__).resolve().parents[2] / "projects/pie/studio/push_vc.py"; place, folder = sys.argv[1:3]; t = F.read_text(encoding="utf8"); assert t.count('find("pie")') == 1 and "PieKit" in t
t = t.replace('s = find("pie"); s.timeout = 300', f's = find("{place}"); s.timeout = 60; s.luau(\'local S = game.ServerStorage if not S:FindFirstChild("{folder}") then local f = Instance.new("Folder") f.Name = "{folder}" f.Parent = S end return 1\')').replace("SS.PieKit", f"SS.{folder}")
sys.argv = [str(F)] + sys.argv[3:]; __file__ = str(F); exec(compile(t, str(F), "exec"))
