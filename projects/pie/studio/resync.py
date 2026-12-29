"""Frames out of a vault recording whose flash was tinted by a coloured mood (red bank, red oven): a flash is a FLAT picture here, not a white one.
Works on a copy, so the recording survives.   REC_POLISH=0 .venv/Scripts/python.exe projects/pie/studio/resync.py out/pie/vrec out/pie/raw [runs]"""
import sys, json, shutil, os, time, argparse; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "scripts/roblox")]; os.environ.setdefault("REC_POLISH", "0")
import studio_vrec as R; import cv2
src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); d = json.load(open(src / "vrec_sync.json"))
def read(path):
    cap = cv2.VideoCapture(str(path))
    while True:
        ok, a = cap.read()
        if not ok: break
        g = a[::16, ::16].astype("float32"); flat = float(g.std(axis=(0, 1)).max())
        yield cap.get(cv2.CAP_PROP_POS_MSEC) / 1000, (255.0 if flat < 9 and g.mean() > 70 else 0.0), a[..., ::-1]
    cap.release()
R.read_video = read
if "runs" in sys.argv:
    runs, st, last = [], None, 0
    for t, m, _ in read(d["video"]):
        if m and st is None: st = t
        elif not m and st is not None: runs.append((round(st, 2), round(t, 2))); st = None
        last = t
    print(len(d["batches"]), "batches,", len(runs), "flat runs", runs, "end", last); P = R.pair(runs, d["batches"])
    print([round((b - a) / c[1], 3) for (a, b), c in zip(P, d["batches"])]); sys.exit()
shutil.copy(src / "qa.jsonl", out / "qa.jsonl"); tmp = out / "copy.mp4"; shutil.copy(d["video"], tmp)
R.extract(argparse.Namespace(out=str(out), check=None), str(tmp), d["batches"], time.time())
