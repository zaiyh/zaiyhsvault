"""Writes projects/gnomes/revision.md: zaiyh's final storyboard instructions answered (changes, sound plan, shot-by-shot).
usage (studio folder, after build-video.ts and storyboard.ts): python projects/gnomes/make_revision.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
D = {  # what each shot shows (C = changed in the final revision, k = kept as it was)
 "street": "k High over the lane, a gnome in every garden; snap zoom from frame 0", "agnome": "k Snap zoom to the Parks' gnome asleep",
 "atnight": "C Midnight flash, its eyes open; moonlight rim on hat and shoulders", "mine": "k Our garden, Flossie alone in the middle",
 "flossie0": "C Flossie close (feathered plastic); signature sound", "army0": "C Flash-forward: low camera, a wall of angry gnomes charging at us",
 "stood": "C Flossie from low, a house behind her", "between": "k High over the green, the army filling it",
 "angry": "k Angriest faces, Bram's gnome raises its sword", "sleep": "k The Ozas' gnome asleep in the sun", "midnight": "k The lane at night",
 "wake": "C The Parks' gnome's eyes open, rim-lit", "lantern": "C Lantern gnome slowly looks around, suspicious, then proud",
 "shovel": "k The Ozas' gnome digs", "sword": "k Bram's gnome raises its sword, low angle", "onerule": "k Snap on 'only one rule', finger up",
 "never": "k Serious close-up of a sleeping gnome (no snap)", "daytime": "k The sleeping street, the hero nervous",
 "weird": "k The hero leans in", "row": "k Along the row of gnomes", "faces": "k Over the Ozas' gnome's shoulder to Flossie, the hero uneasy",
 "name": "k Flossie close", "oneleg": "C Flossie on one leg, three-quarter front", "sodoi": "C MATCH CUT: the hero on one leg, same angle",
 "hour": "k Proud close-up on one leg", "birdlegs": "k Bram points and laughs, the hero pouts", "everyone": "k The neighbours laughing",
 "embarr": "k The hero embarrassed", "grandma": "k Grandma in the kitchen, pies cooling", "standwatch": "k Grandma's warning: slower camera, no snap",
 "fair": "k The Summer Fair, wide", "horn": "k Bram shows off the new air horn", "noon": "k The hero worried", "blew": "C FIRST HORN: Bram blows it (small blast)",
 "street2": "k Our street only: the gnomes wake", "eyes": "k One gnome's eyes snap open", "pies": "C Low angle: gnomes run off with pies",
 "dog": "C The camera tracks the mayor's dog, gnomes chasing", "lullaby": "k The mayor sings, close", "threw": "k Gnomes throw tomatoes",
 "splat": "k Tomato hits the mayor, close", "hose": "C WIDE of the fair: Bram's dad turns on the hose", "tookhose": "k A gnome sprays Bram's dad",
 "again": "k SECOND HORN: bigger blast, the hero terrified", "thistime": "C High crane over the whole town, gnomes pouring out of every garden",
 "intown": "C Down in the street: the stampede", "hundred": "C Overhead: the green packed with ~150 gnomes, the hero and Bram tiny in the middle",
 "ran": "C One gnome runs into our garden and bumps Flossie; she wobbles", "crack": "C 'Crack!': she tips over, the leg flies the other way (slow fall)",
 "snapped": "C Close: Flossie on the grass, the camera pushes in on the detached leg", "quiet": "C SILENCE: our street from above, the army frozen",
 "stopped": "C Three gnomes frozen in our garden beside Flossie", "turned": "C From beside Flossie: their heads slowly turn to her",
 "emptyspot": "k The empty spot, Flossie lying beside it", "understood": "k Slow push on the hero: understanding",
 "lazy": "C CALLBACK: same framing as 'that guards it at night', the eyes open; Flossie's sound, very quiet",
 "lazy2": "C The Ozas' gnome on guard at night", "watchnight": "C Daylight: the street asleep, Flossie keeping watch",
 "watching": "C Flossie close, a house behind", "wasright": "k Grandma: 'was right' (music returns gently)", "hasto": "k The hero decides",
 "climbed": "k The hero climbs the fountain", "lifted": "k Leg up, low heroic angle", "yawned": "k One gnome yawns", "ten": "k Then ten",
 "shake": "k The hero's leg shakes", "lookflossie": "k Bram looks at broken Flossie", "lookme": "k Bram looks at the hero; a beat",
 "climbs": "k Bram climbs up and lifts a leg", "wobble1": "C Wobble 1: slight (4 deg)", "wobble2": "C Wobble 2: both clearly losing balance (14 deg)",
 "wobble3": "C Wobble 3: Bram almost falls off (32 deg)", "hourlater": "k Golden hour, every gnome asleep", "snoring": "k Gnomes snoring",
 "fairstood": "k The town stunned", "covered": "k The mayor covered in tomato", "newleg": "k Flossie's new leg (bandage); signature sound",
 "glued": "k Bram: 'glued it'", "everyday": "k Both on one leg beside Flossie", "twoofus": "k Two-shot, proud",
 "wobbliest": "C FINAL JOKE: Bram nearly falls (40 deg), recovers for a split second, cut; the hero stays balanced"}
rows = [l for l in open(os.path.join(HERE, "beats.md"), encoding="utf8") if re.match(r"\| \d+ \|", l)]
ids = [s.split("_", 1)[1] for s in re.findall(r'"id": "(\d+_\w+)"', open(os.path.join(HERE, "story.json"), encoding="utf8").read())]
assert len(rows) == len(ids) == len(D), (len(rows), len(ids), len(D))
plan = []
for r, i in zip(rows, ids):
    c = [x.strip() for x in r.strip().strip("|").split("|")]
    plan.append(f"| {c[0]} | {float(c[1]):.1f} | {c[2]} | {c[3]} | {'**changed**' if D[i][0] == 'C' else 'kept'} | {D[i][2:]} |")
head = open(os.path.join(HERE, "revision_head.md"), encoding="utf8").read()
open(os.path.join(HERE, "revision.md"), "w", encoding="utf8").write(head + "\n## 5. Final shot-by-shot plan\n\n| # | Start (s) | Length (s) | Words | | Shot |\n|---|---|---|---|---|---|\n" + "\n".join(plan) + "\n")
print(f"revision.md: {len(plan)} shots, {sum(D[i][0] == 'C' for i in ids)} changed")
