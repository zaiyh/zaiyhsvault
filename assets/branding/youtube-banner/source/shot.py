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
    for k,w,h,s in[('hero',2400,2000,8.6),('cubePlanet',1000,1000,7.6),('ringed',1400,1200,7),('rock',700,700,4.6)]:
        d=g.evaluate('a=>shot(...a)',[k,w,h,s]);im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA');print(k,im.size,im.getbbox())
        im=im.crop(im.getbbox());im.resize((im.width//2,im.height//2),Image.LANCZOS).save(k+'.png')
W=Image.new('RGB',(1700,1300),(30,16,70));x=0
for k,pos in[('hero',(0,0)),('cubePlanet',(1150,0)),('ringed',(1000,600)),('rock',(300,950))]:
    i=Image.open(k+'.png');W.paste(i,pos,i)
W.save('sheet.png')
