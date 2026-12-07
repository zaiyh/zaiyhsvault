"""Shared story-generator helpers for every short (2026-12-05, from the pirate and sheriff generators).
A project's make_story.py imports this, calls kit = Kit(here, scenes) and writes only its own story with kit.S(...).

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
    from story_kit import Kit, YAW
    k = Kit(HERE, SCENES, cues=[0, 8, ...], rest={"theo": "worried"})
    k.S("hook", 0, "day", [k.A("theo", 0, 0, 180, "shocked")], k.close_on(0, 0, 180))
    k.write(audio="audio/knights.wav", names=["Theo"])

Helpers: A (actor with live faces), crowd faces from a mood (bg=(mood, frames)), cam (push-in, whip-in, arc, rise, handheld),
close_on (close-up from the side the actor faces), ots (over-the-shoulder), IMPACT shake, DOF, add_sfx, punch, FACEKEY.
Rules built in: an actor left on one face gets a second one; every whip gets a whoosh; pops alternate; close-ups push at most 12 %.
"""
import json, os, math

YAW = lambda a, b: math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank",
        "smug": "happyArcs", "dotSmile": "happyArcs", "happyArcs": "dotSmile", "grin": "catSmile", "catSmile": "grin", "cheeky": "smug", "proud": "dotSmile",
        "thinking": "suspicious", "suspicious": "thinking", "determined": "deadpan", "surprised": "shocked", "shocked": "surprised", "awkward": "sweatSmile",
        "sweatSmile": "awkward", "hollowShock": "scream", "scream": "hollowShock", "starstruck": "bigHappy", "mouthSmall": "blank", "angryTalk": "angryFrown",
        "angryFrown": "angryTalk", "fuming": "angryTalk", "dizzy": "disgust", "disgust": "dizzy", "wink": "smug", "stern": "sternTalk", "sternTalk": "stern",
        "embarrassed": "sweatSmile", "grittedAngry": "fuming", "eyesClosedTalk": "squeeze", "squeeze": "eyesClosedTalk", "pout": "gloomy", "gloomy": "pout",
        "excited": "starstruck", "relieved": "happyArcs", "hopeful": "dotSmile", "touched": "relieved", "triumphant": "proud", "mischief": "smug",
        "terrified": "panicked", "panicked": "terrified", "heartbroken": "holdingTears", "betrayed": "angryFrown", "jealous": "pout", "confused": "thinking"}
# Viewer-side feeling of each face, for the retention swing (zaiyh, 2026-12-07: a good and a bad feeling every few seconds).
# Faces in neither set are neutral and do not count.
GOOD = {"laugh", "bigHappy", "happyArcs", "dotSmile", "starstruck", "inLove", "wink", "cheeky", "grin", "catSmile", "proud", "smug",
        "excited", "relieved", "hopeful", "touched", "triumphant", "mischief"}
BAD = {"angryTalk", "angryFrown", "hollowShock", "worried", "disgust", "scream", "nervous", "grittedAngry", "crying", "sobbing", "holdingTears",
       "pout", "gloomy", "fuming", "awkward", "embarrassed", "shocked", "dizzy", "squeeze", "terrified", "panicked", "heartbroken", "betrayed",
       "jealous", "confused"}
MOODS = {"calm": ["happyArcs", "dotSmile", "grin", "neutralTalk", "catSmile", "thinking", "smug", "proud"],
         "worried": ["worried", "nervous", "shocked", "surprised", "awkward", "sweatSmile", "suspicious", "hollowShock"],
         "stunned": ["blank", "hollowShock", "mouthSmall", "shocked", "surprised", "deadpan"],
         "cheer": ["bigHappy", "laugh", "starstruck", "proud", "happyArcs", "grin", "catSmile"]}
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]
DOF = lambda t=0, ap=0.002, pulls=None: {"dof": {"target": t, "aperture": ap, **({"pulls": pulls} if pulls else {})}}
FACEKEY = lambda x, z, i=110, c="#ffe6c8", y=0: {"kind": "spot", "pos": [x + 2.5, 8.0 + y, z + 8], "target": [x, 4.6 + y, z], "color": c, "intensity": i, "angle": 16, "penumbra": 0.7}


class Kit:
    def __init__(self, here, scenes, cues, rest=None, clamp=None, end_hold=32, near_push=0.12):
        self.here, self.scenes, self.cues, self.rest = here, scenes, list(cues), rest or {}
        self.near_push = near_push   # push-in cap for close cameras (final-circle used 0.2: 0.12 left 24 % of frames nearly still)
        self.SNAPPED, self._pi = set(), 0
        self.WT = json.load(open(os.path.join(here, "words.json"), encoding="utf-8"))["words"]
        self.shots, self.TOUCH, self.CUES, self.SHOT = [], {}, [], {}
        self.clamp = clamp or (lambda p: p)
        self.end_hold = end_hold
        self._k = {"pop": 0, "whoosh": 0}

    # ---- timing
    def fr(self, i): return round(self.WT[i]["t"] * 30)
    def L(self, i, j): return self.fr(j) - self.fr(i)
    def D(self, cue):
        i = self.cues.index(cue)
        return (self.fr(self.cues[i + 1]) if i + 1 < len(self.cues) else round(self.WT[-1]["end"] * 30) + self.end_hold) - self.fr(cue)

    # ---- actors
    def faces_bg(self, ch, mood, dur=60):
        """the character's resting face first, then a few faces from the mood (no two extras wear the same face)"""
        m = MOODS[mood]; i = sum(map(ord, ch)); k = (i * 7 + len(self.shots) * 3) % len(m); step = 22 + (i * 13) % 19; off = 6 + (i * 11) % 9
        out = [{"f": 0, "v": self.rest.get(ch, m[k]) if mood == "calm" else m[k]}]
        for n in range(1, 6):
            if off + n * step < dur: out.append({"f": off + n * step, "v": m[(k + n * (2 + i % 3)) % len(m)]})
        return out

    def A(self, ch, x, z, yaw=0, face=None, faces=(), clips=(), path=None, item=None, bg=None, lift=None, **kw):
        """faces: [(word, face)]; clips: [(clip, word)] or (clip, -1) = from frame 0, (clip, -n-1) = from frame n;
        path: [(f, x, z)]; item: {kind,...} held in the right hand; lift: number or [(f, y)]"""
        a = {"character": ch, "pos": [x, z]}
        if yaw is not None and (not path or kw.pop("keepyaw", False)): a["yaw"] = yaw
        a["faces"] = self.faces_bg(ch, *bg) if bg else [{"f": 0, "v": face or self.rest.get(ch, "neutralTalk")}] + [{"word": w, "v": v} for w, v in faces]
        if path: a["path"] = [{"f": f, "pos": [px, pz]} for f, px, pz in path]; a["pos"] = [path[0][1], path[0][2]]
        if item: a["prop"] = "item"; a["item"] = item
        if lift is not None: a["lift"] = [{"f": 0, "y": lift}] if isinstance(lift, (int, float)) else [{"f": f, "y": y} for f, y in lift]
        cl = list(clips)
        if cl: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": -w - 1 if w < -1 else 0}) for c, w in cl]
        a.update(kw); return a

    # ---- camera
    def cam(self, target, frm, push=0.22, whip=None, shake=None, fov=47, rise=0, hh=0.35, to=None, arc=0, keys=None):
        t = list(target); p0 = list(frm)
        near = math.dist(p0, t) < 9.5
        p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, self.near_push) if near else push) for i in range(3)]; p1[1] += rise
        if arc:
            dx, dz = p1[0] - t[0], p1[2] - t[2]; c, s = math.cos(math.radians(arc)), math.sin(math.radians(arc))
            p1 = [t[0] + dx * c + dz * s, p1[1], t[2] - dx * s + dz * c]
        elif not to: p1[0] += 0.8 * (1 if p0[0] >= t[0] else -1) * (-1 if len(self.shots) % 2 else 1)
        p0, p1 = self.clamp(p0), self.clamp(p1)
        if keys: ks = keys
        else:
            ks = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 5, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
            ks.append({"u": 1, "pos": p1, "target": t, "ease": "easeInOutSine" if not whip else "linear"})
        c = {"fov": fov, "keys": ks}
        if shake: c["shake"] = shake
        if hh: c["handheld"] = {"ampDeg": hh}
        return c

    def close_on(self, x, z, facing, dist=7.6, side=1.2, h=4.9, ty=4.7, y=0, **kw):
        a = math.radians(facing); fx, fz = math.sin(a), math.cos(a); sx, sz = fz, -fx
        return self.cam([x, ty + y, z], [x + fx * dist + sx * side, h + y, z + fz * dist + sz * side], **kw)

    def ots(self, over, at, dist=3.2, h=5.6, ty=4.4, side=1.4, y=0, **kw):
        dx, dz = at[0] - over[0], at[1] - over[1]; n = math.hypot(dx, dz); ux, uz = dx / n, dz / n
        return self.cam([at[0], ty + y, at[1]], [over[0] - ux * dist + uz * side, h + y, over[1] - uz * dist - ux * side], **kw)

    # ---- shots
    def nxt(self, kind):
        lst = POPS if kind == "pop" else WHOOSH; v = lst[self._k[kind] % len(lst)]; self._k[kind] += 1; return v

    def S(self, id, cue, scene, actors, camera, vfx=(), sfx=(), pop=None, talk=(), touch=None, lights=None, setParams=None, crowds=(), **over):
        for a in actors:
            if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(self.shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
        if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
        s = {"id": f"{len(self.shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(self.scenes[scene])), "actors": actors, "camera": camera}
        if setParams: s["setParams"] = {**s.get("setParams", {}), **setParams}
        s["shadow"] = {"focus": [camera["keys"][-1]["target"][0], 0, camera["keys"][-1]["target"][2]], "extent": 40}
        if lights: s["lights"] = lights
        if vfx: s["vfx"] = list(vfx)
        if crowds: s["crowds"] = list(crowds)
        sx = list(sfx)
        if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": self.nxt("whoosh"), "at": 0})
        if pop is not None: sx.append({"type": self.nxt("pop"), "word": pop})
        if sx: s["sfx"] = sx
        if "cine" not in over and actors: over["cine"] = DOF(0)
        s.update(over)
        if touch: self.TOUCH[s["id"]] = [touch] if isinstance(touch[0], str) else touch
        self.shots.append(s); self.CUES.append(cue); self.SHOT[id] = s
        return s

    def add_sfx(self, name, *items): self.SHOT[name].setdefault("sfx", []).extend(items)
    def punch(self, name, word, a=0.35, sound="pop_b"):
        sh = self.SHOT[name]; f = self.L(sh["cue"], word)
        sh["camera"].setdefault("shake", []).extend(IMPACT(f, a)); self.add_sfx(name, {"type": sound, "word": word})

    # ---- energy pass (from knights, 2026-12-05): a 4-frame snap zoom on a word, with an optional shake and pop
    def _keys_f(self, sh):
        d = self.D(sh["cue"])
        return [dict(k_, f=(k_["f"] if "f" in k_ else round(k_["u"] * d))) for k_ in sh["camera"]["keys"]], d

    @staticmethod
    def _pos_at(keys, f):
        ks = [k_ for k_ in keys if k_["f"] >= 0] or keys
        if f <= ks[0]["f"]: return ks[0]["pos"]
        for a_, b_ in zip(ks, ks[1:]):
            if a_["f"] <= f <= b_["f"]:
                u = (f - a_["f"]) / max(1, b_["f"] - a_["f"]); return [a_["pos"][i] + (b_["pos"][i] - a_["pos"][i]) * u for i in range(3)]
        return ks[-1]["pos"]

    def snap(self, name, word, amt=None, a=0.4, sound="pop", frames=4):
        sh = self.SHOT[name]; keys, d = self._keys_f(sh); f = max(0, self.L(sh["cue"], word))
        if f >= d - 3: return
        t = keys[-1]["target"]; p = self._pos_at(keys, f); pe = keys[-1]["pos"]
        amt = amt if amt is not None else (0.13 if math.dist(p, t) < 9.5 else 0.24)
        cl = lambda q: [q[i] + (t[i] - q[i]) * amt for i in range(3)]
        pre = [k_ for k_ in keys if k_["f"] < f]
        sh["camera"]["keys"] = pre + [{"f": f, "pos": p, "target": t}, {"f": f + frames, "pos": cl(p), "target": t, "ease": "easeOutCubic"},
                                      {"f": d, "pos": cl(pe), "target": t, "ease": "easeOutSine"}]
        self.SNAPPED.add(name)
        if a: sh["camera"].setdefault("shake", []).extend(IMPACT(f, a))
        if sound:
            snd = ["pop_c", "pop_soft_in", "pop_b", "bell_pop", "pop_soft"][self._pi % 5] if sound == "pop" else sound; self._pi += 1
            self.add_sfx(name, {"type": snd, "word": word})

    def strongest(self, sh):
        """the longest word in the back two thirds of a shot: usually the one the line leans on"""
        i0 = sh["cue"]; j = self.cues.index(i0); i1 = self.cues[j + 1] if j + 1 < len(self.cues) else len(self.WT)
        ws = list(range(i0 + max(1, (i1 - i0) // 3), i1)) or [i0]
        return max(ws, key=lambda i: len(self.WT[i]["w"].strip(".,!?\"'")))

    def energy(self, skip=(), hh=0.5):
        """one snap zoom on every shot's strongest word (no shake or pop) and handheld at least hh"""
        for sh in self.shots:
            name = sh["id"].split("_", 1)[1]
            if name not in skip and name not in self.SNAPPED: self.snap(name, self.strongest(sh), a=0, sound=None)
            if name not in skip: sh["camera"]["handheld"] = {"ampDeg": max(hh, sh["camera"].get("handheld", {}).get("ampDeg", 0))}

    @staticmethod
    def feeling(sh):
        """+1 good, -1 bad, 0 neutral: the faces of the shot's named actors, counted (crowds left out)"""
        n = sum((f["v"] in GOOD) - (f["v"] in BAD) for a in sh["actors"] for f in a.get("faces", []))
        return (n > 0) - (n < 0)

    def swing(self, max_gap=6.0):
        """retention check: print the shots' feelings and a CHECK for every stretch longer than max_gap s without a flip"""
        last, since, row, out = 0, 0.0, [], []
        for sh in self.shots:
            v, t = self.feeling(sh), self.fr(sh["cue"]) / 30
            row.append("+" if v > 0 else "-" if v < 0 else ".")
            if v and v != last:
                if last and t - since > max_gap: out.append(f"CHECK no good/bad flip for {t - since:.1f} s before {sh['id']}")
                last, since = v, t
        end = self.WT[-1]["end"]
        if last and end - since > max_gap: out.append(f"CHECK no good/bad flip for {end - since:.1f} s at the end")
        if not last: out.append("CHECK no shot has a good or bad face")
        print("feelings:", "".join(row)); print("\n".join(out) or f"swing OK (a flip at least every {max_gap:g} s)")
        return out

    def write(self, audio, names, **extra):   # extra: story keys such as coldOpen (see build-video.ts)
        assert self.CUES == self.cues, ([c for c in self.CUES if c not in self.cues], [c for c in self.cues if c not in self.CUES])
        self.swing()
        story = {"audio": audio, "names": names, "endHoldFrames": self.end_hold, "shots": self.shots, **extra}
        json.dump(story, open(os.path.join(self.here, "story.json"), "w"), indent=1)
        json.dump(self.TOUCH, open(os.path.join(self.here, "touch_ok.json"), "w"), indent=1)
        print(len(self.shots), "shots, mean", round(self.WT[-1]["end"] / len(self.shots), 2), "s")
