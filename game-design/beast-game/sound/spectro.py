"""python spectro.py out.png a.wav b.wav ...  -> sheet of log-frequency spectrograms (30 Hz-20 kHz, 80 dB range) with waveforms."""
import sys, wave, numpy as np
from PIL import Image, ImageDraw
SR = 48000
def load(p):
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()) / 32768
    return x
def spec(x, W=600, H=230, n=4096):
    m = x.mean(1); m = np.pad(m, n // 2)
    at = np.linspace(0, len(m) - n, W).astype(int); win = np.hanning(n)
    S = 20 * np.log10(np.abs(np.fft.rfft(np.stack([m[a:a + n] for a in at]) * win, axis=1)) / (n / 4) + 1e-7)
    fb = np.geomspace(30, 20000, H) * n / SR
    S = np.stack([np.interp(fb, np.arange(S.shape[1]), r) for r in S], 1)[::-1]
    v = np.clip((S + 90) / 80, 0, 1)
    return (np.stack([np.clip(v * 2.2, 0, 1), np.clip(v * 2 - .7, 0, 1), np.clip(np.sin(v * 4.2) * .75, 0, 1)], -1) * 255).astype(np.uint8)
def sheet(out, paths, cols=3):
    W, H, h2 = 600, 230, 50; rows = -(-len(paths) // cols)
    im = Image.new("RGB", (cols * (W + 6), rows * (H + h2 + 20)), (20, 20, 20)); d = ImageDraw.Draw(im)
    for i, p in enumerate(paths):
        x = load(p); X, Y = (i % cols) * (W + 6), (i // cols) * (H + h2 + 20)
        im.paste(Image.fromarray(spec(x)), (X, Y + 16))
        d.text((X + 4, Y + 2), f"{str(p).replace(chr(92), '/').split('/')[-1]}  {len(x) / SR:.2f}s  {x.shape[1]}ch  (ticks 100/1k/10k Hz)", fill=(255, 255, 255))
        for f in (100, 1000, 10000):
            y = Y + 16 + H - H * np.log(f / 30) / np.log(20000 / 30); d.line((X, y, X + 8, y), fill=(255, 255, 255))
        m = np.array_split(x.mean(1), W); c = Y + 16 + H + h2 // 2
        for k, s in enumerate(m):
            if len(s): d.line((X + k, c - s.max() * h2 / 2, X + k, c - s.min() * h2 / 2), fill=(120, 220, 160))
    im.save(out)
if __name__ == "__main__": sheet(sys.argv[1], sys.argv[2:])
