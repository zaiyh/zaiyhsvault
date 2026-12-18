"""stops/*.json (made by the map builders) -> Content/bt_stops.verse. Verse Left = -UE y."""
import glob, json, os
H=os.path.dirname(os.path.abspath(__file__)); INDOOR={"mansion","hospital","ward"}; MINI_SIZE=0.38828  # zaiyh 2026-12-18: he shrinks inside buildings; = mini_attach.json scale
ORDER=[("farm","FOGGY FARM"),("gas_station","LAST GAS"),("camp","CAMP NO-SLEEP"),("main_street","MAIN STREET"),("mansion","THE MANSION"),("snow_yard","FROZEN YARD"),("mine","THE OLD MINE"),("hospital","THE HOSPITAL"),("cemetery","GRAVEYARD"),("scrapyard","SCRAPYARD"),("carnival","DEAD CARNIVAL"),("ward","INSANE WARD"),("nest","HIS NEST")]  # zaiyh 2026-12-17: indoor maps in every pool: mansion in Easy (first 6), hospital in Medium (first 9)
# Hiding places (lockers 0 / tables 1) by map theme, cycled.
KINDS=dict(farm=[1,0],gas_station=[0,1],camp=[1,1,0],main_street=[0,1],snow_yard=[0,1],mine=[0],cemetery=[1,0],scrapyard=[0],carnival=[0,1],hospital=[0,0,1],mansion=[1,0],nest=[0,1],ward=[0,0,1])
HALF={0:(40,55),1:(57,120)}         # prop half depth / half width (cm): locker 80x110, table 114x240 with its chair
LAND=(-1150,0); NHIDE=30                  # zaiyh 2026-12-17: maps 3x, so many more places to hide
def inside(x,y,b,m): return abs(x-b[0])<b[2]+m and abs(y-b[1])<b[3]+m
def hides(d,kinds):
    """Back against a tall piece of cover, door facing out, spread out over the map (farthest-point), never near the landing."""
    cand=[]
    for b in d["cover"]:
        if b[4]<200 or max(b[2],b[3])<100: continue      # not beside a door jamb: it would stand in the doorway
        for ax,sg in ((0,1),(0,-1),(1,1),(1,-1)):
            for t in (-.5,0,.5):
                k=kinds[len(cand)%len(kinds)]; hd,hw=HALF[k]
                if ax==0: x,y,dx,dy=b[0]+sg*(b[2]+hd+15),b[1]+t*b[3],sg,0
                else: x,y,dx,dy=b[0]+t*b[2],b[1]+sg*(b[3]+hd+15),0,sg
                if not(-1100<x<7500 and -7250<y<7250) or ((x-LAND[0])**2+(y-LAND[1])**2)**.5<900: continue
                ex,ey=(hd,hw) if ax==0 else (hw,hd)                 # footprint half sizes along x / y
                if any(abs(x-c[0])<c[2]+ex+10 and abs(y-c[1])<c[3]+ey+10 for c in d["cover"]): continue
                cand.append((x,y,dx,dy,k))
    got=[]
    for hx,hy,ex,ey in d.get("houses",[])[:NHIDE//2]:          # one inside every building first, back to the north wall, facing the door side
        k=kinds[len(got)%len(kinds)]; hd,hw=HALF[k]
        if ey>hd+60 and ex>hw+60: got.append((hx,hy+ey-hd-40,0,-1,k,"in"))
    while cand and len(got)<NHIDE:
        far=lambda c: min([((c[0]-g[0])**2+(c[1]-g[1])**2)**.5 for g in got]+[((c[0]-LAND[0])**2+(c[1]-LAND[1])**2)**.5*.6])
        best=max(cand,key=far)
        if far(best)<700: break
        got.append(best); cand.remove(best)
    for i,g in enumerate(got): got[i]=g[:4]+(g[4] if len(g)>5 else kinds[i%len(kinds)],)
    return got
def nav(d):
    """The beast's route graph: waypoints pushed out of any tall cover they landed in; links as one neighbour list per node."""
    P=[list(p) for p in d.get("nav",[[],[]])[0]]; E=d.get("nav",[[],[]])[1]
    for p in P:
        for c in d["cover"]:
            if c[4]>250 and inside(p[0],p[1],c,120):
                dx,dy=p[0]-c[0],p[1]-c[1]
                if abs(dx)/max(c[2],1)>abs(dy)/max(c[3],1): p[0]=c[0]+(1 if dx>=0 else -1)*(c[2]+180)
                else: p[1]=c[1]+(1 if dy>=0 else -1)*(c[3]+180)
    pf=os.path.join(H,"stops",d.get("_key","")+"_probe.json")   # world-probed fixes from beast_fix.py (nodes on objects, links through walls)
    pr=json.load(open(pf)) if d.get("_key") and os.path.exists(pf) else {"move":{},"cut":[]}
    for i,q in pr["move"].items(): P[int(i)]=list(q)
    cut={tuple(c) for c in pr["cut"]}
    L=[[] for _ in P]
    for a,b in E:
        if (min(a,b),max(a,b)) in cut: continue
        L[a].append(b); L[b].append(a)
    return P,L
def merged(cov):
    """Wall pieces in a straight touching run become one box: fewer boxes for the beast's sight and route checks."""
    out=[]; thin=[c for c in cov if min(c[2],c[3])<=15]; rest=[c for c in cov if min(c[2],c[3])>15]
    for ax in (0,1):                                     # ax 0: thin in x, runs along y
        g={}
        for c in thin:
            if (c[2]<=15)==(ax==0): g.setdefault((round(c[ax]),c[4]),[]).append(c)
        for (k,top),cs in g.items():
            o=1-ax; cs.sort(key=lambda c:c[o]); cur=None
            for c in cs:
                lo,hi=c[o]-c[3-ax],c[o]+c[3-ax]
                if cur and lo<=cur[1]+30: cur[1]=max(cur[1],hi)
                else:
                    if cur: out.append(cur[2](cur))
                    cur=[lo,hi,lambda q,k=k,top=top,c=c,ax=ax:[k,(q[0]+q[1])/2,c[2],(q[1]-q[0])/2,top] if ax==0 else [(q[0]+q[1])/2,k,(q[1]-q[0])/2,c[3],top]]
            if cur: out.append(cur[2](cur))
    return out+rest
def measure(d,hs):
    """Share of the play area within 8 m of a hiding place; median seed -> nearest hiding place (m)."""
    near=tot=0
    for x in range(-1200,7600,400):
        for y in range(-7400,7400,400):
            tot+=1; near+=any(((x-h[0])**2+(y-h[1])**2)**.5<800 for h in hs)
    sd=sorted(min([((q[0]-h[0])**2+(q[1]-h[1])**2)**.5 for h in hs] or [9999]) for q in d["seeds"])
    return near*100//tot, sd[len(sd)//2]/100 if sd else 0
def trip(d):
    """Seconds to crouch (245 cm/s) from the landing to the nearest n of the n+4 dropped seeds and back; walls/stairs x1.4.
    Index n = seeds needed (0..9). The stop timer = this x the mode's factor (zaiyh 2026-12-18)."""
    import random, math; rnd=random.Random(7); S=[tuple(q[:2]) for q in d["seeds"]]; out=[]
    for n in range(10):
        tot=0
        for t in range(300):
            drop=rnd.sample(S,min(len(S),n+4)); at=LAND; dist=0
            for i in range(min(n,len(drop))):
                q=min(drop,key=lambda q:math.dist(at,q)); dist+=math.dist(at,q); at=q; drop.remove(q)
            tot+=(dist+math.dist(at,LAND))*1.4
        out.append(tot/300/245)
    return out
BOARD_SPOTS=[(-850,-520),(-850,520),(-700,-700),(-700,700),(-1000,-750),(-1000,750),(-550,-450),(-550,450)]
def board(d,hs):
    """Map board by the landing: first spot with nothing within its 3.4 m x 0.5 m footprint (+60 cm)."""
    for x,y in BOARD_SPOTS:
        if not any(abs(x-c[0])<c[2]+90 and abs(y-c[1])<c[3]+230 for c in d["cover"]) and not any(abs(x-h[0])<200 and abs(y-h[1])<300 for h in hs):
            return x,y
    return BOARD_SPOTS[0]
rows=[]; keys=[]
for k,title in ORDER:
    p=f"{H}/stops/{k}.json"
    if not os.path.exists(p): print("missing",k); continue
    d=json.load(open(p)); d["_key"]=k; cx,cy=d["cx"],d["cy"]; pt=lambda q:f"({cx+q[0]:.1f}, {-(cy+q[1]):.1f})"
    sdp=f"{H}/stops/{k}_seeddrop.json"                                # seeds seed_reach.py found no way to (boxed in by furniture)
    if os.path.exists(sdp): drop=json.load(open(sdp)); d["seeds"]=[q for q in d["seeds"] if [round(q[0]),round(q[1])] not in drop]
    cov=merged([c for c in d["cover"] if c[4]>=170]); print(f"COVER {title:15s} {len([c for c in d['cover'] if c[4]>=170])} -> {len(cov)} boxes")
    hs=hides(d,KINDS[k]); bx,by=board(d,hs); m=measure(d,hs); NP,NL=nav(d); print(f"NAV {title:15s} nodes {len(NP)} isolated {sum(not l for l in NL)}"); print(f"HIDE {title:15s} spots {len(hs)} lockers {sum(h[4]==0 for h in hs)} tables {sum(h[4]==1 for h in hs)} map_within_8m {m[0]}% seed_to_hide_median {m[1]:.0f} m")
    rows.append(f'''    stop_data:
        Name := "{title}"
        Centre := ({cx:.1f}, {-cy:.1f})
        Seeds := array{{{", ".join(pt(q) for q in d["seeds"])}}}
        Bottles := array{{{", ".join(pt(q) for q in d["bottles"])}}}
        Cover := array{{{", ".join(f"({cx+c[0]:.1f}, {-(cy+c[1]):.1f}, {max(c[2],20):.1f}, {max(c[3],20):.1f}, {c[4]:.1f})" for c in cov)}}}
        Hides := array{{{", ".join(f"({cx+h[0]:.1f}, {-(cy+h[1]):.1f}, {h[2]:.1f}, {-h[3]:.1f}, {h[4]:.1f})" for h in hs)}}}
        Nav := array{{{", ".join(pt(q) for q in NP)}}}
        Links := array{{{", ".join("array{"+", ".join(map(str,l))+"}" for l in NL)}}}
        Rooms := array{{{", ".join(f"({cx+h[0]:.1f}, {-(cy+h[1]):.1f}, {h[2]:.1f}, {h[3]:.1f})" for h in d.get("houses",[]))}}}
        BeastSize := {MINI_SIZE if k in INDOOR else 1.0}
        Trip := array{{{", ".join(f"{t:.1f}" for t in trip(d))}}}
        MapBoard := ({cx+bx:.1f}, {-(cy+by):.1f}, {-1150-bx:.1f}, {by:.1f})'''); keys.append(k)
open(f"{H}/../../Content/bt_stops.verse","w",encoding="utf-8",newline="\n").write('''# Generated by Saved/bt/gen_stops.py from the map builders' stops/*.json. Do not edit by hand.
# The stop maps, easiest first. Points are (Forward, Left) in cm; cover is (Forward, Left, half depth, half width, height).
stop_data := struct<computes>:
    Name:string
    Centre:tuple(float, float)
    Seeds:[]tuple(float, float)
    Bottles:[]tuple(float, float)
    Cover:[]tuple(float, float, float, float, float)
    # Hiding places: (Forward, Left, door facing Forward, door facing Left, kind 0 locker / 1 table)
    Hides:[]tuple(float, float, float, float, float)
    # The beast's route graph: waypoints (Forward, Left) and, per waypoint, the waypoints it links to.
    Nav:[]tuple(float, float)
    Links:[][]int
    # Height (cm) of each waypoint, for maps with more than one floor; empty = every waypoint on the ground.
    NavZ:[]float = array{}
    # Rooms (buildings): (Forward, Left, half depth, half width). He clears them one by one when he loses you.
    Rooms:[]tuple(float, float, float, float) = array{}
    # 1.0 = the big beast. Under 1 = the indoor mini beast (Beast/SM_MiniBeast_*, built at exactly this scale).
    BeastSize:float = 1.0
    # Crouching round trip (s) to the seeds, by seeds needed (0..9); the stop timer is this x the mode's factor.
    Trip:[]float = array{}
    # The map board by the landing: (Forward, Left) and the way its face looks (toward the landing).
    MapBoard:tuple(float, float, float, float) = (0.0, 0.0, -1.0, 0.0)

BTStops<internal>:[]stop_data = array:
'''+"\n".join(rows)+"\n"); print("stops",len(rows)); json.dump(keys,open(f"{H}/stops/order.json","w"))
