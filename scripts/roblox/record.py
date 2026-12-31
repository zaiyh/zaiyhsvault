"""THE way to record a video. Checks the shots, records them, then checks the recording. Refuses to record when a check fails.
usage: python scripts/roblox/record.py projects/<video>/studio/Shots.lua <out folder> [--from A --to B] [--check-only] [--tiles] [--use-waiver]
Before (in Studio, on the real cameras):  size    every person as big as the card says, never closer (shot_mix)
                                          camera  no still shot, fast enough, and the push / pull / slide / rise on the card is really there
                                                  (a picture every 0.2 s, measured by cam_motion: the same ruler as the Gneef study; the pictures stay in <out>/check)
                                          people  nobody through anybody or anything, no lens in a wall (overlap_check)
                                          rigs    joints, clothes, faces, assets (tech_check)
                                          flicker two faces in one plane, in every set the range uses (zfight)
After (on the frames): video_check, flicker_check, cam_motion, side by side.
--use-waiver: go on past a failed check zaiyh waived for this video. Without it a waiver is never used, so a broad one cannot slip in unseen.
Studio stills and tests under lab/ do not need this: use studio_vrec.py --frames / --mids."""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(ROOT / "scripts/roblox"), str(ROOT / "scripts"), str(ROOT / "scripts/hooks")]
PY, RB = sys.executable, ROOT / "scripts/roblox"
# The ruler finds a move, its direction and its speed; its zoom % can be off by nearly half (one camera read 12% and 20%), so amounts on a card are not judged.
STILL, SLOW = 3.0, 8.0     # % of the frame a second: one shot / the middle of the range. Gneef 14.7, the test zaiyh called right in kind 7.7, "still shots" video 5.1

def measure(shots, folder, rng, env):
    """shot -> (zoom %, turn, side %, up %, travel %/s, share readable), from real Studio pictures 0.2 s apart"""
    folder.mkdir(parents=True, exist_ok=True); [f.unlink() for f in folder.glob("[0-9]*.jpg")]; (folder / "qa.jsonl").unlink(missing_ok=True)
    take = {c: sorted({round(f0 + (f1 - f0) * i / k) for k in [max(4, round((f1 - f0) / 6))] for i in range(k + 1)}) for c, f0, f1 in rng if f1 - f0 > 8}; at, lines = 0, []
    for c, fs in take.items(): lines.append(f"{c} {at}"); at += len(fs)
    (folder / "cuts.txt").write_text("\n".join(lines)); q = dict(cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    r = subprocess.run([PY, str(RB / "studio_vrec.py"), shots, str(folder), "--frames", ",".join(str(f) for fs in take.values() for f in fs)], **q)
    if len(list(folder.glob("[0-9]*.jpg"))) != at: sys.exit("record: the check pictures were not made: " + (r.stdout + r.stderr)[-500:])
    subprocess.run([PY, str(RB / "cam_motion.py"), str(folder), "--cuts", str(folder / "cuts.txt"), "--fps", "5", "--json", str(folder / "cam.json")], check=True, **q)
    return {c: (z, o, x, y, tr * d * 30 / (fs[-1] - fs[0]), ok) for (c, fs), (_, d, z, o, x, y, tr, ok) in zip(take.items(), json.loads((folder / "cam.json").read_text()))}


def judge_camera(rows, plan):
    """rows: shot -> (zoom %, turn, side %, up %, travel %/s); plan: shot -> the moves on its card. Returns the faults."""
    bad = []
    for n, (z, _, x, y, tr) in rows.items():
        if tr < STILL: bad.append(f"{n} stands still ({tr:.1f}%/s, at least {STILL:.0f})")
        for m in plan.get(n, []):
            miss = {"push": z < 3, "pull": z > -3, "slide": abs(x) < 3, "arc": abs(x) < 3, "rise": abs(y) < 3, "drop": abs(y) < 3}.get(m, False)
            if miss: bad.append(f"{n} card says {m}, the camera does zoom {z:+.0f}% side {x:+.0f}% up {y:+.0f}%")
    v = sorted(r[4] for r in rows.values()); mid = v[len(v) // 2] if v else 0
    if mid < SLOW: bad.append(f"camera too slow as a whole: middle speed {mid:.1f}%/s, at least {SLOW:.0f}, aim 12-15")
    return bad


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("shots"); ap.add_argument("out"); ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int)
    ap.add_argument("--check-only", action="store_true"); ap.add_argument("--tiles", action="store_true"); ap.add_argument("--use-waiver", action="store_true"); a = ap.parse_args()
    import cards as C, checklog, shot_mix, studio_vrec, waivers
    from studio_mcp import Studio
    v = re.search(r"projects[\\/]+([\w.-]+)", a.shots); v = v.group(1) if v else sys.exit("record: the shot file must be in projects/<video>/"); t0 = time.time(); fails = {}
    env = dict(os.environ, STUDIO_ID=studio_vrec.STUDIO, REC_STUDIO=studio_vrec.STUDIO, PYTHONUTF8="1"); md = ROOT / f"projects/{v}/shots.md"
    plan = {c["shot"]: c for c in C.cards(md.read_text(encoding="utf-8"))}

    def result(key, bad, note=""):
        checklog.record(key, not bad, note or "; ".join(bad)[:280], f"projects/{v}/studio"); print(f"{'FAIL' if bad else 'ok  '} {key}  ({time.time() - t0:.0f} s)"); [print("     " + b) for b in bad[:25]]
        if bad: fails[key] = bad

    s = Studio(studio_id=studio_vrec.STUDIO, timeout=600); studio_vrec.push_all(s, a.shots)
    n = int(s.luau("return require(game.ServerStorage.Shots:Clone()).count()")); b = min(a.b or n, n); whole = a.a == 0 and b == n
    cut = [(l.split()[0], int(l.split()[1])) for l in s.luau("return require(game.ServerStorage.Shots:Clone()).cuts()").splitlines() if l.strip()]
    rng = [(c, max(f, a.a), min(e, b) - 1) for (c, f), e in zip(cut, [f for _, f in cut[1:]] + [n]) if e > a.a and f < b]; names = {c for c, _, _ in rng}
    part = "" if whole else ", part"
    gone = C.blanks([plan.get(c, {"shot": c}) for c, _, _ in rng])
    if gone: print("CARDS NOT FILLED IN:\n  " + "\n  ".join(gone)); sys.exit("NOT RECORDED: finish the shot cards first (workflow/stages/03-preproduction.md)")

    mix = s.luau((RB / "shot_mix.luau").read_text(encoding="utf-8")).splitlines(); mf = ROOT / f"projects/{v}/shot_mix.txt"
    mf.write_text("\n".join(mix[:1] + [l for l in mix[1:] if l.split()[0] in names]), encoding="utf-8")
    if shot_mix.main(str(md), str(mf), *([] if whole else ["--part"])): fails["shot_mix"] = ["see above"]
    zf, zb, seen = (RB / "zfight_scan.luau").read_text(encoding="utf-8"), [], {}
    for c, f, _ in rng:   # a set exists only while one of its shots is posed: pose it, then scan. Scanning an empty place gave "RESULT: ?" (2026-12-30)
        st = re.search(r"set=(\S+)", s.luau(f"_G.RecM = _G.RecM or require(game.ServerStorage.Shots:Clone()); return _G.RecM.frame({f})")); st = st and st.group(1)
        if not st or st in seen: continue
        src = zf.replace('workspace:FindFirstChild("Wickham") or workspace', f'workspace:FindFirstChild("{st}", true)'); assert src != zf
        r = s.luau(src) if s.luau(f'return workspace:FindFirstChild("{st}", true) and 1 or 0').strip() == "1" else f"set {st} is not in the place while {c} is posed\nRESULT: FAIL"
        seen[st] = r.splitlines()
        if not seen[st][-1].startswith("RESULT: PASS"): zb += [f"{st}: {x.strip()}" for x in seen[st][:6]]
    s.luau("if _G.RecM then _G.RecM.finish() _G.RecM = nil end return 1"); s.close()
    result("zfight", zb, "" if zb else "sets " + ", ".join(seen))
    rows = measure(a.shots, Path(a.out) / "check", rng, env); print("shot  zoom%  turn  side%   up%  %/s   card")
    for k, r in rows.items(): print(f"{k:5}{r[0]:6.1f}{r[1]:6.1f}{r[2]:7.1f}{r[3]:6.1f}{r[4]:5.1f}   {plan[k]['camera']}" + ("" if r[5] >= .6 else "   (hard to read: look at it)"))
    bad = judge_camera({k: r[:5] for k, r in rows.items() if r[5] >= .6}, {k: C.moves(c) for k, c in plan.items()}); result("camera_move", bad, "" if bad else f"{len(rows)} shots{part}")
    cmd = [PY, str(RB / "overlap_check.py"), a.shots] + ([] if whole else ["--from", str(a.a), "--to", str(b)]); r = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ob = [l for l in r.stdout.splitlines() if l.startswith(("FIX ", "LENS "))] or [(r.stdout + r.stderr)[-300:]]; result("overlap_check", ob if r.returncode else [], "" if r.returncode else f"frames {a.a}-{b}{part}")
    r = subprocess.run([PY, str(RB / "run_luau.py"), str(RB / "tech_check.luau"), "600", f"projects/{v}"], cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: fails["tech_check"] = r.stdout.splitlines()[:12] or [r.stderr[-300:]]; print("FAIL tech_check"); [print("     " + x) for x in fails["tech_check"]]
    else: print(f"ok   tech_check  ({time.time() - t0:.0f} s)")
    left = [k for k in fails if not (a.use_waiver and waivers.active(str(ROOT), k, v))]
    for k in fails:
        if k not in left: print(f"WAIVED by zaiyh: {k}. Say it first when the clip is sent.")
    if left: sys.exit(f"NOT RECORDED. Fix first: {', '.join(left)}")
    if a.check_only: print("ALL CHECKS PASS. Nothing recorded (--check-only)."); return
    subprocess.run([PY, str(RB / ("studio_rec.py" if a.tiles else "studio_vrec.py")), a.shots, a.out, "--from", str(a.a), "--to", str(b)] + (["--tiles"] if a.tiles else []), cwd=ROOT, env=env, check=True)
    cf = Path(a.out) / "cuts.txt"; cf.write_text("\n".join(f"{c} {f - a.a}" for c, f, _ in rng)); jobs = {k: subprocess.Popen([PY, str(RB / f"{k}.py"), a.out, "--cuts", str(cf)] + (["--sheet", str(Path(a.out) / "flicker.jpg")] if k == "flicker_check" else []),
        cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace") for k in ("video_check", "flicker_check", "cam_motion")}
    for k, p in jobs.items(): t = p.communicate()[0].splitlines(); print(f"--- {k} (exit {p.returncode})"); print("\n".join(t[-14:]))


if __name__ == "__main__":
    P = {"s1": ["pull"], "s2": ["push", "arc"]}
    if sys.argv[1:] == ["--test"]:
        assert not judge_camera({"s1": (-18, 0, 1, 1, 12), "s2": (12, 0, -9, 0, 14)}, P)
        r = judge_camera({"s1": (4, 0, 0, 0, 2), "s2": (12, 0, 1, 0, 6)}, P); assert len(r) == 4 and "stands still" in r[0] and "says pull" in r[1] and "says arc" in r[2] and "too slow" in r[3], r
        print("ok"); sys.exit(0)
    main()
