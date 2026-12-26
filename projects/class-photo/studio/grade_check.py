"""Grades the gate stills with setgrade.json and runs both official checks on them: grade_check.py [class hall halldim]   (raw stills from look_gate.py)"""
import os, subprocess as sp, sys
P = sys.executable; sets = sys.argv[1:] or ["class", "hall", "halldim"]; env = dict(os.environ, REC_SETGRADE="projects/class-photo/studio/setgrade.json", REC_SOFT="0", REC_GRAIN="0")
def go(cmds): ps = [sp.Popen(c, stdout=sp.PIPE, stderr=sp.STDOUT, text=True, env=env) for c in cmds]; return [p.communicate()[0] for p in ps]
print("".join(go([[P, "scripts/roblox/grade_frames.py", f"out/class-photo/look/{d}", f"out/class-photo/graded/{d}", "--set", d, "--jobs", "2"] for d in sets]))[-600:])
for name in ("tune_check", "look_check"):   # one kind at a time: both write the same results file
    for d in sets:
        o = go([[P, f"scripts/roblox/{name}.py", f"out/class-photo/graded/{d}", "--day"]])[0]; print(d, name, [l for l in o.splitlines() if l.startswith("RESULT")]); print("\n".join("   " + l for l in o.splitlines() if "FAIL" in l and not l.startswith(("RESULT", "[check"))))
