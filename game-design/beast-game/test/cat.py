"""collect full paths of the decorations into decor.json"""
import json, re
from ue import *
def s(q,k=50): return [x["path"]["refPath"] for x in t("SemanticSearchToolset.SemanticSearchToolset","Search",{"query":q,"classFilter":[],"pathRegexes":[],"k":k})[0]]
out={}
pool=set()
for q in ["spooky wooden letter "+c+" marquee lights" for c in "BEASTRINYMDUH"]: pool|=set(s(q,30))
for c in "BEASTRINYMDUHLP":
    m=sorted(p for p in pool if re.search(rf"Spooky_Letter_{c}(_[0-9a-f]{{8}})?$",p.split(".")[-1])); 
    if m: out["L_"+c]=m[0]
for key,q,rx in [("torch","wall torch fire","LightCastle_LightSource_Wall_A"),("tv","wall mounted flat screen tv","FlatScreenTVMounted_B"),("bigtv","wall mounted screen panel display","Screen_Wall"),("board","information board blue screen","InfoBoard"),("rope","red velvet rope brass stanchion","Velvet_Rope_01"),("rug","gothic red carpet floor","GothicD_CarpetFloor_01"),("streetclock","street clock black metal","Street_Clock"),("towerclock","tower clock wild west","TowerClock|BigClock_01"),("fog","atmospheric smoke machine mist","SmokeMachine_Constant"),("plant","tall potted plant","Office_Planter_D"),("kiosk","information kiosk brochures","RRails_Comp_Apollo_Commerce_InfoKiosk"),("case","trophy case glass","TrophyCase"),("boards","wooden window boards","WindowBoards_02"),("bars","iron jail bars","Bars"),("lantern","hanging lantern old","Lantern"),("red","red neon light strip","Neon|Light"),("vend","vending machine old","VendingMachine"),("skull","giant monster skull","Cattus_Skull"),("bones","pile of bones","Bone")]:
    m=[p for p in s(q) if re.search(rx,p.split(".")[-1]) and "PPID" in p]
    if m: out[key]=m[0]; print(key,[re.sub(r".*PPID_","",p) for p in m[:4]])
    else: print(key,"NONE")
for k in ("BP_Outdoor_Bench_A","BP_Commerce_Luggage_B_B","BP_Commerce_Luggage_B_C","BP_Commerce_ReceptionDesk_C","CP_Cattus_Skull_NoDestroy","BP_Commerce_HangingSign_C","Apollo_Suburban_Picture_Frame_04"):
    out[k]=next(o["path"] for o in json.load(open("palette.json")) if o["name"].startswith(k))
json.dump(out,open("decor.json","w"),indent=1); print("letters:", "".join(k[2] for k in out if k.startswith("L_")))
