"""Faster read (draft 13 of Mirror): cap every pause between words at KEEP seconds (longer after "…" and after key short lines),
then speed up and pitch-shift in ONE rubberband pass (2026-12-09, snow-footprints: atempo + a separate pitch pass sounded
grainy and choppy). Writes the new wav and remapped words.json.
usage: speed_up_voice.py in.wav words.json out.wav out_words.json speed keep [semitones 0]"""
import sys, json, subprocess, wave, numpy as np
src, wj, out, wout, speed, keep = sys.argv[1:7]; speed=float(speed); keep=float(keep)
semis=float(sys.argv[7]) if len(sys.argv)>7 else 0.0
sr=48000
raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True,check=True).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
J=json.load(open(wj,encoding="utf-8")); W=J["words"]
hop=sr//200; n=len(a)//hop; db=20*np.log10(np.sqrt((a[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
cuts=[]
for i in range(len(W)-1):
    e,s=W[i]["end"],W[i+1]["t"]; k=keep*(1.8 if W[i]["w"].endswith(("…","...")) or W[i]["w"] in ("didn't.","nothing.","too.","ran.") else 1.0)
    g=s-e
    if g<=k+0.03: continue
    # remove from the middle of the gap; check it is quiet
    rem=g-k; mid=(e+s)/2; c0,c1=mid-rem/2,mid+rem/2
    seg=db[int(c0*200):int(c1*200)]
    if len(seg) and seg.max()>-38:   # not silent: shrink to the quiet core
        q=np.where(seg<=-38)[0]
        if len(q)<6: continue
        c0,c1=c0+q[0]/200,c0+(q[-1]+1)/200
    cuts.append((c0,c1))
fade=int(0.008*sr); pieces=[]; pos=0
for c0,c1 in cuts:
    i0,i1=int(c0*sr),int(c1*sr); seg=a[pos:i0].copy(); seg[-fade:]*=np.linspace(1,0,fade); pieces.append(seg); pos=i1
    a[pos:pos+fade]*=np.linspace(0,1,fade)
pieces.append(a[pos:]); o=np.concatenate(pieces)
tmp=out+".tmp.wav"
w=wave.open(tmp,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",tmp,"-af",f"rubberband=tempo={speed}:pitch={2**(semis/12):.5f}:pitchq=quality:transients=mixed,volume={-1 if semis else 0}dB","-ar",str(sr),"-ac","1",out],check=True)
import os; os.remove(tmp)
def m(t):
    r=sum(min(c1,t)-c0 for c0,c1 in cuts if c0<t)
    return round((t-r)/speed,3)
for x in W: x["t"]=m(x["t"]); x["end"]=m(x["end"])
J["speech_end"]=m(J["speech_end"]); json.dump(J,open(wout,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
d=len(o)/sr/speed
print(f"{len(cuts)} pauses cut, {sum(c1-c0 for c0,c1 in cuts):.1f} s removed; {len(a)/sr:.1f} s -> {d:.1f} s; {len(W)/J['speech_end']*60:.0f} wpm")
