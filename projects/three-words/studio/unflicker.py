"""Moves faces that lie in one plane apart in a stored set (zfight_scan's own FIX mode), then scans again.   unflicker.py STREET"""
import re, sys, time; sys.path[:0] = ['library/mesh', 'scripts/roblox']; from push import find
s = find('three-words'); s.timeout = 55; n = sys.argv[1]; src = open('scripts/roblox/zfight_scan.luau', encoding='utf8').read()
fix = re.sub(r'(local\s+FIX\s*=\s*)false', r'\1true', src); assert fix != src
s.luau('for _,h in {game.ServerStorage:FindFirstChild("Hidden") or workspace,workspace} do for _,x in h:GetChildren() do if x.Name:sub(1,4)=="SET_" then x.Parent=game.ServerStorage.Worlds end end end for _,k in {"Actors","ShotProps"} do local q=workspace:FindFirstChild(k) if q then q:ClearAllChildren() end end game.ServerStorage.Worlds["SET_%s"].Parent=workspace return 1' % n)
for i in range(4):
    t = time.time(); r = s.luau(fix); print(f'pass {i+1} {time.time()-t:.0f}s', r[:170].replace('\n', ' '), flush=True)
    if ' 0 same-plane' in r: break
r = s.luau(src); print('scan', r[:170].replace('\n', ' '), r.strip().splitlines()[-1]); s.close()
