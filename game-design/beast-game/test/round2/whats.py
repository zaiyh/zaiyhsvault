import json
from ue import *
for a in t(LEVEL,"FindActors",{"filter":{}})[0]:
    b=a["bounds"]; mn,mx=b["min"],b["max"]
    if b["isValid"] and max(abs(mn[c]) for c in "xyz")<9e5: print(a["label"][:34].ljust(34),[round(mn[c]) for c in "xyz"],[round(mx[c]) for c in "xyz"])
    else: print(a["label"][:34],"-")
P=json.load(open("palette.json"))
print("--- pivots (min corner offset from pivot) + size")
for i in (14,18,19,20,23,24,31,33,37,44,45,47,49,57,60,61,62,63,66,70,74,77,79,86,89,91): o=P[i]; print(i,o["name"][:30],"min",o["min"],"size",o["size"])
