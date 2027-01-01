"""Cuts the song so it loops at the video's length. usage: loop_song.py <song> <out.wav> <video seconds> <cut at, seconds, where the bed is off>
The song comes back to its opening about 171.6 s in; the difference is taken out at the silent spot, so the last sample runs into the first."""
import subprocess, sys, wave
import numpy as np, imageio_ffmpeg
SR, song, out, L, P = 48000, sys.argv[1], sys.argv[2], round(float(sys.argv[3]) * 48000), round(float(sys.argv[4]) * 48000)
x = np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", song, "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).reshape(-1, 2).astype(np.float32)
m = x.mean(1); a = m[SR:3 * SR]; near = round(171.6117 * SR); R = 2400   # 2 s of the opening, searched 50 ms each way
fit = [float(np.corrcoef(m[SR + near + k:3 * SR + near + k], a)[0, 1]) for k in range(-R, R)]; T = near - R + int(np.argmax(fit))
assert max(fit) > .9 and T > L, (max(fit), T)
y = np.concatenate([x[:P], x[P + T - L:T]]); assert len(y) == L
i, k = int(.3 * SR), int(.5 * SR); r = np.linspace(0, 1, k - i)[:, None]   # the file opens with .25 s of near silence: play on past the end, then blend into the opening
y[i:k] = x[T + i:T + k] * (1 - r) + y[i:k] * r; y[:i] = x[T:T + i]
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.round().clip(-32768, 32767).astype(np.int16).tobytes()); w.close()
print(f"loops at {L / SR:.3f} s; opening found again at {T / SR:.4f} s, match {max(fit):.3f}; {(T - L) / SR:.3f} s taken out at {P / SR:.2f} s")
