"""Static check of the V2 workflow (no rendering): paths named in the active files exist, skills load, approvals are unchanged.
Run from the vault root: python lab/v2-build/static_check.py [git ref to compare approvals with]. Exit 1 on any fault."""
import glob, os, re, subprocess, sys

ref = sys.argv[1] if len(sys.argv) > 1 else "ebcd1dda16c3ef989b939f1d99178350a378ba65"
bad = []
active = ["CLAUDE.md", "AGENTS.md", "00 Start Here.md", "ROBLOX_CHATGPT_HANDOFF.md", "Vault/Studio.md", "library/README.md",
          "library/references/index.md", ".claude/agents/qa-reviewer.md"]
active += glob.glob("workflow/*.md") + glob.glob("workflow/stages/*.md") + glob.glob(".claude/skills/*/SKILL.md")
history = {"workflow/engine.md", "workflow/recording.md", "workflow/decisions.md", "workflow/story-ideas-2026-12-26.md"}  # old notes, old paths
ROOTS = ("workflow/", "library/", "scripts/", "lab/", "archive/", ".claude/", "projects/", "Vault/", "game-design/", "src/")
n = 0
for f in (a.replace("\\", "/") for a in active):
    t = open(f, encoding="utf-8-sig").read()
    if f not in history:
        for p in re.findall(r"`([^`\n]+)`", t):
            p = p.split(" ")[0].rstrip(".,;:")
            if re.search(r"[<>*{}$|]", p) or not re.search(r"\.(md|py|lua|luau|json|csv)$|/$", p):
                continue
            here = os.path.normpath(os.path.join(os.path.dirname(f), p))
            if p.startswith(ROOTS) or p.startswith("../"):
                n += 1
                if not (os.path.exists(p) or os.path.exists(here)):
                    bad.append(f"{f}: missing {p}")
            elif p.startswith("stages/") or (f.startswith("workflow/") and p.endswith(".md") and "/" not in p and p not in ("state.md", "notes.md", "shots.md", "sets.md", "cast.md", "sounds.md")):
                n += 1
                if not (os.path.exists(here) or os.path.exists(os.path.join("workflow", p))):
                    bad.append(f"{f}: missing {p}")
        for p in re.findall(r"\[\[([^\]|#\\]+)", t):
            n += 1
            if not (os.path.exists(p) or os.path.exists(p + ".md")):
                bad.append(f"{f}: missing link {p}")
        if re.search(r"(?<!v1/)lab/(MASTER-PROMPT|stages/|lessons|recurring)", t):
            bad.append(f"{f}: still names the old workflow")

skills = glob.glob(".claude/skills/*/SKILL.md")
for s in skills:
    t = open(s, encoding="utf-8").read()
    name, desc = re.search(r"^name: (.+)$", t, re.M), re.search(r"^description: (.+)$", t, re.M)
    folder = os.path.basename(os.path.dirname(s))
    if not t.startswith("---\n") or not name or name.group(1).strip() != folder or not desc or len(desc.group(1)) > 1024:
        bad.append(f"{s}: header")
    if folder not in open("workflow/MASTER.md", encoding="utf-8").read():
        bad.append(f"{s}: not named in MASTER.md")

base = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, "projects"], capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
gates = [g for g in base if g.endswith(("/gates.json", "/checks.json"))]
changed = subprocess.run(["git", "diff", "--name-status", "-M", ref, "--"], capture_output=True, text=True, encoding="utf-8").stdout.strip().split("\n")
for c in changed:
    paths = c.split("\t")
    if any(p in gates for p in paths[1:]):
        bad.append(f"approval or check file changed: {c}")
    if any(p.startswith("game-design/") for p in paths[1:]):
        bad.append(f"game file changed: {c}")
    if paths[0] == "D":
        bad.append(f"deleted, not archived: {c}")

print(f"{n} paths, {len(skills)} skills, {len(gates)} approval/check files, {len(changed)} changed files against {ref[:8]}")
print("\n".join(bad) or "PASS")
sys.exit(bool(bad))
