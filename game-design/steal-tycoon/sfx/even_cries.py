"""Every monster cry to the same loudness (zaiyh couldn't hear them, 2026-12-22): trim silence, soft-limit to about -14 dB, as WAV
(UEFN only takes WAV). python sfx/even_cries.py <out folder>, then uefn/wire_locks_cries.py imports them."""
import subprocess, glob, numpy as np, imageio_ffmpeg, os, sys, wave
FF = imageio_ffmpeg.get_ffmpeg_exe(); O = sys.argv[1]; os.makedirs(O, exist_ok=True); R = []
soft = lambda x: np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, 'same'))
act = lambda x: np.sqrt((x[soft(x) > .05] ** 2).mean())
for f in sorted(glob.glob('uefn/sfx/Cry_*.mp3')):
    a = np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').astype('f8')
    a = a / np.abs(a).max(); on = np.where(soft(a) > .02)[0]; a = a[max(0, on[0] - 441):on[-1] + 4410]
    for _ in range(6):
        g = 10 ** (-14 / 20) / act(a); a = np.tanh(a * g) * .97 if g > 1 else a * g
    a = a * min(1, .95 / np.abs(a).max()); n = min(441, len(a)); a[-n:] *= np.linspace(1, 0, n); nm = os.path.basename(f)[:-4]
    w = wave.open(os.path.join(O, nm + '.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes((a * 32767).astype('<i2').tobytes()); w.close(); R.append(20 * np.log10(act(a)))
assert len(R) == 48 and max(R) - min(R) < 3, (len(R), min(R), max(R)); print('cries', len(R), 'dB', round(min(R), 1), round(max(R), 1))
