"""The whole video from every filmed scene: projects/asleep-first/studio/draft.py [--build]   (from the vault)
Without --build: which shots are filmed and which are missing. With it: joins the frames, cuts the voice, captions and sound cues, mixes, and prints the render command.
TAKES: later lines win. A frame a recording left out (the last of a range) is held from the one before it, one frame at most."""
import json, re, subprocess, sys, shutil
from pathlib import Path; from concurrent.futures import ThreadPoolExecutor; import cv2, numpy as np
sys.path[:0] = ["projects/asleep-first/studio", "projects/asleep-first"]
from scenes import LEN
C = Path("out/asleep-first/clip")
TAKES = ["rec7", "s11_s13", "s14_s18", "s15", "s19_s26", "s19", "s24", "s27_s30", "s31_1", "s31_2", "s31_3", "s32", "s33_s42", "s43_s49", "s50_s56", "s55_s56", "s57_s65", "s66_s72", "bridge/frames", "school/all", "s87_s89", "s90_s95", "s96_s101", "s102_s106", "s57_s58", "s63_s64", "s67_s68", "s87_s88", "s29_s30", "s100_s101", "d3_s11", "d3_s17", "d3_s23", "d3_s34", "d3_s49", "d3_s57", "d3_s61", "d3_s63", "d3_s65", "d3_s89", "d3_s104"]
SETS = {k: w for f in Path("projects/asleep-first/studio").glob("*.luau") for k, w in re.findall(r'^function S\.(s\d+b?)\(\).*?begin\("(\w+)"', f.read_text(encoding="utf-8"), re.M)}
LUMA = np.array([.114, .587, .299], np.float32)
def warm(i, a=.7):   # sunlight on the daytime shots: light parts a little warmer, brightness unchanged, blues (sky, sea, jeans, ice) left alone. Ours measured +12 red over blue, daytime Old Souls +29
    x = i.astype(np.float32) / 255; y = (x @ LUMA)[..., None]; w = np.clip((y - .15) / .5, 0, 1) * np.clip(1 - (x[..., :1] - x[..., 2:]) / .10, 0, 1) * a
    z = x * (1 + w * np.array([-.10, 0, .055], np.float32)); return (np.clip(z * (y / np.maximum((z @ LUMA)[..., None], 1e-4)), 0, 1) * 255 + .5).astype(np.uint8)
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
D = Path("public/blender/asleep-first-draft"); shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True)   # only ever holds copies made here
day = [range(a, a + l) for k, (a, l) in AT.items() if SETS[k] in ("STREET", "SCHOOL", "SEA", "ZOO")]; day = {i for r in day for i in r}
with ThreadPoolExecutor(8) as ex: list(ex.map(lambda i: cv2.imwrite(str(D / f"{i:04d}.jpg"), warm(cv2.imread(str(F[i]))), [cv2.IMWRITE_JPEG_QUALITY, 96]) if i in day else shutil.copy(F[i], D / f"{i:04d}.jpg"), range(N)))
py = sys.executable; run = lambda *a: subprocess.run([py, *a], check=True)
run("projects/asleep-first/make_captions.py", str(N))
song = sys.argv[sys.argv.index("--music") + 1] if "--music" in sys.argv else None
run("projects/asleep-first/make_sounds.py", *(["--song"] if song else []))
wav = "public/audio/asleep-first-draft.wav"
run("scripts/mix_audio.py", "audio/asleep-first/narration.wav", "projects/asleep-first/words.json", wav, "--sounds", "projects/asleep-first/sounds.json", "--length", str(N / 30), "--stems", "out/asleep-first/mix/stem", *(["--music", song, "--bed-db", "5"] if song else []))
P = json.load(open("projects/asleep-first/blender_final.json", encoding="utf-8")); P.update(frames="blender/asleep-first-draft", audio="audio/asleep-first-draft.wav", count=N)
json.dump(P, open("out/asleep-first/draft_props.json", "w", encoding="utf-8"))
print("npx remotion render src/index.ts BlenderFinal 'renders/asleep-first/DRAFT.mp4' --props=out/asleep-first/draft_props.json --scale=0.6666666666666666 --crf=22")
