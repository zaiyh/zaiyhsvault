# HUD icons (own drawings, 4x supersampled) and plates. python hud_art.py <out_dir>
import math, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
O=sys.argv[1]; os.makedirs(O,exist_ok=True); S=512
def new(): return Image.new("RGBA",(S,S),(0,0,0,0))
def shape(fn,fill,edge=(18,12,12,255),w=34):
    m=Image.new("L",(S,S),0); fn(ImageDraw.Draw(m)); e=m.filter(ImageFilter.MaxFilter(w|1)); im=new(); im.paste(edge,(0,0),e)
    g=np.linspace(1.18,.72,S)[:,None,None]; c=np.ones((S,S,3))*np.array(fill[:3])*g; f=Image.fromarray(np.clip(c,0,255).astype("uint8")).convert("RGBA"); im.paste(f,(0,0),m); return im
def save(im,n,s=128): im.resize((s,s),Image.LANCZOS).save(f"{O}/{n}.png")
def heart(d):
    P=[(256+13.2*16*math.sin(t)**3,250-13.2*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,2*math.pi,120)]; d.polygon(P,fill=255)
def shine(im,b): d=ImageDraw.Draw(im); d.ellipse(b,fill=(255,255,255,120)); return im
save(shine(shape(heart,(214,32,40)),(120,130,200,200)),"T_Heart"); save(shape(heart,(58,48,50)),"T_HeartOff")
def seed(d): d.polygon([(256+150*math.sin(t)*(0.72+0.28*math.cos(t)),268-200*math.cos(t)) for t in np.linspace(0,2*math.pi,100)],fill=255)
im=shape(seed,(255,150,30)); d=ImageDraw.Draw(im)
for k in (-60,0,60): d.line([(256,110),(256+k,290),(256+k*.4,440)],fill=(150,70,10,200),width=12)
save(shine(im,(180,160,235,240)),"T_Seed")
def bottle(d): d.rounded_rectangle((170,210,342,470),40,fill=255); d.polygon([(170,250),(225,150),(287,150),(342,250)],fill=255); d.rectangle((225,50,287,170),fill=255); d.rounded_rectangle((212,34,300,78),10,fill=255)
im=shape(bottle,(60,170,90)); d=ImageDraw.Draw(im); d.rectangle((190,300,322,400),fill=(228,214,170,255)); save(shine(im,(192,230,216,290)),"T_Bottle")
def ear(d): d.ellipse((130,60,400,340),fill=255); d.polygon([(150,240),(390,260),(300,420),(255,470),(190,450),(175,380)],fill=255)
im=shape(ear,(236,196,160)); d=ImageDraw.Draw(im); d.arc((180,110,350,300),150,400,fill=(130,80,60,255),width=26); d.arc((215,190,300,340),250,90,fill=(130,80,60,255),width=22); save(im,"T_Ear")
def eye(d): d.polygon([(30,256)]+[(30+452*k/40,256-150*math.sin(math.pi*k/40)) for k in range(41)]+[(482-452*k/40,256+150*math.sin(math.pi*k/40)) for k in range(41)],fill=255)
for n,iris,bg in (("T_EyeRed",(235,20,10),(255,236,220)),("T_EyeAmber",(240,150,10),(255,236,220))):
    im=shape(eye,bg); d=ImageDraw.Draw(im); d.ellipse((146,146,366,366),fill=iris+(255,),outline=(20,0,0,255),width=10); d.ellipse((232,160,280,352),fill=(10,0,0,255)); save(im,n)
W,H=1024,160                                             # dark riveted plate behind the top bar
a=np.zeros((H,W,4),float); r=np.random.default_rng(2).normal(0,5,(H,W)); a[...,:3]=np.array([26,20,20])+r[...,None]; a[...,3]=215
im=Image.fromarray(np.clip(a,0,255).astype("uint8"),"RGBA"); d=ImageDraw.Draw(im); d.rectangle((4,4,W-5,H-5),outline=(150,108,42,255),width=6); d.rectangle((14,14,W-15,H-15),outline=(70,50,24,255),width=2)
for x in (30,W-30):
    for y in (30,H-30): d.ellipse((x-9,y-9,x+9,y+9),fill=(196,150,70,255),outline=(60,40,16,255),width=2)
im.save(f"{O}/T_Plate.png")
sh=Image.new("RGB",(128*9,160),(70,80,110))
for i,n in enumerate(("T_Heart","T_HeartOff","T_Seed","T_Bottle","T_Ear","T_EyeRed","T_EyeAmber")): q=Image.open(f"{O}/{n}.png"); sh.paste(q,(i*130,10),q)
sh.save(f"{O}/sheet.png")
