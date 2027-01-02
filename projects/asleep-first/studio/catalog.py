"""Search the Roblox catalog from INSIDE Studio and look at the results on a board there; nothing is saved to the computer but our own picture.
catalog.py <name> <Shirt|Pants|HairAccessory|Hat|...> "query" ["query" ...]   -> out/asleep-first/look/cat_<name>.jpg, 12 per query, ids under the pictures.   catalog.py <name> ids 123,456,..  shows given ids"""
import io, sys, time; from pathlib import Path; sys.stdout.reconfigure(errors="replace")
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from PIL import Image; from push import find
name, kind, qs = sys.argv[1], sys.argv[2], sys.argv[3:]; s = find("asleep-first"); s.timeout = 50; rows = []
for q in qs:
    if kind == "ids": L = [(x, "") for x in q.split(",")]
    else:
        r = s.luau(f'''local p=CatalogSearchParams.new() p.SearchKeyword="{q}" p.AssetTypes={{Enum.AvatarAssetType.{kind}}} local ok,r=pcall(function() local t={{}} for _,x in game:GetService("AvatarEditorService"):SearchCatalog(p):GetCurrentPage() do table.insert(t,x.Id.."|"..x.Name:gsub("[\\n|]"," ")) end return table.concat(t,"\\n") end) return ok and r or "0|"..tostring(r)''')
        L = [tuple(x.split("|", 1)) for x in r.split("\n") if "|" in x][:24]
    for i in range(0, len(L), 12): rows.append((q, L[i:i + 12]))
    print(q, "; ".join(f"{a} {b[:38]}" for a, b in L), flush=True)
lab = ";".join("{" + ",".join(f'"{i}"' for i, _ in L) + "}" for _, L in rows); n = len(rows); H = n * 180
s.luau(f'''local o=workspace:FindFirstChild("Board") if o then o:Destroy() end local b=Instance.new("Part") b.Name="Board" b.Anchored=true b.Size=Vector3.new(18,{H/100},.1) b.CFrame=CFrame.new(3000,500,0)*CFrame.Angles(0,math.pi,0) b.Parent=workspace local g=Instance.new("SurfaceGui") g.Face=Enum.NormalId.Front g.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize g.CanvasSize=Vector2.new(1800,{H}) g.LightInfluence=0 g.Brightness=1 g.Parent=b local f=Instance.new("Frame") f.Size=UDim2.fromScale(1,1) f.BackgroundColor3=Color3.fromRGB(205,205,205) f.Parent=g
for r,L in {{{lab}}} do for c,id in L do local i=Instance.new("ImageLabel") i.BackgroundTransparency=1 i.Size=UDim2.fromOffset(150,150) i.Position=UDim2.fromOffset((c-1)*150,(r-1)*180) i.Image="rbxthumb://type=Asset&id="..id.."&w=150&h=150" i.Parent=f local t=Instance.new("TextLabel") t.Size=UDim2.fromOffset(148,26) t.Position=UDim2.fromOffset((c-1)*150,(r-1)*180+151) t.Text=id t.TextSize=17 t.Font=Enum.Font.SourceSansBold t.BackgroundColor3=Color3.new(1,1,1) t.Parent=f end end
if _G.HOLD then _G.HOLD:Disconnect() end for _,x in game.Lighting:GetChildren() do if x:IsA("PostEffect") then x.Enabled=false end end local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=30 local vs=c.ViewportSize local h=math.max({H/100},18*vs.Y/vs.X) c.CFrame=CFrame.lookAt(Vector3.new(3000,500,h/2/math.tan(math.rad(15))+.1),Vector3.new(3000,500,0)) c.Focus=CFrame.new(3000,500,0) return 1''')
time.sleep(5); s.capture(); time.sleep(1); im = Image.open(io.BytesIO(s.capture())).convert("RGB")
s.luau('workspace.Board:Destroy() for _,x in game.Lighting:GetChildren() do if x:IsA("PostEffect") then x.Enabled=true end end return 1'); s.close()
k = min(im.width / 18, im.height / (H / 100)); w, h = int(18 * k), int(H / 100 * k); im = im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width + w) // 2, (im.height + h) // 2)); print(im.size); im.save(V / f"out/asleep-first/look/cat_{name}.jpg", quality=90)
