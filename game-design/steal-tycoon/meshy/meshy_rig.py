"""Meshy auto-rig (5 credits) -> rigged FBX + bundled walking FBX in meshy/rigged/<name>/.
python meshy_rig.py balance            -> prints credit balance (free)
python meshy_rig.py <model.glb> <name> [height_m]
Key: MESHY_API_KEY via meshy_gen.key(); never printed."""
import base64, json, os, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = 'https://api.meshy.ai/openapi/v1/'


def key():
    k = None
    if os.name == 'nt':
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h:
                k = winreg.QueryValueEx(h, 'MESHY_API_KEY')[0]
        except OSError:
            pass
    k = k or os.environ.get('MESHY_API_KEY')
    if not k:
        sys.exit('MESHY_API_KEY not set')
    return k


def call(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': 'Bearer ' + key(), 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f'HTTP {e.code}: {e.read().decode()[:400]}')


if sys.argv[1] == 'balance':
    print(call('balance'))
    sys.exit()
glb, name = sys.argv[1], sys.argv[2]
height = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
out = os.path.join(HERE, 'rigged', name)
os.makedirs(out, exist_ok=True)
uri = 'data:application/octet-stream;base64,' + base64.b64encode(open(glb, 'rb').read()).decode()
tid = call('rigging', {'model_url': uri, 'height_meters': height})['result']
open(os.path.join(out, 'task_id.txt'), 'w').write(tid)
print('task', tid, flush=True)
while True:
    t = call('rigging/' + tid)
    if t['status'] in ('SUCCEEDED', 'FAILED', 'CANCELED', 'EXPIRED'):
        break
    time.sleep(10)
json.dump(t, open(os.path.join(out, 'task.json'), 'w'), indent=1)
print(t['status'], 'credits', t.get('consumed_credits'), (t.get('task_error') or {}).get('message', ''))
if t['status'] == 'SUCCEEDED':
    r = t['result']
    for url, fn in ((r['rigged_character_fbx_url'], 'rigged.fbx'), (r['basic_animations']['walking_fbx_url'], 'walking.fbx'),
                    (r['basic_animations']['walking_glb_url'], 'walking.glb')):
        urllib.request.urlretrieve(url, os.path.join(out, fn))
    print('saved', out)
