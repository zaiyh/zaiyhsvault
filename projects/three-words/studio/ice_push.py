"""Lays the painted ice (ice_tex.py) on the stored lake: 24-stud tiles, 1024 px each, near the action; a soft copy further off so it does not shimmer.
Lives only while Studio is open, like the quilt: run again after build_world.py LAKE or a restart.   ice_push.py [out/three-words/ice]"""
import base64, sys, time; sys.path[:0] = ['library/mesh', 'scripts/roblox']; import cv2; from push import find
D = sys.argv[1] if len(sys.argv) > 1 else 'out/three-words/ice'; s = find('three-words'); s.timeout = 60; t0 = time.time()
im = cv2.imread(D + '/ice.png', 0); far = cv2.imread(D + '/far.png', 0); T = {'T00': im[:1024, :1024], 'T10': im[:1024, 1024:], 'T01': im[1024:, :1024], 'T11': im[1024:, 1024:], 'FAR': far}
s.luau('local S=game.ServerStorage local f=S:FindFirstChild("IceTex") if f then f:Destroy() end f=Instance.new("Folder") f.Name="IceTex" f.Parent=S return 1')
for n, a in T.items():
    b = base64.b64encode(a.tobytes()).decode()
    for k in range(0, len(b), 180000): s.luau(f'local v=Instance.new("StringValue") v.Name="{n}_{k // 180000:03d}" v.Value="{b[k:k + 180000]}" v.Parent=game.ServerStorage.IceTex return 1')
print('sent %.0f s' % (time.time() - t0), flush=True)
print(s.luau('''local AS,ES=game:GetService("AssetService"),game:GetService("EncodingService") local tex=game.ServerStorage.IceTex local V=Vector3.new
local k for _,p in {workspace,game.ServerStorage.Worlds,game.ServerStorage:FindFirstChild("Hidden") or workspace} do k=k or p:FindFirstChild("SET_LAKE") end local O=V(2400,0,4000)
for _,x in k:GetChildren() do if x.Name=="IceTile" then x:Destroy() end end k.Ice.Transparency=1
local K={{0,26,48,70},{.28,58,92,118},{.5,140,172,198},{.8,220,232,240},{1,240,246,252}} local ramp={} for i=0,255 do local x=i/255 local j=1 while j<4 and x>K[j+1][1] do j+=1 end local a,b=K[j],K[j+1] local u=(x-a[1])/(b[1]-a[1]) ramp[i]=bit32.bor(math.floor(a[2]+(b[2]-a[2])*u),bit32.lshift(math.floor(a[3]+(b[3]-a[3])*u),8),bit32.lshift(math.floor(a[4]+(b[4]-a[4])*u),16),0xFF000000) end
local function image(n,w) local t={} for i=0,99 do local v=tex:FindFirstChild(string.format("%s_%03d",n,i)) if not v then break end t[#t+1]=v.Value end local raw=ES:Base64Decode(buffer.fromstring(table.concat(t))) local px=buffer.create(w*w*4) for i=0,w*w-1 do buffer.writeu32(px,i*4,ramp[buffer.readu8(raw,i)]) end local im=AS:CreateEditableImage({Size=Vector2.new(w,w)}) im:WritePixelsBuffer(Vector2.zero,Vector2.new(w,w),px) return im end
local function tile(im,sz) local em=AS:CreateEditableMesh() local v,u={},{} for i,q in {{-1,-1},{1,-1},{1,1},{-1,1}} do v[i]=em:AddVertex(V(q[1]*sz/2,0,q[2]*sz/2)) u[i]=em:AddUV(Vector2.new((q[1]+1)/2,(q[2]+1)/2)) end local n=em:AddNormal(V(0,1,0)) for _,q in {{1,4,3},{1,3,2}} do local f=em:AddTriangle(v[q[1]],v[q[2]],v[q[3]]) em:SetFaceUVs(f,{u[q[1]],u[q[2]],u[q[3]]}) em:SetFaceNormals(f,{n,n,n}) end
 local p=AS:CreateMeshPartAsync(Content.fromObject(em),{CollisionFidelity=Enum.CollisionFidelity.Box}) p.TextureContent=Content.fromObject(im) p.Name="IceTile" p.Anchored=true p.CanCollide=false p.CanQuery=false p.CastShadow=false p.Material=Enum.Material.SmoothPlastic p.Color=Color3.new(1,1,1) return p end
local P={} for i=0,1 do for j=0,1 do P[i..j]=tile(image("T"..i..j,1024),24) end end local F=tile(image("FAR",512),48) local c=0
for a=-4,3 do for b=-3,3 do local X,Z=a*48+24,b*48+24 if math.abs(X)<60 and Z>-60 and Z<80 then for i=0,1 do for j=0,1 do local q=P[i..j]:Clone() q.CFrame=CFrame.new(O+V(X-12+24*i,0,Z-12+24*j)) q.Parent=k c+=1 end end else local q=F:Clone() q.CFrame=CFrame.new(O+V(X,0,Z)) q.Parent=k c+=1 end end end
return c.." tiles laid"''')); s.close(); print('%.0f s' % (time.time() - t0))
