"""Remotion render that cleans up after itself: final_render.py <out.mp4> <props.json> [more remotion options]
Each bare `npx remotion render` copies the whole public folder into the Windows temp folder and leaves it there (13.4 GB had piled up on drive C by 2027-01-02).
Here the copies go to a fresh folder in out/render_tmp/ on this drive, and only that folder is removed at the end, also after a failed or interrupted render."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
V = Path(__file__).resolve().parents[1]

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    out, props, more = sys.argv[1], sys.argv[2], sys.argv[3:]
    if not Path(props).is_file(): sys.exit(f"no props file: {props}")
    base = V / "out" / "render_tmp"; base.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="r_", dir=base))
    try:
        env = {**os.environ, "TEMP": str(tmp), "TMP": str(tmp), "TMPDIR": str(tmp)}
        cmd = ["node", str(V / "node_modules/@remotion/cli/remotion-cli.js"), "render", "src/index.ts", "BlenderFinal", str(Path(out).resolve()), f"--props={Path(props).resolve()}", *more]
        code = subprocess.run(cmd, cwd=V, env=env).returncode
    finally:
        size = sum(f.stat().st_size for f in tmp.rglob("*") if f.is_file()); shutil.rmtree(tmp, ignore_errors=True)
        print(f"temporary copies: {size / 1e9:.2f} GB, " + ("NOT all removed: " + str(tmp) if tmp.exists() else "removed"))
    sys.exit(code)

if __name__ == "__main__": main()
