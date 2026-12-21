"""Text -> Meshy Text-to-3D (preview + 4K PBR refine) -> raw/<name>/<name>.fbx + textures. python meshy_text.py <name> "<prompt>" """
import json, os, sys, time, urllib.request, urllib.error
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meshy_gen.py')).read().split('img, name = sys.argv')[0]
exec(src)
API = 'https://api.meshy.ai/openapi/v2/text-to-3d'
name, prompt = sys.argv[1], sys.argv[2]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw', name); os.makedirs(out, exist_ok=True)
def run(body):
    try: tid = call(API, body)['result']
    except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code} {e.read()[:400]}')
    print('TASK', body['mode'], tid, flush=True)
    while True:
        t = call(API + '/' + tid)
        if t['status'] in ('SUCCEEDED', 'FAILED', 'CANCELED'): break
        time.sleep(15)
    print('STATUS', t['status'], 'credits', t.get('consumed_credits'), flush=True)
    if t['status'] != 'SUCCEEDED': sys.exit('FAILED ' + json.dumps(t.get('task_error')))
    return tid, t
pid, _ = run({'mode': 'preview', 'prompt': prompt, 'art_style': 'realistic', 'ai_model': 'latest', 'topology': 'triangle',
              'target_polycount': 300000, 'should_remesh': False})
rid, t = run({'mode': 'refine', 'preview_task_id': pid, 'enable_pbr': True, 'texture_resolution': '4k', 'ai_model': 'latest', 'texture_prompt': prompt})
files = {name + '.fbx': t['model_urls']['fbx']}
for k, u in t['texture_urls'][0].items(): files[name + ('.png' if k == 'base_color' else '_' + k + '.png')] = u
if t.get('thumbnail_url'): files['thumb_front.png'] = t['thumbnail_url']
for f, u in files.items(): urllib.request.urlretrieve(u, os.path.join(out, f))
print('DONE', name, sorted(files), flush=True)
