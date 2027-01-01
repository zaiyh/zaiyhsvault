"""Shares Claude's memory notes between zaiyh's computers through the PRIVATE repo zaiyhsvault-ref (never the public vault), and puts retired skills away.
  .venv\\Scripts\\python.exe scripts/sync_memory.py          run at the start of a session and after saving a memory note       --test = self-check
A note changed on one side wins. Changed on both: the shared one wins, the local one is kept in memory-backup. MEMORY.md: lines of both sides, one per note."""
import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path
V = Path(__file__).resolve().parents[1]; REF = V / "out/ref"; HOME = Path.home() / ".claude"
SKILLS = ("script-rewrite", "fight-scenes-animations-vfx", "blocky-3d-story-video")
h = lambda b: hashlib.sha1(b.replace(b"\r\n", b"\n")).hexdigest()
def notes(d): return {p.name: p.read_bytes() for p in d.glob("*.md") if p.name != "MEMORY.md"} if d.exists() else {}
def index(*ds):   # one line per note, the first folder's line wins
    o = {}
    for d in ds:
        for l in (d / "MEMORY.md").read_text(encoding="utf-8-sig").splitlines() if (d / "MEMORY.md").exists() else []:
            m = re.search(r"\]\(([^)]+\.md)\)", l)
            if m: o.setdefault(m[1], l)
    return o
def merge(loc, rep, back):
    """loc = this computer's notes, rep = shared notes; rep/retired.txt = names that stay gone"""
    rep.mkdir(parents=True, exist_ok=True); loc.mkdir(parents=True, exist_ok=True); bf = loc / ".synced.json"; base = json.loads(bf.read_text()) if bf.exists() else {}
    gone = set((rep / "retired.txt").read_text(encoding="utf8").split()) if (rep / "retired.txt").exists() else set(); L, R = notes(loc), notes(rep); n = dict(sent=0, got=0, gone=0, both=0)
    def save(name): back.mkdir(parents=True, exist_ok=True); shutil.copy2(loc / name, back / name)
    first = index(loc, rep) if base else index(rep, loc)
    for k in sorted({*L, *R}):
        l, r, b = L.get(k), R.get(k), base.get(k)
        if k in gone:
            if l is not None: save(k); (loc / k).unlink(); n["gone"] += 1
            if r is not None: (rep / k).unlink()
        elif r is None: (rep / k).write_bytes(l); n["sent"] += 1
        elif l is None or (h(l) != h(r) and b == h(l)): (loc / k).write_bytes(r); n["got"] += 1
        elif h(l) != h(r) and b == h(r): (rep / k).write_bytes(l); n["sent"] += 1
        elif h(l) != h(r): save(k); (loc / k).write_bytes(r); n["both"] += 1
    N = notes(loc); text = "\n".join(v for k, v in first.items() if k in N) + "\n"
    for d in (loc, rep): (d / "MEMORY.md").write_text(text, encoding="utf8", newline="\n")
    bf.write_text(json.dumps({k: h(v) for k, v in N.items()})); return n
def git(*a): return subprocess.run(["git", "-C", str(REF), *a], capture_output=True, text=True, encoding="utf8")
def main():
    if not (REF / ".git").exists(): sys.exit("out/ref is missing here: git clone https://github.com/zaiyh/zaiyhsvault-ref.git out/ref")
    p = git("pull", "--no-rebase", "--no-edit", "-q")
    if p.returncode: sys.exit("could not fetch the shared notes, nothing changed: " + p.stderr[-300:])
    slug = lambda p: HOME / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(p)) / "memory"
    a, up = slug(V), slug(V.parent); two = V.parent != Path(V.anchor) and up.exists(); main_ = up if two else a
    print(merge(main_, REF / "memory", main_.parent / "memory-backup"))
    if two:   # chats open on the folder above the vault or on the vault: both get the same notes
        a.mkdir(parents=True, exist_ok=True); keep = notes(main_)
        for k in set(notes(a)) - set(keep): (a.parent / "memory-backup").mkdir(exist_ok=True); shutil.move(a / k, a.parent / "memory-backup" / k)
        for q in main_.glob("*.md"): shutil.copy2(q, a / q.name)
    for s in SKILLS:
        q = HOME / "skills" / s
        if q.exists(): (HOME / "skills-retired").mkdir(exist_ok=True); q.rename(HOME / "skills-retired" / s); print("put away old skill", s)
    git("add", "memory")
    if git("status", "--porcelain", "memory").stdout.strip():
        c = git("commit", "-q", "-m", "Shared memory notes", "--", "memory"); p = git("push", "-q")
        if c.returncode or p.returncode: sys.exit("NOT SHARED: " + (c.stderr + p.stderr)[-300:])
    print("shared and up to date")
def test():
    import tempfile; t = Path(tempfile.mkdtemp()); a, b, r = t / "a", t / "b", t / "r"; w = lambda d, k, s: (d.mkdir(exist_ok=True), (d / k).write_text(s))
    w(a, "x.md", "1"); w(a, "old.md", "o"); w(a, "MEMORY.md", "- [X](x.md)\n- [Old](old.md)\n"); merge(a, r, t / "ba"); merge(b, r, t / "bb"); assert (b / "x.md").read_text() == "1"
    w(b, "x.md", "2"); merge(b, r, t / "bb"); merge(a, r, t / "ba"); assert (a / "x.md").read_text() == "2"
    w(a, "x.md", "3a"); w(b, "x.md", "3b"); merge(a, r, t / "ba"); merge(b, r, t / "bb"); assert (b / "x.md").read_text() == "3a" and (t / "bb/x.md").read_text() == "3b"
    w(r, "retired.txt", "old.md"); merge(a, r, t / "ba"); merge(b, r, t / "bb"); assert not (b / "old.md").exists() and not (r / "old.md").exists() and (t / "bb/old.md").exists() and "old.md" not in (b / "MEMORY.md").read_text() and "x.md" in (b / "MEMORY.md").read_text()
    shutil.rmtree(t); print("sync_memory self-check: ok")
if __name__ == "__main__": test() if "--test" in sys.argv else main()
