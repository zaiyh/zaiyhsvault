"""Faster read (draft 13 of Mirror): cap every pause between words at KEEP seconds (longer after "…" and after key short lines), then speed up with atempo (pitch kept).
Writes the new wav and remapped words.json. usage: speedup.py in.wav words.json out.wav out_words.json speed keep"""
import sys, json, subprocess, wave, numpy as np
src, wj, out, wout, speed, keep = sys.argv[1:7]; speed=float(speed); keep=float(keep)
LEAD=float(sys.argv[7]) if len(sys.argv)>7 else 0.3   # silence before the first word in the output (zaiyh: the first word "In" sounded cut short at 0.00 s)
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
    # cut only inside true silence (zaiyh 2026-12-10: "a word cut short"): the old -38 dB test cut into soft word endings
    # (the m of "kingdom", the s of "since"). Take the longest run below -50 dB in the gap, keep 40 ms of it on each side.
    rem=g-k; i0,i1=int(e*200),int(s*200); q=db[i0:i1]<=-50
    best=(0,0); r0=None
    for j,v in enumerate(list(q)+[False]):
        if v and r0 is None: r0=j
        if not v and r0 is not None:
            if j-r0>best[1]-best[0]: best=(r0,j)
            r0=None
    q0,q1=(i0+best[0])/200+0.04,(i0+best[1])/200-0.04
    if q1-q0<0.03: continue
    rem=min(rem,q1-q0); mid=(q0+q1)/2; c0,c1=mid-rem/2,mid+rem/2
    cuts.append((c0,c1))
fade=int(0.008*sr); pieces=[]; pos=0
for c0,c1 in cuts:
    i0,i1=int(c0*sr),int(c1*sr); seg=a[pos:i0].copy(); seg[-fade:]*=np.linspace(1,0,fade); pieces.append(seg); pos=i1
    a[pos:pos+fade]*=np.linspace(0,1,fade)
pieces.append(a[pos:]); o=np.concatenate(pieces)
tmp=out+".tmp.wav"
# clean-up (zaiyh 2026-12-10, "fix the imperfections"): adeclick removes mouth clicks/pops, highpass cuts rumble below 70 Hz,
# rubberband stretches with formants kept and crisp transients (atempo at 1.5x warbled and smeared consonants), deesser tames
# the hiss the speed-up brings out. Same tempo, so the timings (and words.json) are unchanged.
AF="adeclick=w=55:o=75,highpass=f=70,rubberband=tempo={speed}:transients=crisp:detector=compound:phase=laminar:window=standard:formant=preserved:pitchq=quality,deesser=i=0.35,atrim=start={trim},asetpts=N/SR/TB"   # trim = the 0.3 s lead-in after the speed-up
w=wave.open(tmp,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(np.concatenate([np.zeros(int(0.6*sr),np.float32),o]),-1,1)*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",tmp,"-af",AF.format(speed=speed,trim=0.6/speed-LEAD),"-ar",str(sr),"-ac","1",out],check=True)
import os; os.remove(tmp)
def m(t):
    r=sum(min(c1,t)-c0 for c0,c1 in cuts if c0<t)
    return round((t-r)/speed+LEAD,3)
for x in W: x["t"]=m(x["t"]); x["end"]=m(x["end"])
J["speech_end"]=m(J["speech_end"]); json.dump(J,open(wout,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
d=len(o)/sr/speed+LEAD
print(f"{len(cuts)} pauses cut, {sum(c1-c0 for c0,c1 in cuts):.1f} s removed; {len(a)/sr:.1f} s -> {d:.1f} s; {len(W)/J['speech_end']*60:.0f} wpm")
