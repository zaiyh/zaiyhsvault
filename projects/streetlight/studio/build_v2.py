"""Build projects/streetlight/studio/V2Shots.lua: the whole video. Same kit as build_v1.py; v2_body.lua (s8-s65) goes between
v1_body.lua's seven approved shots and its driver. Cut times come from words.json (each row's first word), plus NUDGE. usage: python .../build_v2.py"""
import json, os, re
here = os.path.dirname(os.path.abspath(__file__)); proj = os.path.dirname(here); root = os.path.dirname(os.path.dirname(proj))
rd = lambda p: open(p, encoding="utf-8-sig").read()
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
W = json.loads(rd(os.path.join(proj, "words.json"))); W = W if isinstance(W, list) else W["words"]; i = 0; cuts = []
for l in rd(os.path.join(proj, "shots.md")).splitlines():
    m = re.match(r"\| (s\d+) \| (.*?) \| ([\d.]+) \|", l)
    if not m: continue
    ws = [norm(x) for x in m[2].split() if norm(x)]
    assert [norm(W[i + k]["w"]) for k in range(len(ws))] == ws, m[1] + " does not match the voice"
    cuts.append(round(W[i]["t"], 2)); i += len(ws)
assert i == len(W) and len(cuts) == 65; cuts[0] = 0; cuts.append(round(W[-1]["end"], 2))              # the picture ends on "pull"; the 1.5 s of black is added in the edit
NUDGE = {40: -0.13}   # s39 is an insert with no face: 1.00 s, not 1.13 (stage 5: no-face shots <= 1 s), so s40's picture starts 0.13 s before its first word
for n, dt in NUDGE.items(): cuts[n - 1] = round(cuts[n - 1] + dt, 2)
def sub(s, a, b): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
b1 = rd(os.path.join(here, "v1_body.lua"))
b1 = sub(b1, "local CUTS = { 0, 2.11, 3.97, 4.93, 6.08, 7.50, 8.38, 9.69 }", "local M_WORLD_REST\nlocal CUTS = { " + ", ".join(f"{c:g}" for c in cuts) + " }")
b1 = sub(b1, 'Moods.apply("wick")\n  if not loaded', 'if not loaded'); b1 = sub(b1, "local cf, vf = run(s, t, u, T)", 'Moods.apply(s.mood or "wick")\n  local cf, vf = run(s, t, u, T)')
b1 = sub(b1, 's.name:match("^%S+"))   -- set=', 's.name:match("^%S+"), s.mood or "wick")   -- set='); b1 = sub(b1, '"%d %s set=wick"', '"%d %s set=%s"')
b1 = sub(b1, "function M.finish()", "function M.finish()\n  if M_WORLD_REST then M_WORLD_REST() end")
# the first time a shot shows a face texture its frame info ends " newface": the recorder waits for the full-size texture (a first frame can hold the blurry copy)
b1 = sub(b1, 'h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base\n', 'h.TextureID = FACES[who .. (emo and emo ~= "" and ("_" .. emo) or "")] or base\n  if not OSCam.SEEN[h.TextureID] then OSCam.SEEN[h.TextureID] = true; OSCam.NEWFACE = true end\n')
b1 = sub(b1, "local AFTER = {}\n", "local AFTER = {}\nOSCam.SEEN = {}\n")
b1 = sub(b1, "local cf, vf = run(s, t, u, T)\n  cam.CameraType", "if OSCam.SHOT ~= s then OSCam.SHOT = s; table.clear(OSCam.SEEN) end; OSCam.NEWFACE = false\n  local cf, vf = run(s, t, u, T)\n  cam.CameraType")
b1 = sub(b1, 's.name:match("^%S+"), s.mood or "wick")   -- set=', 's.name:match("^%S+"), s.mood or "wick") .. (OSCam.NEWFACE and " newface" or "")   -- set=')
# the hall's switch wall is Metal: its reflection of the surroundings arrives late, so the sign and plates went blue, brown, gold inside one shot (s35). No reflections in the hall.
b1 = sub(b1, 'Moods.apply(s.mood or "wick")\n  if OSCam.SHOT', 'Moods.apply(s.mood or "wick"); game:GetService("Lighting").EnvironmentSpecularScale = s.mood == "hall" and 0 or 1\n  if OSCam.SHOT')
b1 = sub(b1, "function M.finish()\n", "function M.finish()\n  game:GetService(\"Lighting\").EnvironmentSpecularScale = 1\n")
# a cut falls between two frames (2.11 s = frame 63.3): the frame M.cuts names (63) showed the shot before for one frame at 25 of the 64 cuts
b1 = sub(b1, "local s = S[shotAt(T)]; local t = T - s.t0;", "local s = S[shotAt(T + 0.5 / FPS)]; T = math.max(T, s.t0); local t = T - s.t0;")
a, z = b1.split("---------------------------------------------------------------- driver")
head = rd(os.path.join(here, "SLGateStills.lua")).split("local VF = 44")[0]
inline = lambda n, src: f"local {n} = (function()\n{src}\nend)()\n"
src = (head + inline("OSCam", rd(os.path.join(root, "library/camera/OSCam.lua"))) + inline("Act", rd(os.path.join(root, "library/actions/R6Actions.lua"))) + rd(os.path.join(here, "gait.lua"))
       + a + rd(os.path.join(here, "v2_body.lua")) + "---------------------------------------------------------------- driver" + z)
open(os.path.join(here, "V2Shots.lua"), "w", encoding="utf-8", newline="\n").write(src)
fr = [round(c * 30) for c in cuts]; open(os.path.join(root, "out/streetlight/v2_mid.txt"), "w").write(",".join(str((fr[k] + fr[k + 1] - 1) // 2) for k in range(65)))
print("wrote V2Shots.lua", src.count("\n"), "lines,", fr[-1], "frames")
md = {int(k): m for k, m in re.findall(r'^sh\((\d+), "(\w+)"', src, re.M)}   # which grade each shot takes: grade_frames.py --cuts v2_cuts.txt --sets "$(cat v2_sets.txt)"
open(os.path.join(root, "out/streetlight/v2_end.txt"), "w").write(str(fr[65]))
open(os.path.join(root, "out/streetlight/v2_cuts.txt"), "w").write("\n".join(f"s{k + 1} {fr[k]}" for k in range(65)) + "\n")
open(os.path.join(root, "out/streetlight/v2_sets.txt"), "w").write(",".join(f"s{k}={md.get(k, 'wick')}" for k in range(1, 66)))
