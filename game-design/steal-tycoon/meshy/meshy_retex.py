"""Sharper hub props (zaiyh 2026-12-21: "they look very low resolution"): Meshy Retexture at 4K on the SAME model and UVs,
styled by the model's own original front thumbnail, so the look stays and only the texture detail goes up (10 credits each).
python meshy_retex.py <name> [task_id]  -> raw/<name>/retex4k/<name>.png, _normal, _metallic, _roughness"""
import base64, json, os, sys, time, urllib.request
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meshy_gen.py')).read().split('img, name = sys.argv')[0]
exec(src)   # key() + call() from meshy_gen.py; the key is never printed
API = 'https://api.meshy.ai/openapi/v1/retexture'
name = sys.argv[1]; tid0 = sys.argv[2] if len(sys.argv) > 2 else None
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raw', name); out = os.path.join(R, 'retex4k'); os.makedirs(out, exist_ok=True)
du = lambda p, mime: f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
body = {'image_style_url': du(os.path.join(R, 'thumb_front.png'), 'image/png'), 'ai_model': 'latest', 'enable_original_uv': True,
        'enable_pbr': True, 'texture_resolution': '4k', 'target_formats': ['glb']}
if tid0: body['input_task_id'] = tid0
else: body['model_url'] = du(os.path.join(R, name + '.fbx'), 'application/octet-stream')
try:
    tid = call(API, body)['result']
except urllib.error.HTTPError as e:
    if tid0 and e.code == 404:   # original task expired: send the model itself
        body.pop('input_task_id'); body['model_url'] = du(os.path.join(R, name + '.fbx'), 'application/octet-stream'); tid = call(API, body)['result']
    else: sys.exit(f'HTTP {e.code} {e.read()[:300]}')
print('TASK', name, tid, flush=True)
while True:
    t = call(API + '/' + tid)
    if t['status'] in ('SUCCEEDED', 'FAILED', 'CANCELED'): break
    time.sleep(20)
print('STATUS', t['status'], 'credits', t.get('consumed_credits'), flush=True)
if t['status'] != 'SUCCEEDED': sys.exit('FAILED ' + json.dumps(t.get('task_error')))
for k, u in t['texture_urls'][0].items():
    urllib.request.urlretrieve(u, os.path.join(out, name + ('.png' if k == 'base_color' else '_' + k + '.png')))
print('DONE', name, sorted(os.listdir(out)), flush=True)
