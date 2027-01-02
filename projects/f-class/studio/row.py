"""Several stills from out/f-class/places side by side to look at once: row.py <out name> <SET_view> ..."""
import sys; from PIL import Image
a=[Image.open(f"out/f-class/places/{f}.jpg") for f in sys.argv[2:]]; h=860; a=[x.resize((round(x.width*h/x.height),h)) for x in a]; I=Image.new("RGB",(sum(x.width+6 for x in a),h)); x=0
for b in a: I.paste(b,(x,0)); x+=b.width+6
I.save(f"out/f-class/places/{sys.argv[1]}.jpg",quality=92)
