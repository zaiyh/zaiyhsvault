"""Streetlight hero props made with Studio's own AI mesh tool (generate_mesh; stage 3: an object a line names is a real detailed
model, never boxes and cylinders; the Creator Store had no usable knife switch, 2026-12-25).
  usage: python projects/streetlight/studio/gen_props.py start <name> [<name> ...]   start the jobs, ids kept in out/streetlight/gen_jobs.json
         python projects/streetlight/studio/gen_props.py wait                        wait up to 45 s a job and print each result
Each finished model lands in Workspace; gen_seat.luau moves it to ServerStorage.SL_Kit at its real size."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
LOG = "out/streetlight/gen_jobs.json"
STYLE = " Clean chunky stylised cartoon game prop, simple bold shapes, smooth bevelled edges, flat painted colours, no text, no background."
# name: (prompt, size in studs, moving and still parts)
PROPS = {
    # "knife switch" and "blade" gave a dagger on a plate (2026-12-25): name the shape, not the trade word
    "OldSwitch": ("An antique electrical power lever from an old power station, fixed upright on a thick cracked dark wooden board. Two flat parallel tarnished brass arms side by side, "
                  "joined at the top by one thick horizontal dark wooden handle bar, hinged at the bottom in two brass brackets, standing straight up. Round brass bolts in the four "
                  "corners of the board. Under the lever a small empty brass name plate frame. Old, dull, grey with dust." + STYLE, (1.8, 2.6, 0.8), "board, lever, brackets, name plate frame"),
    "OldSwitchB": ("A big old-fashioned laboratory lever switch, wall mounted, seen upright. A U-shaped lever made of two brass bars and a round wooden crossbar grip at the top, pivoting in "
                   "two brass clips at the bottom, on a tall rectangular dark wooden backboard with a long crack and four brass screws. Below, a small empty brass label holder. Tarnished, "
                   "very old and dusty." + STYLE, (1.8, 2.6, 0.8), "backboard, lever, clips, label holder"),
    "Lunchbox": ("A child's old tin lunchbox lying flat and wide open. Black enamel tin with two thin white stripes round the sides, a flat rectangular box with rounded corners, "
                 "the lid hinged along the back edge and standing open, two small steel clasps and a carry handle on the front, plain grey metal inside, empty." + STYLE, (1.5, 1.3, 1.5), "box, lid, handle"),
    "Armchair": ("An old worn wing-back armchair for a grandfather. Faded dark red-brown wool, a deep soft seat cushion, fat rolled arms, a tall buttoned back with wings, short turned "
                 "dark wooden feet, a little sagging and patched at one arm." + STYLE, (3.6, 4.6, 3.2), None),
    "PotStove": ("A small old cast-iron pot-bellied stove. Round black belly, a little front door with three slots glowing orange, a flat round hot plate on top, three short curved legs, "
                 "a short pipe stub at the back." + STYLE, (2.2, 3.0, 2.2), None),
    "PikeMug": ("A white enamel camping mug with a dark blue rim and a round handle, one small chip in the paint of the rim, filled with tea." + STYLE, (0.75, 0.6, 0.55), None),
    "Broom": ("An old-fashioned household sweeping broom standing upright. A long straight round pale wooden stick, and at the bottom a wide bundle of golden straw bristles bound "
              "with two rows of dark red string, the straw ends worn and slanted." + STYLE, (1.3, 5.0, 0.5), None),
    "DeadFlowers": ("A small clear glass jam jar with a bunch of dried, wilted flowers in it. Drooping brown stems, three faded pink and yellow flower heads hanging down, curled brown "
                    "leaves, a little cloudy water, a piece of string tied round the neck of the jar." + STYLE, (1.1, 1.7, 1.1), None),
}

if __name__ == "__main__":
    jobs = json.load(open(LOG)) if os.path.exists(LOG) else {}
    s = Studio(os.environ["REC_STUDIO"], timeout=300)
    try:
        if sys.argv[1] == "start":
            for n in sys.argv[2:]:
                p, (x, y, z), parts = PROPS[n]
                a = {"textPrompt": p, "size": {"x": x, "y": y, "z": z}, "maxTriangles": 8000, "async": True, "segmentation": "explicit" if parts else "none"}
                if parts: a["partNames"] = parts
                t = s.text(s.call("generate_mesh", a)); print(n, "=>", t[:260].replace("\n", " "), flush=True)
                try: jobs[n] = json.loads(t).get("jobId") or t
                except Exception: jobs[n] = t
                json.dump(jobs, open(LOG, "w"), indent=1)
        else:
            for n, j in jobs.items():
                t = s.text(s.call("wait_job_finished", {"jobId": j, "timeout": 45})); print(n, "=>", t[:520].replace("\n", " "), flush=True)
    finally:
        s.close()
