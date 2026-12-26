"""Separate every pair of faces that would flicker (z-fight) in the open Studio place, until zfight_scan.luau passes.
usage: .venv\\Scripts\\python.exe scripts/roblox/zfight_fix.py projects/<video> [max passes, default 14]
Each pass runs zfight_scan.luau with FIX = true (the smaller part of every open same-plane pair moves 0.04 off the shared face);
a part moves once per pass and axis, so a few passes are needed. Prints one line per pass and the scan's last verdict."""
import os, subprocess, sys, tempfile
root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
proj = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 14
src = open(os.path.join(root, "scripts", "roblox", "zfight_scan.luau"), encoding="utf-8").read()
assert "local FIX = false" in src
if os.environ.get("ZF_ROOT"):   # the set to scan (a Workspace child), e.g. ZF_ROOT=TernBay; without it the scan's own default, Wickham
    src = src.replace('FindFirstChild("Wickham") or workspace', f'FindFirstChild("{os.environ["ZF_ROOT"]}") or error("no such set")')
scan = os.path.join(tempfile.gettempdir(), "zfight_scan_pass.luau"); open(scan, "w", encoding="utf-8", newline="\n").write(src)
tmp = os.path.join(tempfile.gettempdir(), "zfight_fix_pass.luau"); open(tmp, "w", encoding="utf-8", newline="\n").write(src.replace("local FIX = false", "local FIX = true"))
py = os.path.join(root, ".venv", "Scripts", "python.exe"); run = os.path.join(root, "scripts", "roblox", "run_luau.py")
def go(f):
    r = subprocess.run([py, run, f, "400", proj], capture_output=True, text=True, cwd=root, encoding="utf-8", errors="replace")
    return [l for l in r.stdout.splitlines() if l.strip()]
for i in range(n):
    out = go(tmp); head = next((l for l in out if l.startswith("zfight_scan:")), "?"); fixed = next((l for l in out if l.startswith("FIXED")), "")
    print(f"pass {i + 1}: {head[head.find(',') + 2:][:90]} | {fixed[:40]}")
    if any(l.startswith("RESULT: PASS") for l in out): break
out = go(scan)
print(next((l for l in out if l.startswith("zfight_scan:")), "?")); print(out[-1] if out else "RESULT: ?")
sys.exit(0 if out and out[-1].startswith("RESULT: PASS") else 1)
