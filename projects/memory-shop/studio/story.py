"""Storyboard: the middle still of every shot with its number and words, 6 across. story.py <graded> <out prefix> [per page]"""
import os,re,sys,textwrap
from PIL import Image,ImageDraw,ImageFont
d,out=sys.argv[1:3]; per=int(sys.argv[3]) if len(sys.argv)>3 else 16
c=[int(l.split()[1]) for l in open("out/memory-shop/all_cuts.txt") if l.strip()]+[2097]
line=dict(re.findall(r"^\| (s\d+) \| (.*?) \|",open("projects/memory-shop/shots.md",encoding="utf-8").read(),re.M))
have=[int(n[:4]) for n in os.listdir(d) if n[:4].isdigit()]
W,H,T=400,711,84; F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",25); C=4
for p in range(0,63,per):
    g=range(p,min(63,p+per)); im=Image.new("RGB",(C*W,-(-len(g)//C)*(H+T)),(18,18,22)); dr=ImageDraw.Draw(im)
    for i,k in enumerate(g):
        x,y=i%C*W,i//C*(H+T); m=(c[k]+(c[k+1]-1 if k<62 else 2050))//2; f=min(have,key=lambda n:abs(n-m))
        im.paste(Image.open(f"{d}/{f:04d}.jpg").convert("RGB").resize((W-6,H-6),Image.LANCZOS),(x+3,y+3))
        for j,t in enumerate(textwrap.wrap(f"{k+1}. {line[f's{k+1}']}",27)[:3]): dr.text((x+10,y+H+1+j*27),t,font=F,fill="white")
    im.save(f"{out} {p//per+1}.jpg",quality=86); print(f"{out} {p//per+1}.jpg",im.size)
