# Copies the in-game frames grabbed from YouTube gameplay videos into refs/maps and builds one contact sheet.
import sys, shutil, os
from PIL import Image, ImageDraw, ImageFont
SRC = sys.argv[1]
OUT = os.path.dirname(os.path.abspath(__file__))
PICKS = [
 ("01_gilla_garage","zq1qas","GILLA - parking garage"),("02_gilla_mine","y388ec","GILLA - mine tunnel"),
 ("03_gilla_pool","mtedda","GILLA - pool rooms"),("04_gilla_titanic","tqt83y","GILLA - ship stairs"),
 ("05_gilla_hotel","ubpktc","GILLA - desert hotel"),("06_grilla_rooms","n00xwi","GRILLA - office maze"),
 ("07_grilla_rooms2","mo7mpd","GRILLA - lit + dark rooms"),("08_grilla_corridor","6lwth9","GRILLA - long corridor"),
 ("09_grilla_warehouse","hyjpxz","GRILLA - warehouse"),("10_hob_stairs","n8rbpw","THE HOB - basement stairs"),
 ("11_hob_basement","y6r5do","THE HOB - flashlight only"),("12_hob_ghost","bvsi2f","THE HOB - reveal"),
 ("13_hob_wall","4dr8h5","THE HOB - figure at edge"),("14_hob_hall","ifjlul","THE HOB - dark hallway"),
 ("15_hideordie_sewer","3nvvb3","HIDE OR DIE - sewer"),("16_ski_car","vpcj0r","SKI RESORT - drive in"),
 ("17_ski_lodge","p4o71e","SKI RESORT - lodge"),("18_ski_npc","hbcinr","SKI RESORT - lodge hall + NPC"),
 ("19_doll_dolls","0k983t","DOLLHOUSE - night-vision cam"),("20_doll_altar","05r3pa","DOLLHOUSE - dressed corner"),
 ("21_animal_hall","l2hqjb","ANIMAL HOSPITAL - corridor"),("22_animal_desk","q48vx6","ANIMAL HOSPITAL - reception"),
 ("23_animal_door","yjprje","ANIMAL HOSPITAL - rooms")]
files = os.listdir(SRC); tiles=[]
for name, key, label in PICKS:
    f = next(x for x in files if x.endswith(key+".jpg"))
    dst = os.path.join(OUT, name+".jpg"); shutil.copy(os.path.join(SRC,f), dst)
    im = Image.open(dst).convert("RGB")
    im = im.crop((0, 45, im.width-8, im.height-45)) if im.height>=360 else im  # drop the letterbox bars
    im = im.resize((400, 225)); d = ImageDraw.Draw(im)
    d.rectangle((0,0,400,22), fill=(0,0,0)); d.text((6,5), label, fill=(255,230,120))
    tiles.append(im)
cols=4; rows=(len(tiles)+cols-1)//cols
sheet = Image.new("RGB",(cols*404, rows*229),(20,20,20))
for i,t in enumerate(tiles): sheet.paste(t,((i%cols)*404,(i//cols)*229))
sheet.save(os.path.join(OUT,"top_horror_maps_sheet.jpg"), quality=88)
print(len(tiles), sheet.size)
