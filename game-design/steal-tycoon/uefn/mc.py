import json, sys, urllib.request, time
URL='http://127.0.0.1:8000/mcp'; H={'Content-Type':'application/json','Accept':'application/json, text/event-stream'}
def post(body,sid=None):
    h=dict(H,**({'Mcp-Session-Id':sid} if sid else {}))
    with urllib.request.urlopen(urllib.request.Request(URL,json.dumps(body).encode(),h),timeout=600) as r:
        sid=r.headers.get('Mcp-Session-Id') or sid; txt=r.read().decode()
    if txt.lstrip().startswith(('event','data')): txt=[l[5:] for l in txt.splitlines() if l.startswith('data:')][-1]
    return (json.loads(txt) if txt.strip() else None), sid
_,SID=post({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'cli','version':'1'}}})
post({'jsonrpc':'2.0','method':'notifications/initialized'},SID)
def call(ts,tool,args):
    for i in range(20):
        r,_=post({'jsonrpc':'2.0','id':2,'method':'tools/call','params':{'name':'call_tool','arguments':{'toolset_name':ts,'tool_name':tool,'arguments':args}}},SID)
        res=r.get('result') or r
        txt='\n'.join(c.get('text','') for c in res.get('content',[])) if isinstance(res,dict) and 'content' in res else json.dumps(res)
        if 'slow task' in txt.lower(): time.sleep(3); continue
        try:
            j=json.loads(txt); return j.get('returnValue',j) if isinstance(j,dict) else j
        except Exception: return txt
    return txt
def place(asset,name,x,y,z,yaw=0,s=(1,1,1)):
    return call('EditorToolset.LevelToolset','AddToSceneFromAsset',{'assetPath':asset,'name':name,'xform':{'translation':{'x':x,'y':y,'z':z},'rotation':{'pitch':0,'yaw':yaw,'roll':0},'scale3D':{'x':s[0],'y':s[1],'z':s[2]}}})
