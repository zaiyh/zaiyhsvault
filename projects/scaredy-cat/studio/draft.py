"""The whole video from every filmed scene: projects/scaredy-cat/studio/draft.py [--build]   (from the vault)
Without --build: which shots are filmed and which are missing. With it: joins the frames, cuts the voice, captions and sound cues, mixes, and prints the render command.
TAKES: later lines win. A frame a recording left out (the last of a range) is held from the one before it, one frame at most."""
import json, subprocess, sys, shutil
from pathlib import Path
sys.path[:0] = ["projects/scaredy-cat/studio", "projects/scaredy-cat"]
from scenes import LEN
C = Path("out/scaredy-cat/clip")
TAKES = ["rec7", "s11_s13", "s14_s18", "s15", "s19_s26", "s19", "s24", "s27_s30", "s31_1", "s31_2", "s31_3", "s32", "s33_s42", "s43_s49", "s50_s56", "s55_s56", "s57_s65", "s66_s72", "bridge/frames", "school/all", "s87_s89", "s90_s95", "s96_s101", "s102_s106", "s57_s58", "s63_s64", "s67_s68", "s87_s88", "s29_s30", "s100_s101"]
AT, n = {}, 0
for k, v in LEN.items(): AT[k] = (n, v); n += v
N, F = n, {}
for t in TAKES:
    for p in (C / t).glob("*.jpg"):
        if p.stem.isdigit() and int(p.stem) < N: F[int(p.stem)] = p
held = [i for i in range(1, N) if i not in F and i - 1 in F and (i + 1 in F or i + 1 == N)]
for i in held: F[i] = F[i - 1]
miss = {k: l - sum(a + j in F for j in range(l)) for k, (a, l) in AT.items()}
bad = [k for k, m in miss.items() if m]
print(f"{N} frames, {N / 30:.1f} s; filmed {len(F)}; held {held}"); print("missing:", " ".join(f"{k}({miss[k]})" for k in bad) or "none")
if "--build" not in sys.argv: sys.exit(bool(bad))
assert not bad, "film these first"
D = Path("public/blender/scaredy-cat-draft"); shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True)   # only ever holds copies made here
for i in range(N): shutil.copy(F[i], D / f"{i:04d}.jpg")
py = sys.executable; run = lambda *a: subprocess.run([py, *a], check=True)
run("projects/scaredy-cat/make_captions.py", str(N))
song = sys.argv[sys.argv.index("--music") + 1] if "--music" in sys.argv else None
run("projects/scaredy-cat/make_sounds.py", *(["--song"] if song else []))
if song:   # the music loops: its cut sits just before it comes back in at s82, where the bed is off
    loop = "out/scaredy-cat/mix/loop.wav"; Path(loop).parent.mkdir(parents=True, exist_ok=True); run("projects/scaredy-cat/loop_song.py", song, loop, str(N / 30), str(AT["s82"][0] / 30 - .1)); song = loop
wav = "public/audio/scaredy-cat-draft.wav"
run("scripts/mix_audio.py", "audio/scaredy-cat/narration.wav", "projects/scaredy-cat/words.json", wav, "--sounds", "projects/scaredy-cat/sounds.json", "--stems", "out/scaredy-cat/mix/stem", *(["--music", song, "--bed-db", "5", "--loop", str(N / 30)] if song else []))
P = json.load(open("projects/scaredy-cat/blender_final.json", encoding="utf-8")); P.update(frames="blender/scaredy-cat-draft", audio="audio/scaredy-cat-draft.wav", count=N)
json.dump(P, open("out/scaredy-cat/draft_props.json", "w", encoding="utf-8"))
print("npx remotion render src/index.ts BlenderFinal 'renders/scaredy-cat/DRAFT.mp4' --props=out/scaredy-cat/draft_props.json --scale=0.6666666666666666 --crf=22")
