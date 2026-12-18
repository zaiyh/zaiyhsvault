# Artwork for the station signs and trophy wall. python signs_art.py <out_dir>
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); F="C:/Windows/Fonts/"; rng=np.random.default_rng(5)
imp=lambda s: ImageFont.truetype(F+"impact.ttf",s); body=lambda s: ImageFont.truetype(F+"georgiab.ttf",s); sym=lambda s: ImageFont.truetype(F+"seguisym.ttf",s)
INK,CREAM,GOLD=(28,22,20),(226,208,170),(196,150,60)
def noise(w,h,cell,amp): return np.asarray(Image.fromarray((rng.random((h//cell+2,w//cell+2))*255).astype("uint8")).resize((w,h),Image.BICUBIC),float)/255*amp-amp/2
def age(im,k=1.0):                                       # stains, scratches, darker edges
    a=np.asarray(im,float); h,w=a.shape[:2]; n=noise(w,h,90,46*k)+noise(w,h,14,18*k)+rng.normal(0,4*k,(h,w))
    y,x=np.mgrid[0:h,0:w]; e=np.minimum.reduce([x,y,w-1-x,h-1-y])/(0.09*min(w,h)); n-=70*k*np.clip(1-e,0,1)**2
    return Image.fromarray(np.clip(a+n[...,None],0,255).astype("uint8"))
def wood(w,h):
    a=np.zeros((h,w,3))+np.array([62,40,26]); g=noise(w,h*12,60,60)[:h*12:12]; a+=g[...,None]*np.array([1,.8,.6]); a+=rng.normal(0,5,(h,w,1)); return Image.fromarray(np.clip(a,0,255).astype("uint8"))
def ctext(d,x,y,t,f,c,sh=None):
    if sh: d.text((x+sh,y+sh),t,font=f,fill=(0,0,0),anchor="mm")
    d.text((x,y),t,font=f,fill=c,anchor="mm")
def fit(t,f,size,w):
    while f(size).getlength(t)>w: size-=2
    return f(size)
W,H,PH=1024,2048,1840                                    # poster on top, wood strip for the frame below
def poster(name,title,col,skulls,rows,foot):
    im=Image.new("RGB",(W,PH),CREAM); d=ImageDraw.Draw(im)
    for m,c,t in ((26,INK,10),(48,col,6)): d.rectangle((m,m,W-m,PH-m),outline=c,width=t)
    d.rectangle((70,80,W-70,430),fill=col); d.rectangle((84,94,W-84,416),outline=CREAM,width=5)
    ctext(d,W/2,142,"BEAST TRAIN  •  NIGHT LINE",body(40),CREAM); ctext(d,W/2,285,title,fit(title,imp,230,800),CREAM,7)
    y=520
    if skulls:
        for i in range(3): ctext(d,W/2+(i-1)*190,y+25,"☠",sym(170),INK if i<skulls else (190,172,138))
        y+=165
    d.line((110,y,W-110,y),fill=INK,width=6); y+=20; step=(PH-190-y)/len(rows)
    for ic,big,small in rows:
        cy=y+step/2; d.ellipse((105,cy-72,249,cy+72),fill=col,outline=INK,width=7); ctext(d,177,cy,ic,sym(88),CREAM)
        d.text((290,cy-22 if small else cy),big,font=fit(big,imp,92,650),fill=INK,anchor="lm")
        if small: d.text((292,cy+50),small,font=fit(small,body,46,645),fill=(92,60,44),anchor="lm")
        y+=step
        if (ic,big,small)!=rows[-1]: d.line((290,y,W-110,y),fill=(170,148,112),width=3)
    d.rectangle((70,PH-165,W-70,PH-75),fill=INK); ctext(d,W/2,PH-120,foot,fit(foot,body,46,820),CREAM)
    full=Image.new("RGB",(W,H)); full.paste(age(im),(0,0)); full.paste(wood(W,H-PH),(0,PH)); full.save(f"{OUT}/T_Sign_{name}.png")
hear=("♪","HE HEARS YOU","when you sprint, jump or slide")
poster("Easy","DAY TRAIN",(38,104,58),1,[("⚑","13 STOPS","every map, his nest last"),("⌚","2+ MIN PER STOP","more on the big maps"),("♥","3 LIVES","at every stop"),("☣","SLEEPY BEAST","you can outrun him"),hear],"WALK THROUGH THIS DOOR")
poster("Medium","NIGHT TRAIN",(176,104,20),2,[("⚑","13 STOPS","every map, his nest last"),("⌚","2+ MIN PER STOP","more on the big maps"),("♥","2 LIVES","at every stop"),("☣","HUNGRY BEAST","keep something between you"),hear],"WALK THROUGH THIS DOOR")
poster("Hard","LAST TRAIN",(138,22,20),3,[("⚑","13 STOPS","every map, his nest last"),("⌚","ABOUT 2 MIN","per stop, no warnings"),("♥","1 LIFE","seeds count x3"),("☣","AS FAST AS YOU","lose him at corners"),hear],"WALK THROUGH THIS DOOR")
poster("Board","ALL ABOARD",(30,58,92),0,[("1","PICK A DOOR","Day, Night or Last Train"),("2","READ THE RULES","take all the time you need"),("3","PRESS START","the train leaves in 5 seconds")],"THE BEAST IS NEVER LATE")
poster("Rules","HOW TO PLAY",(84,36,92),0,[("E","PICK UP  •  HIDE","seeds, bottles, lockers (hold X/□ on pad)"),("✿","SEEDS TO THE HOPPER","by the train, then get back aboard"),("◉","RIGHT CLICK / LT","throw a bottle: he runs to the noise"),("☾","CROUCH","quieter, and harder for him to see"),("♪","DON'T BE LOUD","sprinting, jumping, sliding"),("▮","HIDING","click inside the GREEN"),("R","HELP IN GAME","press R (tap X/□) any time")],"SPARE SEEDS CAN SAVE A FRIEND")
ACH=[("⚑","FIRST STOP","Survive your first stop"),("♘","EASY RIDER","Win the Day Train"),("☾","NIGHT SHIFT","Win the Night Train"),("☠","LAST PASSENGER","Win the Last Train"),("♛","UNTOUCHABLE","Win without being caught"),("⚡","CLOSE CALL","Get caught and still win"),
     ("♪","QUIET FEET","A stop with no hurrying beast"),("✿","SEED POCKET","Carry 10 seeds in one run"),("⚖","SEED HOARD","Bank 50 seeds"),("⌚","TRAIN REGULAR","Survive 25 stops"),("♥","HELPING HAND","Free a caught friend"),("★","BEAST MASTER","Win all three modes")]
TW,TH,BH=4096,1024,800                                   # trophy wall: 19 m x 3.7 m; 2 rows of 6 plaques; wood strip below
im=wood(TW,BH).resize((TW,BH)); d=ImageDraw.Draw(im); cw=TW/6
d.rectangle((0,0,TW,118),fill=(70,16,16)); ctext(d,TW/2,60,"☠      HALL  OF  TROPHIES      ☠",ImageFont.truetype(F+"seguisym.ttf",84),GOLD,4)
for i,(ic,n,h) in enumerate(ACH):
    x0,y0=(i%6)*cw+34,140+(i//6)*328; x1,y1=x0+cw-68,y0+300
    d.rounded_rectangle((x0,y0,x1,y1),26,fill=(40,30,26),outline=GOLD,width=9); d.ellipse((x0+24,y0+60,x0+204,y0+240),fill=(120,84,28),outline=(236,196,104),width=9); ctext(d,x0+114,y0+148,ic,sym(116),(255,226,150),4)
    d.text((x0+226,y0+112),n,font=fit(n,imp,74,cw-68-250),fill=(244,214,140),anchor="lm")
    w=h.split(); l1=" ".join(w[:(len(w)+1)//2]); l2=" ".join(w[(len(w)+1)//2:])
    for k,l in enumerate((l1,l2)): d.text((x0+228,y0+180+k*46),l,font=fit(l,body,38,cw-68-250),fill=CREAM,anchor="lm")
full=Image.new("RGB",(TW,TH)); full.paste(age(im,.6),(0,0)); full.paste(wood(TW,TH-BH),(0,BH)); full.save(f"{OUT}/T_TrophyWall.png")
im=Image.new("RGB",(1024,1024),(150,20,18)); d=ImageDraw.Draw(im)                      # START GAME: sign on top, arrow colour in the middle, wood below
d.rectangle((0,0,1024,440),fill=(120,14,14)); d.rectangle((18,18,1006,422),outline=GOLD,width=14); ctext(d,512,220,"START GAME",fit("START GAME",imp,260,900),(255,226,150),8)
d.rectangle((0,440,1024,800),fill=(226,170,40)); im=age(im,.6); im.paste(wood(1024,224),(0,800)); im.save(f"{OUT}/T_Start.png")
s=Image.new("RGB",(5*410,740+400),"black")
for i,n in enumerate(("Easy","Medium","Hard","Board","Rules")): s.paste(Image.open(f"{OUT}/T_Sign_{n}.png").crop((0,0,W,PH)).resize((400,719)),(i*410,0))
s.paste(full.crop((0,0,TW,BH)).resize((2040,398)),(0,735)); s.save(f"{OUT}/sheet.png")
