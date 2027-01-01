"""Writes the one brief a new chat gets, so it has everything and nothing is remembered from an old chat.
usage: python scripts/brief.py <video> <job> <s1-s8 | s1,s4 | all> --goal "<what is made>" --done "<what finished looks like>" [--extra "<facts this job needs>"]
jobs: rough (one simple still per shot for the rough cut) | stills (stage and light shots) | acting (the big moments) | set | cast | clip (record a range) | edit
Copies in: zaiyh's own words for this video (zaiyh.md), the rules page, the shot cards with the shot before and after, the reference pictures of those cards (cut out
of the reference videos into out/<video>/briefs/refs/), the camera page, the rejected models, the video's places and look, the commands. Refuses when anything is blank.
Prints the brief's path and the prompt to start the chat with."""
import argparse, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts"))
import cards as C
JOBS = {"rough": ("03-preproduction", ["camera"]), "stills": ("06-shots", ["scene-match", "camera", "lighting", "physical-contact", "vfx"]), "acting": ("06-shots", ["scene-match", "animation", "physical-contact", "characters"]),
        "set": ("04-environment", ["scene-match", "set-building", "materials", "lighting"]), "cast": ("05-characters", ["characters", "animation", "materials", "lighting"]),
        "clip": ("06-shots", ["scene-match", "camera", "characters", "set-building", "materials", "lighting", "animation"]), "edit": ("09-post", ["edit-and-sound"])}
FILES = {"ghost": "os-ghost-1080.mp4", "hexed": "os-hexed-1080.mp4", "skins": "os-skins-1080.mp4", "old-souls": "old-souls.mp4", "stitched": "os-stitched-360.mp4"}
read = lambda p: p.read_text(encoding="utf-8-sig") if p.exists() else ""


def pick(cs, want):
    ids = [c["shot"] for c in cs]
    if want == "all": return list(range(len(cs)))
    out = []
    for w in want.split(","):
        a, _, b = w.partition("-")
        for x in (a, b or a):
            if x not in ids: sys.exit(f"brief: no card {x} in shots.md")
        out += range(ids.index(a), ids.index(b or a) + 1)
    return out


def ref_block(code, index, folder):
    """one reference entry, with its picture cut out of the video"""
    m = re.search(rf"^### {code} .*?(?=^### |\Z)", index, re.M | re.S)
    if not m: return None
    t = m.group(0).strip(); f = re.search(r"`([\w-]+) @ (?:(\d+):)?(\d+(?:\.\d+)?)(?:-(?:(\d+):)?(\d+(?:\.\d+)?))?", t); vid = f and FILES.get(f.group(1)); src = ROOT / "reference videos" / str(vid)
    p = folder / f"{code}.jpg"; two = ROOT / f"out/ref/deep_{f.group(1) if f else ''}/os_30"
    if vid and not src.exists() and two.exists():   # this computer lacks the video: its 30-a-second frames from the private repo zaiyhsvault-ref (2026-12-31)
        import cv2, numpy as np
        a = int(f.group(2) or 0) * 60 + float(f.group(3)); b = int(f.group(4) or 0) * 60 + float(f.group(5)) if f.group(5) else a + 1
        ims = [cv2.imdecode(np.fromfile(str(q), np.uint8), 1) for k in (.1, .5, .9) if (q := two / f"{round(30 * (a + (b - a) * k)):05d}.jpg").exists()]
        if ims and not p.exists(): folder.mkdir(parents=True, exist_ok=True); cv2.imwrite(str(p), cv2.hconcat([cv2.resize(im, (int(im.shape[1] * 800 / im.shape[0]), 800)) for im in ims]))
        if p.exists(): t = f"PICTURE, open it first (start, middle, end): `{p.relative_to(ROOT).as_posix()}`\n" + t
    if vid and src.exists():
        import cv2
        if not p.exists():
            a = int(f.group(2) or 0) * 60 + float(f.group(3)); b = int(f.group(4) or 0) * 60 + float(f.group(5)) if f.group(5) else a + 1; cap = cv2.VideoCapture(str(src)); ims = []
            for k in (.1, .5, .9):   # start, middle, end of the shot side by side, so the camera move shows
                cap.set(cv2.CAP_PROP_POS_MSEC, 1000 * (a + (b - a) * k)); ok, im = cap.read()
                if ok: ims.append(cv2.resize(im, (int(im.shape[1] * 800 / im.shape[0]), 800)))
            cap.release(); folder.mkdir(parents=True, exist_ok=True); ims and cv2.imwrite(str(p), cv2.hconcat(ims))
        if p.exists(): t = f"PICTURE, open it first (start, middle, end): `{p.relative_to(ROOT).as_posix()}`\n" + t
    return t


def make(video, job, want, goal, done, extra=""):
    P = ROOT / f"projects/{video}"; cs = C.cards(read(P / "shots.md")); idx = pick(cs, want); sel = [cs[i] for i in idx]; stage, skills = JOBS[job]; bad = C.blanks(sel)
    words = read(P / "zaiyh.md").strip(); rules, cam, rej = read(ROOT / "workflow/RULES.md"), read(ROOT / ".claude/skills/camera/SKILL.md").split("---", 2)[-1], read(ROOT / "workflow/rejected-models.md")
    bad += [f"{n} is empty" for n, x in (("--goal", goal), ("--done", done), (f"projects/{video}/zaiyh.md (his exact words)", words), ("workflow/RULES.md", rules), ("the camera page", cam), ("workflow/rejected-models.md", rej)) if not x.strip()]
    index, refs = read(ROOT / "library/references/index.md"), {}
    for c in sel:
        for r in re.findall(r"\bR\d+\b", c.get("reference", "")): refs[r] = refs.get(r) or ref_block(r, index, ROOT / f"out/{video}/briefs/refs") or bad.append(f"{c['shot']}: {r} is not in the reference index")
    if len(sel) > 24: bad.append(f"{len(sel)} shots is too long to be followed: 20 or so in one brief")
    if bad: print("\n".join(bad[:40])); sys.exit(f"BRIEF NOT WRITTEN: {len(bad)} blanks")
    L = [f"# Brief: {video}, {job}, {want}", "", "This page is everything. Do not go by memory of another chat. Read it to the end, open the pictures, then start.", "", f"**Make:** {goal}", f"**Finished means:** {done}", f"**Load these skills first:** {', '.join(skills)}. **Stage file:** `workflow/stages/{stage}.md`", ""]
    if extra: L += [f"**Facts for this job:** {extra}", ""]
    L += ["## What zaiyh said, word for word", words, "", "## The rules", re.sub(r"^# .*\n", "", rules).strip(), "", "## Shot cards"]
    for i in idx:
        c = cs[i]; near = lambda j: f"{cs[j]['shot']} ({cs[j]['size']}, {cs[j].get('camera') or 'no move yet'}): {cs[j]['must be seen']}" if 0 <= j < len(cs) else "none"
        L += [f"### {c['shot']}: \"{c.get('words', '')}\"", f"- before: {near(i - 1)}", f"- after: {near(i + 1)}"] + [f"- **{k}:** {x}" for k, x in c.items() if k not in ("shot", "words") and x]
    L += ["", "## Reference pictures"] + ([refs[r] + "\n" for r in refs] or ["No index entry on these cards: the cards say why.\n"]) + ["## Camera" + re.sub(r"^# Camera", "", cam.strip()), "", re.sub(r"^# ", "## ", rej.strip()), ""]
    for f, t in (("PLACES.md", "Places and props of this video"), ("look.md", "Look of this video")):
        if read(P / f): L += [f"## {t}", re.sub(r"^#+ ", "### ", read(P / f).strip(), flags=re.M), ""]
    L += ["## Commands", f"- Check only: `.venv\\Scripts\\python.exe scripts/roblox/record.py projects/{video}/studio/Shots.lua out/{video}/<name> --from A --to B --check-only`", "- Record: the same without `--check-only`. No other command records a clip.",
          "- Studio: set STUDIO_ID and REC_STUDIO to the open place's id (list_roblox_studios) and REC_POLISH=0. One chat uses Studio at a time.", "",
          "## Report back to the main chat", "What is made (file paths), what was looked at full size, every check's result with numbers, what is wrong or unchecked, what was changed from a card and why. Send nothing to zaiyh: the main chat does. Commit only your own files, by path."]
    out = P / "briefs"; out.mkdir(exist_ok=True); f = out / f"{job}_{want.replace(',', '+')}.md"; f.write_text("\n".join(L) + "\n", encoding="utf-8"); return f, len(refs)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("job", choices=JOBS); ap.add_argument("shots"); ap.add_argument("--goal", default=""); ap.add_argument("--done", default=""); ap.add_argument("--extra", default=""); a = ap.parse_args()
    f, n = make(a.video, a.job, a.shots, a.goal, a.done, a.extra); r = f.relative_to(ROOT).as_posix()
    print(f"{r}  ({len(read(f).split())} words, {n} references)\nSTART THE CHAT WITH: Work in {ROOT.as_posix()} itself, in this folder, on this branch. Read {r} to the end and do exactly that. It holds zaiyh's words, the cards, the pictures and the rules.")
