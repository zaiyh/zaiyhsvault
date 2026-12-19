from mc import *; import base64
W={'refPath':'/501b7e32-197f-4918-85fb-e556f28c8ee5/MonsterLab.MonsterLab'}
def shot(name,loc,rot,ortho=None):
    cam={'location':loc,'rotation':rot}
    if ortho: cam.update(projectionMode='Orthographic',orthoWidth=ortho)
    r,_=post({'jsonrpc':'2.0','id':5,'method':'tools/call','params':{'name':'call_tool','arguments':{'toolset_name':'SceneCaptureToolset.SceneCaptureToolset','tool_name':'Capture','arguments':{'world':W,'camera':cam,'mode':'Lit','options':{'width':1024,'height':640}}}}},SID)
    c=[x for x in r['result']['content'] if x.get('type')=='image' or 'blob' in json.dumps(x)[:0] or x.get('data')]
    if not c: print(name,[ (x.get('type'),list(x)) for x in r['result']['content']]); return
    open(f'lab_{name}.png','wb').write(base64.b64decode(c[0]['data']))
shot('top',{'x':3600,'y':0,'z':9000},{'pitch':-90,'yaw':0,'roll':0},ortho=8800)
shot('lab',{'x':900,'y':-700,'z':2600},{'pitch':-40,'yaw':90,'roll':0})
