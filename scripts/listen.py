"""'Listen' to a voice or mix: transcribe it with faster-whisper (word timestamps + confidence) and compare with the
script, so a word cut short, slurred or dropped shows up as a miss or a low-confidence word.
usage: listen.py <audio> <script.txt> [start_s] [end_s]"""
import sys, re, difflib, subprocess, numpy as np, imageio_ffmpeg
from faster_whisper import WhisperModel
audio, script = sys.argv[1], sys.argv[2]
t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0; t1 = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", audio,
                      "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
model = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = model.transcribe(x, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
heard = [w for s in segs for w in s.words]
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())
H = [norm(w.word) for w in heard]
S = [norm(w) for w in open(script, encoding="utf-8").read().split() if norm(w)]
# the script window that best matches what was heard
i0 = max(range(max(1, len(S) - len(H) + 1)), key=lambda i: difflib.SequenceMatcher(None, S[i:i + len(H)], H).ratio())
S = S[i0:i0 + len(H) + 3]
sm = difflib.SequenceMatcher(None, S, H, autojunk=False)
for op, a0, a1, b0, b1 in sm.get_opcodes():
    if op != "equal":
        at = heard[b0].start + t0 if b0 < len(heard) else (heard[-1].end + t0 if heard else t0)
        print(f"{at:7.2f}s  script: {' '.join(S[a0:a1]) or '-':30s} heard: {' '.join(H[b0:b1]) or '-'}")
for w in heard:
    if w.probability < 0.6: print(f"{w.start + t0:7.2f}s  unsure ({w.probability:.2f}): {w.word.strip()}")
print(f"{len(heard)} words heard, {sum(1 for o in sm.get_opcodes() if o[0] != 'equal')} differences")
