"""Creator Store models by picture: top 8 per search, ranked by votes, no scripts.   store_sheet.py <sheet> "<query>" ...  -> out/three-words/store/<sheet>.jpg"""
import io,json,sys,time,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image,ImageDraw
V=Path(__file__).resolve().parents[3]; O=V/'out/three-words/store'; O.mkdir(parents=True,exist_ok=True)
def get(u):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'store-sheet'}),timeout=25).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(3*(k+1))
    raise RuntimeError('rate limited')
def find(q):
    d=json.loads(get('https://apis.roblox.com/toolbox-service/v2/assets:search?'+urllib.parse.urlencode({'searchCategoryType':'Model','query':q,'maxPageSize':50})))

    R=[]
    for x in d.get('creatorStoreAssets') or d.get('data') or []:
        a,v=x.get('asset',x),x.get('voting',{}); sc=a.get('scriptCount',0) or 0; up=v.get('upVotes',0) or 0
        if a.get('hasScripts') or sc: continue
        if a.get('objectMeshSummary',{}).get('triangles',0)<60: continue
        R.append((up*(v.get('upVotePercent',50) or 50)/100,str(a.get('id')),a.get('name','')))
    return sorted(R,key=lambda r:-r[0])[:8]   # equal votes keep the store's own order
find.shown=0
out,Q=sys.argv[1],sys.argv[2:]; rows=[find(Q[0])]+list(ThreadPoolExecutor(3).map(find,Q[1:]))
ids=[i for r in rows for _,i,_ in r]; T={}
for k in range(0,len(ids),50):
    for t in json.loads(get('https://thumbnails.roblox.com/v1/assets?'+urllib.parse.urlencode({'assetIds':','.join(ids[k:k+50]),'size':'150x150','format':'Png'})))['data']: T[str(t['targetId'])]=t.get('imageUrl')
P=dict(zip(ids,ThreadPoolExecutor(6).map(lambda i:get(T[i]) if T.get(i) else None,ids)))
S=Image.new('RGB',(1200,184*len(rows)),(40,40,40)); D=ImageDraw.Draw(S)
for r,(q,L) in enumerate(zip(Q,rows)):
    D.text((4,r*184+168),q,fill=(255,220,120))
    for c,(u,i,n) in enumerate(L):
        if P[i]: S.paste(Image.open(io.BytesIO(P[i])).convert('RGB'),(c*150,r*184))
        D.text((c*150+2,r*184+152),i,fill='white')
    print(q,'|',' ; '.join(f'{i} {n[:26]} {u:.0f}' for u,i,n in L).encode('ascii','replace').decode())
S.save(O/f'{out}.jpg',quality=85)
