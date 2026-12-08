"""Raise (or lower) a voice-over's pitch without changing its timing, so words.json stays valid.
Studio default since 2026-12-08 (zaiyh, liars-blue): +4 semitones, 1 dB down so the shift cannot clip.
usage: python pitch_voice.py in.wav out.wav [semitones 4] [gain_db -1]"""
import sys, subprocess, imageio_ffmpeg
src, out = sys.argv[1:3]; st = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0; g = float(sys.argv[4]) if len(sys.argv) > 4 else -1.0
r = 2 ** (st / 12)
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-i", src, "-af",
                f"asetrate=48000*{r:.5f},aresample=48000,atempo={1 / r:.5f},volume={g}dB", "-ac", "1", "-ar", "48000", out], check=True)
print(f"{src} -> {out}: pitch {st:+g} semitones, gain {g:+g} dB, timing unchanged")
