"""take.py <module file> stills shot:t shot:t ...   |  take.py <module file> rec shot:frames ..."""
import sys,time,os,subprocess; sys.path[:0]=['library/mesh','scripts/roblox']; from push import find
D='projects/monster-dad/studio/'; f,mode,*q=sys.argv[1:]; s=find('monster-dad'); L='out/monster-dad/'
def mod(n,p): s.luau('local m=game.ServerStorage:FindFirstChild("%s") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="%s" m.Source=[==[%s]==] m.Parent=game.ServerStorage return 1'%(n,n,open(D+p,encoding='utf8').read()))
if os.environ.get('SET'): print('set',s.luau(open(D+os.environ['SET'],encoding='utf8').read()))
for n,p in (('Faces','Faces.luau'),('Suit','Suit.luau'),('Mood','mood.luau'),('Rig','Rig.luau'),('Beast','Beast.luau'),('Scene',f)): mod(n,p)
if os.environ.get('CAST'): print(s.luau(open(D+'cast.luau',encoding='utf8').read()))
print('built',s.luau('_G.S=require(game.ServerStorage.Scene:Clone()) return _G.S.build()'))
def cap(n,t,p,rest):
    s.luau(f'_G.S.pose("{n}",{t:.4f}) return 1'); time.sleep(rest); b=s.capture()
    if len(b)<5000: time.sleep(.5); b=s.capture()
    open(p,'wb').write(b)
if mode!='stills': sys.exit('take.py only takes stills. Clips go through the vault recorder, after plan review, overlap_check, tech_check, shot_mix and zfight pass (scripts/hooks/rec_gate.py).')
if mode=='stills':
    s.luau('_G.S.pose("%s",0) return 1'%q[0].split(':')[0]); time.sleep(1.5); P=[]
    for i,x in enumerate(q): n,t=x.split(':'); P.append(f'{L}look/tk{i}.png'); cap(n,float(t),P[-1],.35)
    k=len(P); r=(k+3)//4; lay='|'.join(f"{i%4*400}_{i//4*711}" for i in range(k)); fl=''.join(f'[{i}]crop=trunc(ih*9/32)*2:ih,scale=400:711:flags=lanczos[v{i}];' for i in range(k))+''.join(f'[v{i}]' for i in range(k))+(f'xstack=inputs={k}:layout={lay}:fill=black' if k>1 else 'copy')
    subprocess.run(['ffmpeg','-v','error','-y',*[a for p in P for a in('-i',p)],'-filter_complex',fl,'-q:v','3',L+'look/take.jpg'],check=True)
else:
    os.makedirs(L+'fr',exist_ok=True); a=time.time(); N=0
    for x in q:
        n,k=x.split(':')
        for i in range(int(k)): cap(n,i/30,f'{L}fr/{n}_{i:03d}.jpg',.3 if i==0 else .05); N+=1
    print(N,'frames',round(time.time()-a),'s')
s.close()
