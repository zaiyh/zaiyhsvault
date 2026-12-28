"""Candles: build CAShots.lua = Class Photo's body helpers + face ids + shots_body.lua. usage: mkshots.py"""
import json
D = "projects/candles/studio/"
v=open('projects/class-photo/studio/V2Shots.lua',encoding='utf-8').read()
h1=v[v.index('local function clamp(x)'):v.index('local function W(x, y, z)')]; h2=v[v.index('local function key(t, k)'):v.index('---------------------------------------------------------------- actors')]
h3=v[v.index('local A = workspace:FindFirstChild("Actors")'):v.index('---------------------------------------------------------------- the class: nineteen')]
h3=h3.replace('local c = a:GetAttribute("Leg") and r[a:GetAttribute("Leg")] or r.Head','local c = r[a:GetAttribute("Leg") or a:GetAttribute("On") or "Head"]').replace('local r = CAST[who]:Clone(); r.Name = name','local r = CAST[who]:Clone(); r.Name = name; if name == "Baby" then r:ScaleTo(0.5); for _, n in { "Wear ca_party", "Hair" } do local h = r:FindFirstChild(n); if h then h:Destroy() end end end; for _, d in r:GetDescendants() do if d:IsA("BasePart") then d.Locked = true end end')
h3=h3.replace('pose(q, CF(x, z +','pose(q, CF(OX + x, z +').replace('local function walk(q, dist, w, k, o)','local function stride(q, dist, w, k, o)')
ids={}
for f in ('class-photo','candles'): ids.update({k:v_ for k,v_ in json.load(open(f'assets/roblox/talkfaces/{f}/ids.json')).items() if k.startswith(('Boy','Old','Baby','Pal','Kit'))})
e=json.load(open('assets/roblox/talkfaces/eyesdown/ids.json')); m=json.load(open('assets/roblox/talkfaces/memory-shop/ids.json'))
ids.update({k:x for k,x in e.items() if k.startswith(('Mom','Kemp'))}); ids.update(m); ids.update(json.load(open('assets/roblox/talkfaces/candles/ids.json')))   # the big-mouth faces win
F='local FACES = { '+', '.join(f'{k} = "{x}"' for k,x in sorted(ids.items()))+' }\n'
body=open(D + 'shots_body.lua',encoding='utf-8').read()
out='''-- Candles shots s1-s36 (shots.md), 30 fps. Built by studio/mkshots.py from shots_body.lua: change that, never this file.
-- Layout axes: x east, y north, z up; OX = the set's own origin (dining 100, street 300).
assert(workspace:GetAttribute("Candles"), "not Candles' own place")
local SS = game:GetService("ServerStorage"); local CAST = SS.CA_Cast; local PROPS = SS.CA_Props; local Moods = require(SS.CAMoods:Clone())
local V, C, CF, rad = Vector3.new, Color3.fromRGB, CFrame.new, math.rad
local cam = workspace.CurrentCamera; local DIN, STR, KIT = workspace.SET_DINING, workspace.SET_STREET, workspace.SET_KITCHEN; local OX = 100
'''+F+h1+'local function W(x, y, z) return V(OX + x, z, -y) end\n'+h2+h3+body
open(D+'CAShots.lua','w',encoding='utf-8',newline='\n').write(out); print(len(out))
import re; miss = set(re.findall(r'"((?:Boy|Pal|Kit|Mom|Kemp|F\d|Husband|QOldMan|QMan)_\w+)"', body)) - set(ids); assert not miss, miss
