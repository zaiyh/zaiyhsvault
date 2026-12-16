import sys
from PIL import Image
d=sys.argv[1]; s=Image.new('RGB',(1280,720))
for i in range(4): s.paste(Image.open(f'{d}/T_Scare_{i+1}.png').convert('RGB').resize((640,360)),((i%2)*640,(i//2)*360))
s.save(f'{d}/sheet.png')
