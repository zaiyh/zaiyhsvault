"""What a saved .rbxlx really holds, read from disk in a stream: place_file.py <file>. Compare with inventory.py before closing Studio."""
import sys, xml.parsers.expat as X
st=[]; out={}; cur=None; grab=False; buf=""
def start(n,a):
    global grab,buf
    if n=="Item":
        st.append([a.get("class"),None])
        if len(st)>2:
            k=(st[0][1] or st[0][0], id(st[1])); out.setdefault(k,[st[1],0]); out[k][1]+=1
        elif len(st)==2: out[(st[0][0],id(st[1]))]=[st[1],0]
    elif n=="string" and a.get("name")=="Name" and len(st)<=2: grab=True; buf=""
def end(n):
    global grab
    if n=="Item": st.pop()
    elif grab and n=="string": st[-1][1]=buf; grab=False
def text(t):
    global buf
    if grab: buf+=t
p=X.ParserCreate(); p.StartElementHandler=start; p.EndElementHandler=end; p.CharacterDataHandler=text; p.buffer_text=True
p.ParseFile(open(sys.argv[1],"rb"))
for (r,_),(x,c) in sorted(out.items(),key=lambda q:(q[0][0],q[1][0][1] or "")):
    if r in ("ServerStorage","Workspace"): print(f"{r}/{x[1]} {x[0]}: {c} in all")
