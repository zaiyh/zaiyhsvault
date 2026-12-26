"""Is the music heard on a phone? Measures the stems of a mix (mix_audio.py --stems <prefix>) through a 350 Hz
high-pass (a phone speaker plays almost nothing under that), with ffmpeg volumedetect, one section per music track:
the music must sit 8 to 14 dB under the voice there (lessons 2026-12-24, One More Second: song 2 was near silent on
zaiyh's phone). Effects are printed for information.
usage: phone_mix_check.py <stems prefix> <end of speech, s> [split seconds ...]     e.g. out/x/mix 70.52 47.73
exit code 1 when a section is outside 8-14 dB."""
import os, re, subprocess, sys
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
prefix, end, splits = sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3:]]

def mean(stem, a, b, hp=True):
    af = ("highpass=f=350,highpass=f=350," if hp else "") + "volumedetect"
    r = subprocess.run([FF, "-hide_banner", "-ss", str(a), "-t", str(b - a), "-i", f"{prefix}_{stem}.wav", "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.search(r"mean_volume: ([-\d.]+)", r).group(1))

bad = False; edges = [0.0] + splits + [end]
for k, (a, b) in enumerate(zip(edges, edges[1:]), 1):
    v, m, f = mean("voice", a, b), mean("music", a, b), mean("fx", a, b)
    gap = v - m; ok = 8 <= gap <= 14; bad |= not ok
    print(f"track {k}  {a:6.2f}-{b:6.2f} s   through 350 Hz high-pass: voice {v:6.1f} dB, music {m:6.1f} dB -> music {gap:4.1f} dB under the voice "
          f"({'ok' if ok else 'OUTSIDE 8-14'});  effects {v - f:4.1f} dB under;  full band: music {mean('voice', a, b, False) - mean('music', a, b, False):4.1f} dB under")
print("RESULT:", "FAIL" if bad else "PASS")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "roblox"))
import checklog
checklog.record("phone_mix", not bad, f"{len(edges) - 1} sections", prefix)
sys.exit(1 if bad else 0)
