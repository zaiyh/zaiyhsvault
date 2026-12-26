"""How far the music stands under the voice in five equal parts, as a phone plays it (350 Hz high-pass), only while the voice speaks. mix_parts.py <stem prefix>"""
import sys, wave, numpy as np
def rd(f):
    w = wave.open(f); b = w.getsampwidth(); assert b == 2, b; a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1) / 32768; s = w.getframerate()
    F = np.fft.rfft(a); F[np.fft.rfftfreq(len(a), 1 / s) < 350] = 0; return np.fft.irfft(F, len(a)), s
v, s = rd(sys.argv[1] + "_voice.wav"); m, _ = rd(sys.argv[1] + "_music.wav"); x, _ = rd(sys.argv[1] + "_fx.wav"); B = s // 20; k = len(v) // B; e = lambda a: (a[:k * B].reshape(k, B) ** 2).mean(1)
V, M, X = e(v), e(m), e(x); on = V > V.max() * 10 ** -3.0; db = lambda a: 10 * np.log10(a + 1e-12)
for i in range(5):
    q = np.zeros(k, bool); q[i * k // 5:(i + 1) * k // 5] = True; q &= on; print(f"part {i + 1}: music {db(V[q].mean()) - db(M[q].mean()):.1f} dB under the voice, effects {db(V[q].mean()) - db(X[q].mean()):.1f}")
