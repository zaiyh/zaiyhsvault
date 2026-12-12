"""Per-frame mouth openness (0 shut, 1 mid, 2 wide) for the quoted lines of a narration, as a Luau table.
Quoted lines are the words.json spans that start and end with a quote mark; loudness is the narration's RMS per frame.
usage: python scripts/roblox/mouth_levels.py <narration.wav> <words.json> [fps=30]
prints: local TALK = { {startFrame, "0122101..."}, ... }  (one entry per quoted span, in order)"""
import json, sys, wave
import numpy as np

Q = '"“”'

def spans(words):
    out, cur = [], None
    for w in words:
        s = w['w']
        if cur is None and s[:1] in Q: cur = [w['t'], w['end']]
        if cur is not None:
            cur[1] = w['end']
            if s.rstrip(',.!?')[-1:] in Q or s[-1:] in Q: out.append(tuple(cur)); cur = None
    return out

def levels(x, sr, a, b, fps):
    f0, f1 = int(a * fps), int(np.ceil(b * fps))
    r = np.array([np.sqrt(np.mean(x[int(i / fps * sr):int((i + 1) / fps * sr)] ** 2) + 1e-12) for i in range(f0, f1 + 1)])
    r = r / (np.percentile(r, 90) + 1e-9)
    lv = np.where(r > 0.85, 2, np.where(r > 0.3, 1, 0))
    for i in range(1, len(lv) - 1):            # no one-frame flickers
        if lv[i - 1] == lv[i + 1] != lv[i]: lv[i] = lv[i - 1]
    run = 0                                     # syllable flutter: a held open mouth closes a step every 3rd frame
    for i in range(1, len(lv)):
        run = run + 1 if lv[i] == lv[i - 1] and lv[i] > 0 else 0
        if run and run % 3 == 2: lv[i] -= 1
    return f0, ''.join(map(str, lv))

def main():
    wav, wj = sys.argv[1], sys.argv[2]; fps = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    with wave.open(wav) as w:
        sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        assert sw == 2, "16-bit wav expected"
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32).reshape(-1, ch).mean(1) / 32768
    W = json.load(open(wj, encoding='utf-8'))
    W = W['words'] if isinstance(W, dict) else W
    rows = [levels(x, sr, a, b, fps) for a, b in spans(W)]
    assert rows and all(set(s) <= set('012') for _, s in rows)
    print('local TALK = {\n' + ''.join(f'  {{ {f}, "{s}" }},\n' for f, s in rows) + '}')

if __name__ == '__main__':
    main()
