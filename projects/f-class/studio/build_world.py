"""Builds the sets once and keeps them in ServerStorage.Worlds for World.luau.   build_world.py [NAME ...]   One file can give several sets (a mood for each)."""
import sys; sys.path[:0] = ["library/mesh", "scripts/roblox", "projects/f-class/studio"]; from push import find; from scenes import rd
FILE = dict(HOUSE=("house", "", "HOUSE"), HALL=("hall", "", "HALL"), KDARK=("hall", "dark", "HALL"), CHAPEL=("chapel", "", "CHAPEL"), PARENTS=("parents", "", "PARENTS"), YARD=("yard", "", "YARD"), YDUSK=("yard", "dusk", "YARD"), GDAWN=("yard", "dawn", "YARD"), DUNGEON=("dungeon", "", "DUNGEON"), CITY=("town", "", "CITY"), CDAWN=("town", "dawn", "CITY"), CNIGHT=("town", "night", "CITY"), STREET=("street", "", "STREET"), OEVE=("outside", "eve", "OUTSIDE"), ONIGHT=("outside", "night", "OUTSIDE"), ORAID=("outside", "raid", "OUTSIDE"), JGARDEN=("jokes", "garden", "JGARDEN"), JPORTRAIT=("jokes", "portrait", "JPORTRAIT"), JOFFICE=("jokes", "office", "JOFFICE"), JHILL=("jokes", "hill", "JHILL"), JSKY=("jokes", "sky", "JSKY"), JTERRACE=("jokes", "terrace", "JTERRACE"), JDOGS=("jokes", "dogs", "JDOGS"))
class Link:                                                                    # Studio sometimes never answers: a fresh link and the same step again. Every step here clears its own leftovers first
    s = None
    def luau(self, code):
        for k in range(4):
            try:
                if self.s is None: self.s = find("f-class"); self.s.timeout = 20
                return self.s.luau(code)
            except Exception as e:
                if "parse" in str(e) or "AssistantCommand" in str(e) or k == 3: raise       # a fault in the code is not a stall
                print("again:", type(e).__name__, flush=True)
                try: self.s and self.s.close()
                except Exception: pass
                self.s = None
s = Link()
for n, f in dict(Strong="Strong.luau", Faces="Faces.luau", Rig="Rig.luau", Wear="Wear.luau", World="World.luau").items(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
for n in sys.argv[1:] or FILE:
    f, mood, ref = FILE[n]; t = rd(f + "_ref.luau")
    a = s.luau(f'_G.MOOD="{mood}"\n' + rd("setkit.luau") + "\n" + t)
    print(n, a[:80], "|", s.luau(f"""local SS=game.ServerStorage local T=SS:FindFirstChild("Worlds") or Instance.new("Folder",SS) T.Name="Worlds" for _,p in {{T,workspace,SS.Hidden}} do for _,o in p:GetChildren() do if o.Name=="SET_{n}" then o:Destroy() end end end
local f=workspace:FindFirstChild("REF_{ref}") or error("not built") f.Name="SET_{n}" require(SS.World:Clone()).save(f) f.Parent=T for _,h in {{SS.Hidden,workspace}} do for _,x in h:GetChildren() do if x.Name:sub(1,4)=="SET_" then x.Parent=T end end end local c=0 for _,d in f:GetDescendants() do if d:IsA("BasePart") then c+=1 end end return c.." parts" """)[:200], flush=True)
s.s.close()
