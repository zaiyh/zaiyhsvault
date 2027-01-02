"""The two city pictures for zaiyh, from the stills place_look.py and beside.py made."""
from PIL import Image, ImageDraw, ImageFont
D="out/f-class/places/"; L=[("day","CITY_s23"),("day, street","CITY_street"),("dawn","CDAWN_s73"),("dawn, the ring","CDAWN_s79"),("night, from the palace","CNIGHT_s104"),("night, Poppy's house","CNIGHT_lane")]
h=900; A=[(n,Image.open(D+f+".jpg")) for n,f in L]; A=[(n,a.resize((round(a.width*h/a.height),h))) for n,a in A]; w=A[0][1].width; I=Image.new("RGB",(w*3+12,(h+42)*2),(18,18,20)); d=ImageDraw.Draw(I); F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",26)
for i,(n,a) in enumerate(A): x,y=i%3*(w+6),i//3*(h+42); I.paste(a,(x,y+42)); d.text((x+10,y+7),n,fill="white",font=F)
I.save("out/f-class/F Class the new city.jpg",quality=90)
B=[Image.open(D+f"{s}_beside.jpg").convert("RGB") for s in ("CITY","CDAWN","CNIGHT")]; h=min(b.height for b in B); B=[b.resize((round(b.width*h/b.height),h)) for b in B]; I=Image.new("RGB",(sum(b.width for b in B)+20,h)); x=0
for b in B: I.paste(b,(x,0)); x+=b.width+10
I.save("out/f-class/F Class new city beside the references.jpg",quality=90)
