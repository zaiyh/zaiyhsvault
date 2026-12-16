"""place candidates in the test area, photograph each with its size, then delete them all. palette.json keeps path + bounds."""
import json, re
from PIL import Image, ImageDraw
from ue import *
A="EditorToolset.AssetToolset"; SE="SemanticSearchToolset.SemanticSearchToolset"
short=lambda p: re.sub(r"^PPID_[A-Za-z]+_?[A-Za-z]*_(?=BP_|CP_|FNEC|Apollo|Asteria|Athena)|_[0-9a-f]{8}$","",p.split(".")[-1])
want=[l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if re.search(r"GrandStation_(Wall|Pillar|Roof|Floor|Ceiling|Support|Window)|TrainStation|Outdoor_Bench_|ReceptionDesk|HangingSign|Luggage_[ABC]_",l.split("|")[0],re.I)]
for q,k in [("subway train passenger car",6),("steam locomotive train engine",6),("stone archway large",8),("castle gate door",6),("giant skull",6),("old wall clock",4),("train track straight rails",6),("torch wall sconce fire",5),("red carpet rug",4),("wooden picture frame",5)]:
    want+=[x["path"]["refPath"] for x in t(SE,"Search",{"query":q,"classFilter":[],"pathRegexes":[],"k":k*3})[0] if "PPID_" in x["path"]["refPath"]][:k]
pick={}
for p in want: pick.setdefault(short(p),p)
out=[]; i=0
for n,p in pick.items():
    try:
        if not t(A,"Exists",{"path":p.split(".")[0]})[0]: continue
        a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":p,"name":f"TEMP_palette_{i}","xform":xf((i%12)*4000,40000+(i//12)*4000,2000)}); i+=1
        b=t(ACTOR,"GetActorBounds",{"actor":a})[0]; out.append({"name":n,"path":p,"actor":a,"size":[round(b["max"][c]-b["min"][c]) for c in "xyz"],"min":[round(b["min"][c]-[((i-1)%12)*4000,40000+((i-1)//12)*4000,2000][j]) for j,c in enumerate("xyz")]})
    except Exception as e: print("skip",n,str(e)[:110],flush=True)
    if i%20==0: print("placed",i,flush=True)
S,C=230,8; sh=Image.new("RGB",(C*S,-(-len(out)//C)*(S+28)),"black"); d=ImageDraw.Draw(sh)
try:
    for j,o in enumerate(out):
        x,y=j%C*S,j//C*(S+28)
        try:
            _,im=t(RENDER,"RenderLevelActors",{"actors":[o["actor"]],"numShots":1,"render":{"resolution":256}}); sh.paste(im[0].resize((S,S)),(x,y))
        except Exception as e: print("norender",o["name"],str(e)[:100])
        d.text((x+3,y+S+1),f"{j} {o['name'][:34]}",fill="white"); d.text((x+3,y+S+13),"x".join(map(str,o["size"])),fill="yellow")
finally:
    for o in out: t(LEVEL,"RemoveFromScene",{"actor":o.pop("actor")})
for k in range(4):
    for a in t(LEVEL,"FindActors",{"filter":{"name":"TEMP_palette"}})[0][:1]: print("left over:",a.get("label"))
json.dump(out,open("palette.json","w"),indent=1); sh.save("sheet_palette.png"); print(len(out),"pieces",sh.size)
