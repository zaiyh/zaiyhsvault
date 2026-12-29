"""ref_frame.py <name> [set:lua;lua] cam... : build once, shoot several lenses, score, and put the first beside Old Souls. cam = x,y,z>x,y,z@fov[rROLL]"""
import sys,time,io,re,subprocess; sys.path[:0]=['library/mesh','scripts/roblox']
from push import find
from PIL import Image
a=sys.argv[2:]; pre=a.pop(0)[4:] if a[0].startswith('set:') else ''; s=find('pie'); s.timeout=120; rd=lambda f:open('projects/pie/studio/'+f,encoding='utf8').read()
for n,f in dict(Faces='Faces.luau',Rig='Rig.luau').items(): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
print(s.luau('_G.KX=nil _G.LIT=nil _G.LAMP=nil '+pre+'\n'+rd('kitchen_ref.luau'))[:600]); I=[]
for i,c in enumerate(a):
    m=re.match(r'(.+)>(.+)@([\d.]+)(?:r(-?[\d.]+))?',c)
    s.luau(f'require(game.ServerStorage.Rig:Clone()).cam(Vector3.new({m[1]})+Vector3.new(0,0,3000),Vector3.new({m[2]})+Vector3.new(0,0,3000),{m[3]},{m[4] or 0}) game.Lighting.ExposureCompensation={.28 if float(m[3])>57 else .1} return 1'); time.sleep(3 if i==0 else 1)
    im=Image.open(io.BytesIO(s.capture())).convert('RGB'); w,h=im.size; k=int(h*9/32)*2; im=im.crop(((w-k)//2,0,(w-k)//2+k,h)); im.save(f'out/pie/look/{sys.argv[1]}_{i}.png'); I.append(im)
s.close(); ref=Image.open('out/pie/cmp/table_ref.jpg').crop((0,0,540,960)); H=960; T=[ref]+[x.resize((540,960),Image.LANCZOS) for x in I]
S=Image.new('RGB',(540*len(T),H)); [S.paste(x,(540*i,0)) for i,x in enumerate(T)]; S.save(f'out/pie/look/{sys.argv[1]}.jpg',quality=92)
print(subprocess.run([sys.executable,'projects/pie/studio/ref_score.py',*[f'out/pie/look/{sys.argv[1]}_{i}.png' for i in range(len(I))]],capture_output=True,text=True).stdout)
