"""How far each door knock is above the music on a phone speaker (stems in out/three-knocks/full/mix). Run from the repo root."""
import numpy as np,subprocess,imageio_ffmpeg,sys
def rd(p,hp=True): return np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',p]+(['-af','highpass=f=350'] if hp else [])+['-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,'<i2').astype(float)/32768
b='out/three-knocks/full/mix/m_'; m,f=rd(b+'music.wav'),rd(b+'fx.wav'); db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-6)
sys.path.insert(0,'projects/three-knocks'); import make_sounds as M
o={}
for s in M.S:
    if s['type']=='door_knock' and s['gain']>-90:
        k=[n for n,t in M.ORDER if t<=s['t']+1e-6][-1]; i=int(s['t']*48000); w=slice(i,i+3800); o.setdefault(k,[]).append('%+d'%(db(f[w])-db(m[w])))
print('knock above music, dB:','  '.join(k+': '+' '.join(x) for k,x in o.items())); x=rd('public/audio/three-knocks.wav',False); print('peak %.1f'%(20*np.log10(abs(x).max())))
if len(sys.argv)>1:   # the song must keep one level (zaiyh, 2027-01-01): its level in the mix against the song file, every tenth of a second
    s,m=rd(sys.argv[1],False),rd(b+'music.wav',False); n=min(len(s),len(m))//4800; L=lambda a:20*np.log10(np.sqrt((a[:n*4800].reshape(n,4800)**2).mean(1))+1e-5); a=L(s); d=(L(m)-a)[1:][a[1:]>-45]; r=max(d.max()-np.median(d),np.median(d)-d.min())
    print('song level moves by %.2f dB'%r, 'PASS' if r<.3 else 'FAIL: something turns the music down')
