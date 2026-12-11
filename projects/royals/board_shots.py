"""royals rough storyboard (stage 5 draft, before the voice-over): one panel per sentence of script.txt, each placed on a
set view already rendered in Blender (out/blender/royals_<set>_<view>.png) or a frame of the fight test (fight@<seconds>).
STAGE marks a shot whose cast, pose or prop still has to be staged in that set for the real board.
usage: .venv/Scripts/python projects/royals/board_shots.py   ->  out/royals_roughboard.jpg + projects/royals/beats.md
When the voice-over and words.json exist, make_story.py takes this list as its shot order."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STAGE = "STAGE"
# (first words of the sentence, view, what the real shot needs)
SHOTS = [
    # 1 the crystal hook
    ("In my kingdom, a crystal decides", "palace_wide", ""),
    ("Gold means Extraordinary.", "courtyard_wide", "gold students glowing"),
    ("Gray means Ordinary.", "streets_wide", ""),
    ("When I touched it, it cracked.", "palace_touch", STAGE + ": Ren's hand on the crystal, crack flash"),
    ("And the royals have wanted to fix that crack", "palace_royals", ""),
    # 2 the world
    ("You see, gold kids get castles.", "courtyard_landmark", ""),
    ("Gray kids get brooms.", "courtyard_corner", STAGE + ": gray students sweeping"),
    ("And there's only one rule.", "classroom_wide", ""),
    ("Never outshine the royals.", "classroom_board", "push in on NEVER OUTSHINE THE ROYALS"),
    ("But here's the weird part.", "streets_square", ""),
    ("Every year, a few gray kids pass the test.", "palace_book", ""),
    ("Then they're never seen again.", "streets_lane", "MISSING posters close"),
    # 3 Ren
    ("My name is Ren.", "streets_ren", ""),
    ("I'm the only gray kid in the gold class.", "classroom_wide", ""),
    ("Prince Aldric sits behind me.", "classroom_side", ""),
    ("He copies my homework.", "classroom_back", STAGE + ": Aldric leaning over Ren's paper"),
    ("He calls me Gray Boy.", "classroom_close", "Aldric smug"),
    # 4 home
    ("We live in a hut with half a roof.", "hut_wide", ""),
    ("We've never had anything.", "hut_inside", ""),
    ("Not even shoes that fit.", "hut_close", "too-small shoes"),
    ("But Mom always says two things.", "hut_inside", STAGE + ": Mom on the straw bed"),
    ("\"You're the hope and dreams of this family.", "hut_close", "Mom's face, warm"),
    ("Your dad's, and mine.\"", "hut_wide", "the drawing of Dad"),
    ("And, \"Never show them all of it.\"", "hut_inside", "Mom serious"),
    # 5 the duel
    ("For a whole year, I lost every duel on purpose.", "courtyard_wide", STAGE + ": Ren on the ground, rankings 31"),
    # duel moments matched to the lines (zaiyh 2026-12-11, "the voice isn't synced on the duel"): sneer, eyes glow, standoff, fire, walk through, clash, floor + cheek, red face for his line
    ("Then Aldric called my mom a beggar.", "fight@0", ""),
    ("I was done holding back.", "fight@1.9", "Ren's eyes"),
    ("Not all of it. Just enough.", "fight@3.133", ""),
    ("He threw gold fire.", "fight@5.27", ""),
    ("I walked right through it.", "fight@6.47", ""),
    ("One hit, and the prince was on the floor.", "fight@9.133", ""),
    ("A tiny cut on his cheek.", "fight@15.17", ""),
    ("Nobody clapped.", "courtyard_close", "silent crowd"),
    ("Aldric got up shaking, his face bright red.", "fight@17.73", ""),
    ("\"You'll pay for that, Gray Boy.\"", "fight@19.93", ""),
    ("He stared at me like I'd stolen something.", "fight@22.1", ""),
    ("And honestly? It felt amazing.", "courtyard_close", "Ren grinning"),
    ("For the first time in my life, I wasn't Gray Boy.", "courtyard_landmark", ""),
    ("I was the strongest kid in that whole castle.", "courtyard_wide", ""),
    ("I grinned the entire walk home.", "streets_ren", "Ren walking, grin"),
    # 6 the truth
    ("That night, Mom's hands were gray again.", "hut_close", STAGE + ": Mom's gray hands close-up (sick face)"),
    ("Grayer every week, right as Aldric's gold got brighter.", "courtyard_close", "Aldric glowing"),
    ("She coughed, and she told me the truth.", "hut_inside", ""),
    ("Dad was the strongest Ordinary in a hundred years.", "hut_close", "Dad's drawing / flashback"),
    ("On the night of my birth, the royals burned our house down,", "hut_fire_wide", "flashback tint"),
    ("and Dad never came out, because they were looking for a baby.", "hut_fire_gate", ""),
    # 7 Lina
    ("Then came Lina.", "kitchen_wide", ""),
    ("She served soup at the academy.", "kitchen_counter", ""),
    ("She'd never made a single spark.", "kitchen_hearth", ""),
    ("She saved me the biggest bowl every day.", "kitchen_counter", "THE bowl"),
    ("She laughed at my worst jokes.", "kitchen_window", STAGE + ": Lina laughing"),
    ("In that whole gold castle, she was the only thing that made me smile.", "kitchen_wide", ""),
    ("So every sunset, I trained her on the roof.", "roof_wide", ""),
    ("On day thirty, she made one.", "roof_close", "chalk tally DAY 30"),
    ("Gray, just like mine.", "roof_two", STAGE + ": gray spark in Lina's hand"),
    ("She screamed so loud the pigeons flew off.", "roof_tower", "pigeons"),
    ("Then she tied a blue ribbon on my wrist,", "roof_two", "the ribbon"),
    ("and for one whole minute, I forgot I was poor.", "roof_wide", "sunset hold"),
    # 8 the bell tower
    ("The next morning, there was a note in her locker.", "kitchen_window", STAGE + ": the note"),
    ("In my handwriting.", "belltower_clue", "the note close"),
    ("\"Meet me at the bell tower at midnight.\"", "belltower_wide", ""),
    ("I never wrote it.", "classroom_close", "Ren shocked"),
    ("At midnight, the bell tower fell.", "belltower_wide", STAGE + ": collapse"),
    ("Lina was inside.", "belltower_inside", ""),
    ("The only person who ever made this place feel like home.", "roof_two", "memory"),
    ("I found one thing in the rubble.", "belltower_close", ""),
    ("A gold thread.", "belltower_clue", ""),
    ("The headmaster called it an accident.", "courtyard_close", STAGE + ": headmaster"),
    ("By morning, the thread was gone from my pocket.", "classroom_side", ""),
    # 9 hiding
    ("So I stopped.", "classroom_wide", ""),
    ("No sparks. No duels.", "courtyard_corner", ""),
    ("Head down, for a whole year.", "streets_lane", ""),
    # 10 the fire
    ("On Mom's birthday, I walked home with a cake.", "streets_ren", ""),
    ("There was smoke over the gray streets.", "streets_wide", STAGE + ": smoke column"),
    ("Our hut was burning.", "hut_fire_wide", ""),
    ("A royal crest was nailed to the gate.", "hut_fire_gate", ""),
    ("The cake hit the mud.", "hut_fire_cake", ""),
    ("Then I noticed something.", "hut_fire_ren", ""),
    ("A thin gray light, rising out of the fire.", "hut_fire_back", ""),
    ("Out of Mom.", "hut_fire_wide", "close on the light leaving"),
    ("It floated over the rooftops, straight to the palace.", "cityroad_land", ""),
    ("Straight to the crystal.", "palace_drain", ""),
    # 11 the truth / rage
    ("That's when I understood.", "hut_fire_ren", ""),
    ("Gold isn't born. It's taken.", "classroom_board", "board: GOLD IS BORN / NOT MADE"),
    ("The crystal doesn't test gray kids. It drains them.", "palace_drain", ""),
    ("That's where the missing kids went.", "streets_lane", "MISSING posters"),
    ("That's why Mom was sick.", "hut_close", ""),
    ("That's why Lina had to go.", "roof_two", ""),
    ("Her spark was getting loud.", "roof_close", ""),
    ("And me? The crystal tried. It cracked.", "palace_touch", ""),
    ("Mom was right.", "hut_fire_ren", ""),
    ("Never show them all of it. Not until they come for you.", "hut_rage_eye", ""),
    ("I was her hope and dreams.", "hut_rage_scream", ""),
    ("And they took her anyway.", "hut_rage_ren", ""),
    ("Dad's ring split in half.", "hut_rage_ring", ""),
    ("Everything went white.", "hut_rage_burst", ""),
    ("Not gray. Not gold. White.", "hut_rage_ren", ""),
    ("The fire around me just went out.", "hut_rage_after", ""),
    # 12 the city
    ("I walked up the road to the royal city.", "cityroad_wide", ""),
    ("Barefoot. Lina's ribbon on my wrist.", "cityroad_front", ""),
    ("Mom's voice in my head.", "cityroad_front", ""),
    ("Every window glowed gold.", "cityroad_high", ""),
    ("Boom. One went dark.", "cityroad_gate", ""),
    ("Boom. Then ten.", "cityroad_dark_wide", ""),
    ("Boom. Then the whole city.", "cityroad_dark_high", ""),
    ("They told us never to outshine the royals.", "cityroad_dark_front", ""),
    ("They never told us whose light it was.", "palace_wide", "the cracked crystal, last light"),
]

# per shot: the cast's face (or (pose, face)) in that set, "+key" adds someone (x, y, z, yaw, pose, face), "-key" hides
# them (scripts/blender/royals_board.py). Faces follow the line; Ren's own face has crying and rage variants only.
STAGING = {
    1: {"ren": "thinking"}, 4: {"ren": ("reachForward", "surprised")}, 5: {"aldric": "comic:smug", "headmaster": "stern"},
    13: {"ren": ("walk", "neutralTalk"), "-cake": 1}, 14: {"ren": "deadpan"}, 15: {"aldric": "comic:smug", "ren": "neutralTalk"},
    16: {"aldric": ("reachForward", "cheeky")}, 17: {"aldric": ("pointSide", "comic:smug"), "ren": "gloomy"},
    18: {"ren": "gloomy"}, 19: {"ren": "gloomy", "mom": "sick"}, 21: {"mom": ("sitTalk", "touched"), "ren": "neutralTalk"},
    22: {"mom": ("sitTalk", "hopeful")}, 23: {"mom": "touched"}, 24: {"mom": ("sitTalk", "stern")},
    25: {"ren": ("sitFloor", "deadpan"), "aldric": ("pointSide", "comic:proud")}, 33: {"ren": "determined", "aldric": "hollowShock"},
    37: {"ren": "grin", "aldric": "comic:fuming"}, 39: {"ren": ("pointUp", "triumphant")}, 40: {"ren": ("walk", "grin"), "-cake": 1},
    41: {"mom": ("sit", "sick")}, 42: {"aldric": ("powerUp", "comic:smug"), "-ren": None}, 43: {"mom": ("sitTalk", "sick"), "ren": "worried"},
    44: {"mom": ("sitTalk", "holdingTears")}, 45: {"-ren": None}, 46: {"-ren": None},
    47: {"lina": ("wave", "bigHappy"), "ren": "dotSmile"}, 48: {"lina": ("presentPlate", "dotSmile")}, 49: {"lina": "thinking"},
    50: {"lina": ("handOver", "grin"), "ren": "grin"}, 51: {"lina": "laugh", "ren": "cheeky"}, 52: {"lina": "laugh", "ren": "grin"},
    54: {"lina": ("cupSpark", "surprised")}, 55: {"lina": ("cupSpark", "starstruck"), "ren": ("pointSide", "excited")},
    56: {"lina": ("wave", "excited")}, 57: {"lina": ("handOver", "touched"), "ren": ("stand", "touched")}, 58: {"lina": "dotSmile", "ren": "relieved"},
    59: {"-lina": None, "ren": "confused"}, 61: {"lina": "nervous"}, 62: {"ren": "shocked", "aldric": "comic:smug"}, 64: {"lina": "terrified"},
    65: {"lina": "laugh", "ren": "grin"}, 66: {"-lina": None}, 67: {"-lina": None},
    68: {"-headmaster": None, "-aldric": None, "+headmaster": (1.6, -3.0, 0.0, -30, "talkHands", "sternTalk"), "ren": "worried"},
    69: {"ren": "gloomy"}, 70: {"ren": "blank"}, 73: {"ren": ("walkCarry", "hopeful")},
    78: {"ren": ("kneelReach", "surprised")}, 83: {"ren": ("kneelDespair", "hollowShock")}, 87: {"mom": "sick"},
    88: {"lina": "dotSmile", "ren": "relieved"}, 89: {"lina": ("cupSpark", "excited")}, 90: {"ren": ("reachForward", "determined")},
    91: {"ren": ("kneelDespair", "crying")}, 107: {"-ren": None, "aldric": "terrified", "headmaster": "hollowShock"},
}

# zaiyh (2026-12-10): "all of our characters have just like bland facial expressions". Everyone in a shot reacts:
# the background people (extras) take a face from the shot's MOOD pool, each a different one from their neighbour;
# Aldric and the headmaster take their REST face (smug / suspicious) unless the mood overrides it. STAGING still wins.
# Kit 2 faces (calm set, kept by zaiyh). Never angryTalk or fuming for anger (lessons: they read as laughing / pain).
MOODS = {
    "calm":  ("dotSmile", "thinking", "neutralTalk", "happyArcs", "awkward", "hopeful"),
    "proud": ("proud", "smug", "triumphant", "grin", "happyArcs"),
    "cold":  ("smug", "suspicious", "deadpan", "stern", "proud"),
    "mock":  ("laugh", "smug", "cheeky", "mischief", "grin", "laugh"),
    "tense": ("worried", "nervous", "suspicious", "awkward", "thinking"),
    "shock": ("shocked", "surprised", "hollowShock", "panicked", "shocked"),
    "awe":   ("starstruck", "surprised", "excited", "shocked", "hopeful"),
    "happy": ("grin", "dotSmile", "happyArcs", "laugh", "bigHappy"),
    "sad":   ("gloomy", "worried", "heartbroken", "holdingTears", "blank"),
    "fear":  ("terrified", "panicked", "worried", "nervous", "hollowShock"),
}
REST = {"aldric": {"_": "comic:smug", "mock": "comic:proud", "shock": "hollowShock", "fear": "terrified", "awe": "comic:fuming"},
        "headmaster": {"_": "suspicious", "shock": "hollowShock", "fear": "terrified", "mock": "smug"}}
MOOD = {1: "cold", 2: "proud", 3: "sad", 5: "cold", 6: "proud", 7: "sad", 8: "tense", 9: "tense", 10: "tense",
        12: "fear", 14: "cold", 15: "cold", 16: "mock", 17: "mock", 25: "mock", 33: "shock", 37: "shock", 38: "awe",
        39: "awe", 40: "happy", 42: "proud", 47: "happy", 48: "happy", 49: "happy", 50: "happy", 51: "happy", 52: "happy",
        62: "mock", 68: "cold", 69: "cold", 70: "cold", 71: "sad", 72: "sad", 73: "happy", 74: "fear", 84: "tense",
        86: "sad", 99: "tense", 100: "tense", 101: "tense", 102: "tense", 103: "shock", 104: "fear", 105: "fear",
        106: "fear", 107: "fear"}

# zaiyh (2026-12-10): "don't just cut between the same two angles. Use different angles." Inside one scene (a run of
# shots in the same set), a view used again gets a new angle on it each time (royals_board.angle): push in, low, high,
# swung left, swung right
ANGLES = ("push", "low", "left", "high", "right")
# hand-picked angles where the automatic one read badly on the 2026-12-10 sheet: inside the fire's flame cards (75, 80; flat
# cards the camera check can't see), pressed against Ren (83, 91), near black (58)
VIEW_FIX = {58: "roof_side", 75: "hut_fire_far", 80: "hut_fire_side", 83: "hut_fire_ren~left", 91: "hut_fire_ren~high", 107: "palace_wide~high"}   # 107: the push put the camera inside the crystal (white screen)
def view_of(n):
    """shot n's camera: its SHOTS view, plus an angle when its scene already used that view"""
    v = SHOTS[n - 1][1]
    if v.startswith("fight@"): return v
    if n in VIEW_FIX: return VIEW_FIX[n]
    seen = sum(1 for j in range(n - 1) if SHOTS[j][1] == v)   # every earlier use in the whole video: no two shots look the same (zaiyh)
    return v if seen == 0 else f"{v}~{ANGLES[(seen - 1) % len(ANGLES)]}"

def image_for(view, cache, n=None):
    staged = os.path.join(ROOT, "out", "royals_board", f"{n:03d}.png") if n else ""
    if staged and os.path.exists(staged): return staged    # the shot staged in Blender (royals_board.py)
    if view.startswith("fight@"):
        import glob   # the courtyard fight (fight_test.py FT_SET=royals): its nearest rendered frame wins over the rough test
        fr = sorted(glob.glob(os.path.join(ROOT, "out", "fight_royals", "frames", "*.jpg")))
        if fr: return min(fr, key=lambda p: abs(int(os.path.basename(p)[:4]) / 30 - float(view[6:])))
        t = view[6:]; out = os.path.join(cache, f"fight_{t}.png")
        if not os.path.exists(out):
            import imageio_ffmpeg; subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-y", "-ss", t, "-i", os.path.join(ROOT, "out", "fight_test", "fight_test.mp4"),
                            "-frames:v", "1", out], check=True)
        return out
    return os.path.join(ROOT, "out", "blender", f"royals_{view}.png")

def norm(w): return "".join(ch for ch in w.lower() if ch.isalnum() or ch == "'")

def timings():
    """each shot's start and length in the sped-up voice-over (words.json), found by walking the script's words in order"""
    p = os.path.join(HERE, "words.json")
    if not os.path.exists(p): return None
    import json; W = json.load(open(p, encoding="utf-8"))["words"]; ws = [norm(w["w"]) for w in W]; out, i = [], 0
    for words, _, _ in SHOTS:
        key = [norm(x) for x in words.split() if norm(x)][:3]
        while i < len(ws) and ws[i:i + len(key)] != key: i += 1
        assert i < len(ws), f"shot not found in the voice-over: {words}"
        out.append(W[i]["t"]); i += 1
    end = W[-1]["end"]
    return [(t, (out[k + 1] if k + 1 < len(out) else end) - t) for k, t in enumerate(out)]

def main():
    from PIL import Image, ImageDraw, ImageFont   # here, not at the top: Blender's Python (royals_board.py imports this file) has no PIL
    cache = os.path.join(ROOT, "out", "roughboard"); os.makedirs(cache, exist_ok=True)
    W_, H_, cols = 180, 320, 12; font = ImageFont.load_default()
    rows = (len(SHOTS) + cols - 1) // cols; sheet = Image.new("RGB", (cols * W_, rows * (H_ + 34)), "#111")
    T = timings()
    lines = ["# royals beats (rough board, timed to the sped-up voice-over)", "", "| # | Start | Length | Line | View | To stage |", "|---|---|---|---|---|---|"]
    missing = []
    for i, (words, view, note) in enumerate(SHOTS):
        p = image_for(view, cache, i + 1)
        if os.path.exists(p): im = Image.open(p).convert("RGB")
        else: im = Image.new("RGB", (W_, H_), "#422"); missing.append(view)
        im = im.resize((W_, int(im.height * W_ / im.width)))
        if im.height > H_: top = (im.height - H_) // 2; im = im.crop((0, top, W_, top + H_))
        x, y = (i % cols) * W_, (i // cols) * (H_ + 34); sheet.paste(im, (x, y))
        d = ImageDraw.Draw(sheet); col = "#ff8080" if note.startswith(STAGE) else "#ffffff"
        d.text((x + 4, y + H_ + 2), f"{i + 1}. {words[:30]}", fill=col, font=font); d.text((x + 4, y + H_ + 16), view_of(i + 1)[:30], fill="#aaa", font=font)
        st, ln = T[i] if T else (0, 0)
        lines.append(f"| {i + 1} | {int(st // 60)}:{st % 60:04.1f} | {ln:.1f}s | {words} | {view_of(i + 1)} | {note} |")
    out = os.path.join(ROOT, "out", "royals_roughboard.jpg"); sheet.save(out, quality=85)
    open(os.path.join(HERE, "beats.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    n_stage = sum(1 for s in SHOTS if s[2].startswith(STAGE))
    if T:
        ln = [l for _, l in T]; print(f"lengths: shortest {min(ln):.2f}s, longest {max(ln):.2f}s, median {sorted(ln)[len(ln)//2]:.2f}s, under 0.7s: {[k + 1 for k, l in enumerate(ln) if l < 0.7]}, over 3s: {[k + 1 for k, l in enumerate(ln) if l > 3]}")
    print(f"{len(SHOTS)} shots, {n_stage} still to stage, missing images: {sorted(set(missing))} -> {out}")

if __name__ == "__main__":
    main()
