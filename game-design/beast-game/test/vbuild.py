import json
from mcp import call
ts='SolarisEditor.VerseSourceEditorSubsystem'
r=call('call_tool',{'toolset_name':ts,'tool_name':'BuildAll','arguments':{}})
try:
    d=json.loads(r)['returnValue']; E=[x for x in d if x['severity']=='Error']; print('errors',len(E),'warnings',len(d)-len(E))
    for x in E[:8]: print(x['filePath'].split('/')[-1],x['span']['startLine']+1,x['message'][:200])
except Exception: print(r[:600])
