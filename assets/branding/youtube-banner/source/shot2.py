import base64,io,http.server,threading,functools
from PIL import Image
from playwright.sync_api import sync_playwright as P
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',8123),H);threading.Thread(target=S.serve_forever,daemon=True).start()
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page()
    g.on('console',lambda m:print(m.text[:200]) if m.type=='error' else 0);g.on('pageerror',lambda e:print(e))
    g.goto('http://127.0.0.1:8123/scene.html');g.wait_for_function('window.ok',timeout=60000)
    d=g.evaluate('shot2(2800,2400,9.5,38)');im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA');print(im.getbbox())
    im=im.crop(im.getbbox());im=im.resize((im.width//2,im.height//2),Image.LANCZOS);im.save('hero2.png');print(im.size)
    W=Image.new('RGB',im.size,(60,40,110));W.paste(im,(0,0),im);W.save('sheet.png')
