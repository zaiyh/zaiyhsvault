import json
from mcp import call
ts='SolarisEditor.VerseSourceEditorSubsystem'
import time
for k in range(60):                      # autosave and other builders block the editor for a while
    r=call('call_tool',{'toolset_name':ts,'tool_name':'BuildAll','arguments':{}})
    if 'slow task' not in r: break
    time.sleep(3)
try:
    d=json.loads(r)['returnValue']; E=[x for x in d if x['severity']=='Error']; print('errors',len(E),'warnings',len(d)-len(E))
    for x in E[:8]: print(x['filePath'].split('/')[-1],x['span']['startLine']+1,x['message'][:200])
except Exception: print(r[:600])
