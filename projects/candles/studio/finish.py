"""Puts the plan counter's own output into shots.md in place of the COUNT line. Run after plan_count.py --write."""
import os, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
f = "projects/candles/shots.md"
out = subprocess.run([sys.executable, "scripts/plan_count.py", f, "projects/candles/words.json"], capture_output=True, text=True, encoding="utf-8").stdout.strip()
s = open(f, encoding="utf-8").read(); assert "\nCOUNT\n" in s, "run mkplan.py and plan_count.py --write first"
open(f, "w", encoding="utf-8", newline="\n").write(s.replace("\nCOUNT\n", f"\n## Count on paper\n\nTargets: 0.9 shots a second of voice, median 1.3 s or less, none over 3 s, sizes about 25 / 30 / 20 / 15 / 10.\nThe \"no-face\" line lists every detail shot over 1 s; only s24 and s27 really have no face.\n\n```\n{out}\n```\n", 1))
print(out.split("\n")[0])
