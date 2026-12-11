# sky-drill handoff (cloud chat -> Claude Code on zaiyh's PC, 2026-12-11)

Video: **"Nobody Goes Above Ground"** (project `projects/sky-drill`), a Blender-engine blocky story short.
Pipeline: `skills/blocky-3d-story-video/SKILL.md` (Blender is the main engine). Read `lab/lessons.md` first, then
`lab/TEMPLATE.md`, then this file and `projects/sky-drill/notes.md`.

## Before anything
1. **A render may still be running on this PC** (another Claude session started it). Check for a running
   `blender.exe` / `remotion` process before starting any Blender or render job. Do not stop it. Wait for it, or ask
   zaiyh, before running anything heavy (cast sheets, storyboard, render).
2. `git pull` in the studio folder. Everything below is on `main` (last cloud commit after b6fe26b).
3. Rules from zaiyh: every change to a script, rule, lesson or note is committed and pushed to zaiyh/zaiyhsvault AND
   saved in Graphify with `remember` (repo zaiyh/zaiyhsvault). Render on the PC only. Keep sound and other big files in
   the vault, not elsewhere on the PC. Keep usage low (quiet logs to `out/logs/`, few half-size images).

## Where the video stands
| Stage | Status |
|---|---|
| 1 Titles | done ("Nobody Goes Above Ground") |
| 2 Script | APPROVED: `projects/sky-drill/script.txt`, 396 words (retells the Gurren Lagann premise with new names: Riko, Big Bro, the chief, the king) |
| 3 Voice-over | **APPROVED 2026-12-11** ("I like this new sound") |
| 4 Characters | **next**: `cast.json` is still the example project's placeholder (pip, nana, baker, guard) and must be rewritten |
| 5-9 | not started |

## The approved voice-over (stage 3)
- Raw read: ElevenLabs "Adam - Dominant, Firm" (eleven v4), file
  `ElevenLabs_2026-12-11T13_04_46_Adam_-_Dominant__Firm_eleven_v4.mp3` (zaiyh's re-download, 2026-12-11; the first read's build had a cut). 157 s, 152 wpm, raw pitch 143 Hz -> +5.
- Final: `projects/sky-drill/audio/narration.wav` (rebuilt 2026-12-11: 91.1 s, 262 wpm, section 210 wpm, 0 cuts; before that 90.3 s, 265 wpm, reveal 204 wpm, median pause 0.17 s, median pitch
  185 Hz, voice_check "no problems found") + `projects/sky-drill/words.json` (committed).
- **Audio is gitignored** (`projects/*/audio/`). zaiyh has `narration.wav` from the cloud chat: put it in
  `projects/sky-drill/audio/`. If it is missing, rebuild it exactly (PowerShell):
  ```
  ffmpeg -i <the ElevenLabs mp3> -ac 1 -ar 48000 projects/sky-drill/audio/narration_eleven_raw.wav
  $env:VOICE_PITCH_ST="5"; python scripts/slow_section.py projects/sky-drill/audio/narration_eleven_raw.wav projects/sky-drill/words_v2_raw.json projects/sky-drill/audio/narration.wav projects/sky-drill/words.json 347 395 1.6 0.272 1.28 0.51; Remove-Item Env:VOICE_PITCH_ST
  python scripts/voice_check.py projects/sky-drill/audio/narration.wav projects/sky-drill/words.json
  ```
  (`words_v2_raw.json` = this read's alignment: `python scripts/align.py <raw.wav> projects/sky-drill/script.txt projects/sky-drill/words_v2_raw.json`. Words 347-395 = "The king looked up" to the end, read slower. Word 347 is "The": the old build started the section at 348 ("king") and cut "The king" in the middle, because the two words touch with no gap. Start a slow section at a word that follows a pause. Run with .venv\Scripts on PATH, because slow_section calls ffmpeg.)
- **New studio voice default** (in lessons + TEMPLATE): match the Old Souls narrator. Measure the raw read's median pitch
  (librosa pyin), set `VOICE_PITCH_ST = round(12*log2(186 / raw Hz))` on speed_up_voice.py / slow_section.py so the
  pitch goes in the SAME stretch pass. Never a second pitch pass (pitch_voice.py or rubberband): zaiyh heard it as
  "doubled". No extra high cut: "muffled". This replaces royals' "no pitch alters" and the old +4 step.
- `scripts/speed_up_voice.py` got the `VOICE_PITCH_ST` env option (resample + atempo at speed/ratio; no effect when unset).
- Listening mix zaiyh liked: "Fallen Down" (`C:\Users\isaia\Downloads\roblox short soundtrack\undertale-fallen_down_but_more_comforting.wav`)
  10 dB under the voice. Use it as this video's music unless zaiyh picks another.

## Reference
- `reference videos/old-souls.mp4` (committed, force-added past the *.mp4 ignore) + `reference videos/README.md`
  (268 wpm, pauses 0.18 s, pitch 186 Hz). Studies: lab/story-old-souls.md, lab/world-old-souls.md,
  lab/camera-old-souls.md. Learn the method only; never copy its story, places or designs.

## Stage 4 plan (characters) - draft, NOT yet shown to zaiyh
Characters the script needs:
| key | who | must show |
|---|---|---|
| riko | narrator, smallest digger in the village | small; a tiny drill on a cord round his neck (needed in close-ups: "exactly the size of my drill") |
| bigbro | "the loudest guy underground", not his real brother | tall, loud, confident; must NOT copy Kamina (no blue spiky hair, red shades, cape or bare chest) |
| chief | village chief, "goes pale" | elder; a pale variant face (kit PAINT `pale`) |
| king | "the king of the world", tired, not angry | royal (cape, epaulettes from gear), tired face (kit `Tired2` / bags) |
| soldier | palace soldiers (crowd of 3-4) | uniform look, one colour family |
| villagers | grown-up diggers, mushroom farmers, kids carrying dirt | crowd variety, simple hair (crowds keep blocky hair) |
Draft colours (check under warm light, no two alike, none in the target hero's red jacket / white sleeves / brown
trousers): Riko ochre tunic + brown cargo shorts + tool belt; Big Bro teal jacket with orange trim + goggles + charcoal
cargo; chief maroon sweater + sash badge; king deep purple suit, white/gold cape, gold epaulettes; soldiers steel grey
jacket + epaulettes + belt; villagers slate-blue plaid, green stripes, pink for a kid.
Gear available in r6.py: goggles, belt, glasses, sash, epaulettes, cape, apron, hat. Hair: library names in
`assets/roblox/hair/library/hair.json` (138), as in `projects/royals/cast.json` (`hair.roblox[].files`, `color`, `offset`).
Use `_sheets` in cast.json for a main and a support line-up (about 5-6 per sheet), then:
`blender -b -P scripts/blender/world/cast_sheet.py -- out/blender/sky-drill_cast.png 50 projects/sky-drill`
(SHEET=support for the second sheet; FACES=<key> for an expression strip).

**Engine gaps to tell zaiyh before the storyboard** (SKILL stage 4 asks for this list):
- Riko's neck drill (small cone + cord on the chest; follows the body) and the drill spinning when it "clicks" in.
- The giant buried metal face with a forehead keyhole, whose eyes open (a big set piece, Blender model).
- The machine drilling UP through rock: tunnel, debris, the ceiling breaking open into daylight.
- Underground village set (tunnels, mushroom farms, a ceiling that shakes) and the open surface (sky, grass, wind, hills).
- Stone palace + throne room (the royals project's throne room needs "hefty changes": no reused-looking sets).
- The ending: clouds moving the wrong way and folding open, something looking down from behind the sky.
Lessons apply: 10+ places in 2 minutes (lab/world-old-souls.md), exterior with a sign for each new place, sets
Roblox-blocky, high-energy edits (zooms and shakes in the first 2-3 s), the Fahhh sound + scared face when things go
wrong, let the ending breathe (end_hold about 75).

## Cloud-side note
The cloud chat could not download Blender (blocked host) but `pip install bpy==5.3.1` works there; EEVEE renders black
in the cloud (use Cycles CPU for checks). On the PC use the normal blender.exe:
`C:\Users\isaia\Downloads\roblox short soundtrack\blender\blender-5.3.1-windows-x64\blender.exe`.
