"""Concept image -> Meshy Image-to-3D (API) -> raw FBX + PBR textures in meshy/raw/<name>/.
python meshy_gen.py <concept.png or https link> <name> [texture_resolution 2k|4k, same price]
Key: MESHY_API_KEY (User env var). Never printed or written anywhere."""
import base64, json, os, sys, time, urllib.request

API = 'https://api.meshy.ai/openapi/v1/image-to-3d'


def key():
    k = None
    if os.name == 'nt':
        import winreg  # registry first: a process started before the key was re-saved inherits a stale value
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h:
                k = winreg.QueryValueEx(h, 'MESHY_API_KEY')[0]
        except OSError:
            pass
    k = k or os.environ.get('MESHY_API_KEY')
    if not k:
        sys.exit('MESHY_API_KEY not set')
    return k


def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': 'Bearer ' + key(), 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


img, name = sys.argv[1], sys.argv[2]
texres = sys.argv[3] if len(sys.argv) > 3 else '2k'
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw', name)
os.makedirs(out, exist_ok=True)
uri = img if img.startswith('https://') else 'data:image/png;base64,' + base64.b64encode(open(img, 'rb').read()).decode()
tid = call(API, {'image_url': uri, 'ai_model': 'meshy-7.1', 'geometry_resolution': '2k', 'should_texture': True,
                 'enable_pbr': True, 'texture_resolution': texres, 'target_formats': ['fbx'], 'should_remesh': False,
                 'multi_view_thumbnails': True})['result']
print('TASK', name, tid, flush=True)
while True:
    t = call(API + '/' + tid)
    print('STATUS', t['status'], t.get('progress'), 'credits', t.get('consumed_credits'), flush=True)
    if t['status'] in ('SUCCEEDED', 'FAILED', 'CANCELED'):
        break
    time.sleep(20)
if t['status'] != 'SUCCEEDED':
    sys.exit('FAILED ' + json.dumps(t.get('task_error')))
files = {name + '.fbx': t['model_urls']['fbx']}
for k, u in t['texture_urls'][0].items():
    files[name + ('.png' if k == 'base_color' else '_' + k + '.png')] = u
for k, u in (t.get('thumbnail_urls') or {}).items():
    files['thumb_' + k + '.png'] = u
for f, u in files.items():
    urllib.request.urlretrieve(u, os.path.join(out, f))
print('DONE', name, out, sorted(files))
