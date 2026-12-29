"""support_check.py <scene module> <shot:frames> ...   What holds each person up, on every frame.
Feet, seat and the undersides of the legs are measured straight down to the first solid thing that is not a person, a loose scrap or something worn. The giant counts: its hand can hold someone. FLOAT: nothing within .15 studs. SUNK: more than .3 inside. Nothing found at all counts as FLOAT.
AIR names the few who are meant to be off the ground, and why; they are printed, never hidden."""
import sys,json; sys.path[:0]=['library/mesh','scripts/roblox']; from push import find
AIR={('s14','HungBody'):'hangs on its hanger',('s11','SuitDad'):'falls off the skateboard',('s16','Dad'):'hopping on his good leg',('s15','Dad'):'thrown off the sofa',('s15','Boy'):'thrown off the sofa',('s33','TinyBolt'):'a reflection in the eye',('s33','TinySuit'):'a reflection in the eye',('s34','FarSuit'):'knocked through the air',**{('s39',f'P{i}'):'cheering hops' for i in range(1,13)},('s29','FarSuit'):'footage on the big screen',('s30','NewsSuit'):'footage on the big screen',('s14','HungSuit'):'hangs on its hook',('s42','HungSuit'):'hangs on its hook'}
D='projects/monster-dad/studio/'; f,*q=sys.argv[1:]; s=find('monster-dad')
def mod(n,p): s.luau('local m=game.ServerStorage:FindFirstChild("%s") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="%s" m.Source=[==[%s]==] m.Parent=game.ServerStorage return 1'%(n,n,open(p,encoding='utf8').read()))
for n,p in (('Faces','Faces.luau'),('Suit','Suit.luau'),('Mood','mood.luau'),('Rig','Rig.luau'),('Beast','Beast.luau')): mod(n,D+p)
mod('Scene',f); s.luau('_G.S=require(game.ServerStorage.Scene:Clone()) return _G.S.build()'); bad=0
for x in q:
    n,k=x.split(':')
    r=json.loads(s.luau('''local n,k="%s",%s local P=RaycastParams.new() P.FilterType=Enum.RaycastFilterType.Exclude local out={}
for i=0,k-1 do _G.S.pose(n,i/30) local ex={} for _,m in workspace.Actors:GetChildren() do if m:FindFirstChild("Left Leg") then table.insert(ex,m) end end for _,p in workspace.ShotProps:GetDescendants() do if p:IsA("BasePart") and (p.Transparency>=1 or p.Name:find("^Paper") or p.Name:find("^Brick") or p.Name:find("^Coin") or p.Name:find("^Clod") or p.Name:find("^Crisp") or p.Name:find("^Cast") or p.Name:find("^Wrap") or p.Name:find("^Bowl") or p.Name=="Toe" or p.Name=="Oops" or p.Name=="Homework") then table.insert(ex,p) end end for _,w in {"SuitHead","LegCast","BigBowl"} do local h=workspace.ShotProps:FindFirstChild(w,true) if h then table.insert(ex,h) end end P.FilterDescendantsInstances=ex
 for _,m in workspace.Actors:GetChildren() do local T=m:FindFirstChild("Torso") local _,seen=workspace.CurrentCamera:WorldToViewportPoint(T and T.Position or Vector3.new(0,-900,0)) if T and seen and T.Position.Y>-500 then local best,on,part=1e9,"nothing","" for _,L in {"Left Leg","Right Leg","Torso"} do local p=m:FindFirstChild(L) if p then for _,a in {-.4,0,.4} do for _,b in {-.48,0,.48} do for _,c in {-.5,.5} do local w=(p.CFrame*CFrame.new(p.Size.X*a,p.Size.Y*c,p.Size.Z*b)).Position local hit=workspace:Raycast(w+Vector3.new(0,.45,0),Vector3.new(0,-40,0),P) if hit then local g=w.Y-hit.Position.Y if g<best then best=g on=hit.Instance.Name part=L end end end end end end end
  table.insert(out,{i,m.Name,best,on,part,T.Position.X,T.Position.Y,T.Position.Z}) end end end return game:GetService("HttpService"):JSONEncode(out)'''%(n,k)))
    W={}
    for a in r: W.setdefault(a[1],[]).append(a)
    for w,R in W.items():
        g=[a[2] for a in R]; mv=[sum((b[j]-a[j])**2 for j in(5,6,7))**.5 for a,b in zip(R,R[1:])]
        fl=[a[0] for a in R if a[2]>.15]; sk=[a[0] for a in R if a[2]<-.3]; why=AIR.get((n,w)); bad+=0 if why else len(fl)+len(sk)
        print(f"{n} {w:10s} gap {min(g):+.2f}..{max(g):+.2f}  float {len(fl)}/{len(R)} {fl[:1]}-{fl[-1:]}  sunk {len(sk)}  body travel {sum(mv):.1f} studs, last third {sum(mv[-len(mv)//3:]):.1f}  {'MEANT: '+why if why else ''} on {sorted(set(a[4]+'>'+a[3] for a in R))[:3]}")
print('SUPPORT:', 'PASS' if not bad else f'FAIL ({bad} person-frames)'); s.close()
