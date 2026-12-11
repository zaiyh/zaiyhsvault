# royals: "Don't Outshine The Royals ⚔️"

## Stage 1 (2026-12-09)
zaiyh's idea: Magic Academy; Ordinaries (poor) vs Extraordinaries (rich, royals). Ordinary hero is the strongest,
makes the noble class, nobles hate him. Sick mother; father killed by nobles when he was born, they tried to kill the
son too. He meets a girl, teaches her to fight; nobles set a trap and she dies; he can't prove it and lives on. Goes
home, the house is on fire, he explodes with power and walks on the royal town. "Add a lot, make it better, can be longer."
Picked title 2 of 3: Don't Outshine The Royals ⚔️ (others: Ordinaries Can't Beat Nobles 👑, Gold Blood Rules The Academy 🏰).

## Stage 2: script draft (awaiting approval)
486-489 words, about 2 min 36 s (longer than samples, zaiyh allowed it). script_check: only words/sentences flagged.

Story spine
- Central question: why did the crystal crack, and where do the gray kids who pass go?
- Belief A: nobles hate Ren out of jealousy. Belief B (mom's reveal): royals kill strong Ordinaries out of fear.
  Truth: gold magic is stolen; the crystal drains Ordinaries. Twist type: unreliable explanation of the world's rule.
- Fair play: crystal cracked on Ren (couldn't drain him); gray kids vanish after the test; mom's hands gray as Aldric's
  gold brightens; Aldric "stared like I'd stolen something".
- Clue ledger: cracked crystal -> "The crystal tried. It cracked." | gray kids vanish -> "where the missing kids went" |
  Aldric copies homework -> forged note in Ren's handwriting | gold thread in rubble -> vanishes (cover-up) |
  mom's gray hands -> drained light leaving her | "Never show them all of it" -> "Not until they come for you" |
  Dad's ring -> splits, white power | Lina's gray spark -> "her spark was getting loud" | rule "Never outshine the
  royals" -> last line "They never told us whose light it was."
- Ending: gold windows go dark one by one as Ren walks into the royal city (keeps zaiyh's march-on-the-royals ending).

## Stage 2: zaiyh's changes (2026-12-09)
- Cut "Now everyone calls me Gray Boy."
- Duel: no cape fire; Ren lands one hit, Aldric gets a small cut on his cheek.
- More Lina: the one thing in that place that made Ren smile and happy (biggest bowl, laughs at his jokes, ribbon).
- Poverty: hut with half a roof, never had anything; Mom's second saying "You're the hope and dreams of this family.
  Your dad's, and mine." paid off at the fire.
- Look (stage 4): fantasy light-novel/anime theme; clothing to match (academy uniforms, noble capes, patched poor clothes).
- Ending walk: lots of emotion, big story impact; stage 5/6: wild SFX + impact frames, Warrior risers.
- Draft 2: 609 words, about 3 min 14 s (longer by zaiyh's choice). script_check: only words/sentences flagged.
- Duel rewrite (zaiyh, 2026-12-09): Ren stops losing on purpose (not full power, just done holding back), beats
  Aldric outright; Aldric is furious ("You'll pay for that, Gray Boy."). Draft 3.

## Duel reference (zaiyh's screen recording, 2026-12-09; technique only, not an exact copy)
An anime academy duel (two rivals in a snowy courtyard, about 38 s). zaiyh wants our duel staged pretty much like it:
1. Close-ups of both fighters and a watcher before the start; a quiet beat (empty pale sky).
2. Wide standoff: the two tiny on opposite sides of a big open yard, held about 3-4 s. Tension from stillness.
3. An official raises a hand: "Begin!"
4. Low ground-level shot of feet; snow kicked up; the dash with motion blur and speed lines.
5. The clash: one white flash frame, then a close lunge.
6. The loser's weapon spins through the air in slow motion (disarm).
7. The loser on the ground: "I'm not done yet." He tries; it fails.
8. The winner stands calm, back half to camera: "It's over."
9. The official calls "Enough!"; the loser's furious close-up.
Ours: the academy yard (light-novel dressing), Aldric's gold fire, Ren walks through it, one hit, Aldric's sword
spins away, cut on his cheek, red-faced "You'll pay for that, Gray Boy."
- After the win (zaiyh): Ren feels amazing, strongest kid in the castle, grins the whole walk home (draft 4).

## Blender fight test (2026-12-09)
scripts/blender/fight_test.py: the duel reference staged with R6 Ren (gray), Aldric (gold jacket) and a judge in an empty
snowy yard; 16 shots, 492 frames (16.4 s): close-ups, sky beat, held wide standoff, "Begin!", low dash with snow kicked up,
clash with impact frames (white, ink, red ink, inverted), Ren's lunge, Aldric's sword spinning in slow motion, the fall,
the sword stabbing into the snow, Aldric glaring from the ground, Ren calm, "Enough!", red-ink fury close-up, wide.
Sounds from sfx/: warrior risers on the hook and hits, telescope_clang + cannon_fire on the clash, sword_shing,
metal_clatter, thud_pile, whooshes, wind bed. Checked as Cycles stills in the cloud; the video renders on zaiyh's PC.
VFX pass (2026-12-09, from the SyphoDev roblox-vfx skill, installed in ~/.claude/skills; its anime_cel style and BEATS rules,
done in Blender since the skill itself builds Roblox Studio kits): cel slash crescents born at full size (white core, Ren blue /
Aldric gold rim, 4 frames), a dark beat before each flash, black separators between the clash's impact frames, and speed lines
redrawn on 2s during the dash. The whole render takes about 2.5 min on the PC.
Animation pass (2026-12-09, zaiyh's brief: Roblox look from the TikTok R6 fight "ten shadows vs regular", fight quality from the
duel; same story and shots): every key now has its own easing (EXPO into strikes, BACK for follow-through and knockback, LINEAR
for the dash), anticipation keys (crouch before the dash, windup hold, Ren's coil), follow-through poses after each swing,
momentum carried across cuts (Aldric arrives still running, Ren's lunge travels, Aldric is thrown back tilting and the fall
picks up that tilt, then a bounce and a short slide), a hit reaction (head snaps back), elbows-then-sit-up, and idle breathing
in every held shot (heavier for Aldric when angry). One small camera shake per shot.
Duel pass (2026-12-09, zaiyh re-sent the duel clip "Rudeus Greyrat vs Luke Greyrat", 15.7 s from "Begin!" to "Enough!"):
its rhythm is quick cuts on the charge (feet push-off, a high tracking shot, 0.15 s face inserts), a leaping overhead attack
that hangs, a held whiteout that fades over ~1 s into the aftermath, then long holds. Added: run_cycle() (a real run: legs
and arms in opposition, hips drop at full stride so feet stay on the snow, bob and twist, ground covered), a "run_track"
high tracking shot of both charging, "ald_shout" and "ren_stare" inserts, Aldric leaps into the clash, and zaiyh's rule that
swings come WIDE from around (arm loads behind the right shoulder, body twists away, sweeps round; Ren's winning cut rises).
Clash and hit cameras moved to a high 3/4 so the sweeps read. Faces: the R6 kit's "angryTalk" decal reads as laughing.
Camera pass (2026-12-09, zaiyh): "lean" in set_pose was inverted (every forward lean leaned back, the run too); fixed, + = forward.
Cuts inside a shot: a cam key with "cut" jumps (the key before it is CONSTANT), placed on impact frames so the flash hides it.
Clash: off Ren's left shoulder looking up at Aldric leaping -> cut on contact to the high 3/4 -> cut to a side medium as they
part. Decisive hit: off Ren's left as his blade loads -> cut on the hit to the wide, slow push-in toward Aldric. The shake
follows the shot's own aim and stops before a cut. The sword lands tip first (+90 about x = blade down), 0.2 m into the
snow, quivers and settles (zaiyh: blade to the ground).
Lightning pass (2026-12-09, zaiyh's reference: the Roger vs Whitebeard Conqueror's Haki clash): the look before the clash is
slow motion (ald_shout 12, ren_stare 16, new eye_lock two-shot 14; half-speed run, heads tipped up so eyes clear the hair).
Ren's eyes glow red under his fringe, camera tight (95 mm) then zooms out. Lightning coats both blades (gold Aldric,
red core + black streak Ren; hot core inside a fat glow, on 2s) through the eye lock and the clash; right after the hit
frames it bursts out ~0.5 m (modest: Ren holds back) and the two colours twist round each other and fade. Effects must
avoid clash frames 7-12 (white/ink/black/redInk/invert), which swallow them. Sounds: magic_shimmer, thunder at -14 dB.
Script-fit pass (2026-12-09, zaiyh: "make sure that fight fits the script"; 24 shots, 676 frames, 22.5 s, ~7 min render).
Mapped to the duel paragraph: castle academy courtyard (stone walls, towers, gold banners; snow on the ground) with
11 gold-class students in a silent ring ("Nobody clapped" gets its own crowd shot). "He threw gold fire. I walked
right through it": gold_fire (Aldric throws realistic volumetric gold fire; zaiyh wanted it real, not cartoon) and
walk_through (Ren walks out as the flames part, eyes glowing), then the charge and clash zaiyh liked (the clash is
Aldric's attack; Ren's one hit ends it). Ren's power is GRAY (gray-silver bolts with the black streak, gray-white
eyes, silver slash rim; white is saved for the ending); a few red bolts and the red-ink frame at the clash only,
foreshadowing (zaiyh). "A tiny cut on his cheek": cheek_cut close-up, the cut stays from the hit on. "Aldric got up
shaking, his face bright red": ald_fury now has him get up trembling as his skin floods red; he stands shaking in the
final wide.
Fix pass (2026-12-09, zaiyh: "a little bit cartoony but not blocks"; "this is just a rough; for the actual scene later add more
background and detail everything more"). APPROVED fire (zaiyh, "that looks good, let's use it"): Aldric throws a BIG
BALL OF FIRE (`fireball()`: 16 cel flames over a sphere + 4 core flames + a gold glow, flying hand -> Ren and swallowing
him) wrapped in swirling ribbons. Cel flames = flat jagged shards facing the camera, 2 drawings on 2s, streaky flowing
texture (yellow core, orange, red edge, dark red shadow strokes). When Ren walks out, only the AURA stays: the ribbons keep
swirling, a gold glow (`aura_glow`), and a ring of small flames on the snow burning down. Rejected on the way: volume fire,
teardrop cones ("too goofy"), the roblox-vfx skill's flipbook puff fire (read as explosions/smoke), a wall of flames.
Run (zaiyh): Ren WALKS out of the fire (keep), but the approach to the clash is a real quick run: the old half-speed
close-ups strode in place ("walking on air"); now full-speed runs covering ground, cameras travelling with the runners.
Crowd shot looks down the row of faces; the student in front of the final wide removed.
Shine pass (zaiyh: keep the fire's exact shape and look, "get rid of the grainy look", make it less plain): the streak
noise read as wood grain, so the flames are now smooth glossy gradients (only a gentle wobble left, no dark strokes);
added embers flying off and four-point twinkles flashing on the fire (`sparks`), and a warm glow pool on the snow
(`ground_glow`, faint on the bright snow).
## Stage 2 -> 3 (2026-12-09)
zaiyh moved on from the script (draft 4, 683 words) and is preparing the ElevenLabs voice. Hard limit: the video must be
under 3:00 (YouTube Shorts). At the studio pace (~270 wpm after speed_up_voice, slower reveals) the narration runs about
2:32-2:45, leaving ~15-25 s for holds; if the sped-up read comes out over ~2:50, trim before stage 5.

## Stage 4: cast (draft, awaiting approval)
cast.json + sheets out/blender/royals_cast_*.png (review: royals_cast_review.jpg). zaiyh: Ren is NOT zaiyh's main
character: a new boy with a nice black anime hairstyle. zaiyh asked for more attractive hair for both: Ren = Megumi
(MegumiRyomenSukunaModel: spiky, swept up, black; zaiyh wanted "a spikier anime hairstyle", Haruto was rejected; eyes
clear); Lina = Purple (twin tails, soft bangs, auburn; zaiyh likes it, colour fine).
Uniforms (zaiyh): Ordinaries gray and black, royals white and gold, nice and detailed. New r6 outfit kind "uniform":
blazer with lapels and piping, shirt and tie, double-breasted buttons, crest on the breast pocket, pocket flaps, cuffs
with two stripes; "uniform" trousers (crease, side stripe; boots with a cuff); gear "epaulettes" and "cape" (Aldric gold
cape, headmaster white cape). Cast: Ren, Aldric (prince), Lina (academy kitchen, gray dress + apron), Mom (worn knit,
poor), Dad (flashback, gray work clothes), headmaster (royal white/gold, white hair), royal guard, gray students, gold
students. Black hair reads dark brown under the sheet's warm light; it read black in the courtyard daylight.
Cast update 2: Ren's hair = StudentGojoSatoruModel (spiky, black, lifted 0.15); his face is being picked from the
"Part" face kit (Documents/roblox blendeer) - zaiyh rejected eyes moved low. Lina: feminine dress (r6 kind/style "dress":
apron bib, blue neck bow, puffed sleeves, pleated gray skirt) and the McdonaldsNekoWorker face (assets/roblox/faces/lina_neko.png,
white keyed out; one fixed face for all expressions). zaiyh dislikes the closed-eye smile (happyArcs): use it rarely.
Hair fit checked front + side (cast_sheet CLOSE/SIDE): Dad -> Michi hair, gold_student_b -> Slay (Toji and Nobara hid faces).
CAST APPROVED by zaiyh 2026-12-09 (sheets: royals_ren_lina.png, royals_fit_*.png).

## Stage 4: sets BUILT (2026-12-09/10, overnight run; awaiting zaiyh's review)
One shared world, scripts/blender/world/royals_world.py, that every set builds on (RW.build(look, academy_d, gray, city,
road, snow)): the academy castle (white stone, gold cones, keep with great doors + royals' balcony, bell tower NW at BELL,
wings, a flat roof terrace on the west wing at ROOF), the royal city on a 24 m plateau to the NE (city wall + gate at GATE,
tiers of houses with gold windows, the palace with a glass crown holding THE CRYSTAL: the landmark seen from every outdoor
set), the gray streets downhill south (rows of patched houses facing each other across mud lanes; HUT at the bottom edge),
the lane gate -> gray streets and the road gray streets -> ramp -> royal gate, mountains, hills, forests. Looks: day,
sunset (sun disc in the west), overcast, night (moon, stars), dusk. Interiors use RW.wall (real window openings), so their
windows look out onto the same world. Shared helpers: house, round_tower, banner, sun_crest (the royal crest), crystal
(cracked=True after Ren), extras (background people from the cast's template extras, own skin/hair each), lamp, tree.
Each set: blender -b -P scripts/blender/world/royals_<set>.py -- out/blender/royals_<set>.png 50 <view,view> projects/royals
renders each view to out/blender/royals_<set>_<view>.png (contact strip: royals_<set>_sheet.jpg). Registered in
storyboard.py MODULE as royals<Set> (e.g. royalsCourtyard); set ROYALS_PEOPLE=0 builds it without the preview people.
1. royals_courtyard (day, snow): duel ring with gold inlay, cloister arcades with named doors (LIBRARY, DUEL HALL, GOLD
   DORMITORY, TREASURY / KITCHENS, SERVICE, LAUNDRY, STORES), four marble kings, braziers, frozen fountain, red carpet up
   the stairs, DUEL RANKINGS board (31. REN (GRAY)), weapon racks, trees, students/guards at work. Views wide, landmark
   (from the wall walk to the palace crystal), close, corner.
2. royals_classroom (day): tiered lecture hall in the north wing; board "LESSON 12 / GOLD IS BORN / NOT MADE / NEVER
   OUTSHINE THE ROYALS" (plant for "Gold isn't born. It's taken."), Ren front row, Aldric right behind, ORDINARIES benches
   at the back, crystal model, portraits, plum patterned wallpaper; windows onto the royal city. Views wide, board, close, window.
3. royals_kitchen (day): hearth with cauldrons and steam, pot racks, jars, sacks, vegetables; SOUP - GRAY LINE counter with
   THE biggest bowl set aside; menu TURNIP SOUP / NO SECONDS; gray tables; GOLD HALL door. Views wide, counter, hearth, window.
4. royals_roof (sunset): the west-wing terrace: chalk circle, scorch marks, straw dummy, target, string lights, laundry,
   pigeons, chalk tally DAY 30; the bell tower right beside it. Views wide, two, close, tower.
5. royals_belltower (night): belfry with the bell frame; clues: main beam sawn almost through + sawdust, a GOLD THREAD on a
   nail by the cut, the forged note pinned up ("MEET ME AT THE BELL TOWER AT MIDNIGHT - R"); Lina with her lantern.
   Views wide, inside, close, clue.
6. royals_hut (night; ROYALS_VARIANT=fire: dusk, hut burning, royal crest nailed to the gate, cake in the mud, Mom's gray
   light rising toward the palace): half a roof (bare rafters), Mom's straw bed, one candle, drip bucket, too-small shoes,
   chalk height marks, a drawing of Dad. Views wide, inside, close, gate.
7. royals_streets (overcast): market lane x north lane, the well, MISSING posters (TOMAS, ELSA, BRAM, NELL, PIP, ODA) under a
   gold ROYAL DECREE "THE TEST IS AN HONOUR / REPORT ALL SPARKS", GRAY QUARTER sign, bread stall, carts, laundry, chimney
   smoke, Ren walking home with the cake. Views wide, lane, square, ren.
8. royals_palace (day): the crystal room inside the glass crown; cracked crystal on a gold-edged plinth, eight faintly
   glowing gray channels running into it (the drain plant), throne, BOOK OF NAMES (gray names crossed out, "REN ???").
   Views wide, touch, drain, book.
9. royals_cityroad (night; ROYALS_VARIANT=dark: every gold window out): ROYAL CITY arch, gold kings up the ramp, guards,
   gold students on the wall walk, Ren walking with white sparks and Lina's blue ribbon. Views wide, gate, front, high.

Detail pass (2026-12-10, zaiyh's review: "the quality fell off later"; every set to the gold-area bar):
- Faces altered in code (skill catalogue "Altering faces"): Ren crying/rage (his own face's variants), Mom sick
  (eyes showing). Kneel poses (kneelReach), powerUp. The cake: detailed, and crushed into a splat at the fire.
- Towns lived in: fine houses, stalls (staffed by day, shut at night), carriages and horses, grass, animals; crowds
  kept light (zaiyh: 60 was overkill) and clear of the cameras. Royal landscape: lake, trees, boulders, mountains.
- Hut fire: Ren kneeling and crying, cake splat, Mom's light as one ribbon. Hut RAGE (ROYALS_VARIANT=rage,
  royals_rage.py): white with some red (zaiyh), cel-flame aura APPROVED, lightning, pillar, split ring, fire out;
  views burst, scream, eye, ren, ring, after. City road: Ren walks in a calmer copy of the same aura.

## Stage 3: voice-over (2026-12-10, awaiting zaiyh's listen)
ElevenLabs "Jarnathan - Confident and Versatile" (eleven v4), saved as audio/narration_elevenlabs.mp3 -> narration.wav
(4:18, 159 wpm). Aligned 683/683 words (words_raw.json). Sped up: speed_up_voice.py ... 1.5 0.255 -> narration_fast.wav,
words.json: 2:29, 276 wpm, pauses 0.17 s, no long gaps, no clipping (peak -0.0 dBFS, 0 % clipped). Leaves ~30 s under 3:00 for holds.

Known open items after the overnight renders (2026-12-10): the palace `book` close-up shows its names twice (text floats off the page; fix or reframe at stage 5); the hut fire flames still go pale at their hottest; the bell tower `inside` view keeps Lina small. Sheets: out/blender/royals_<set>_sheet.jpg.

## Stage 4 plan (kept for reference): sets (to build, one world script each, named royals_*, listed in MODULE in storyboard.py)
Each new, Roblox-blocky, own palette and light; show a still of each with the cast. Plan with lab/world-old-souls.md.
zaiyh (2026-12-09): this is a longer video, so the sets must be VERY detailed, BIG and expanded, "like it's a whole world.
I want everyone to see it." See lab/lessons.md "Sets are big, detailed worlds": build beyond the frame on every side,
near/mid/far detail, distant landmarks; the academy, city road, gray streets and palace are one shared world map
(royals_world.py base the outdoor sets reuse). A wide establishing still plus a close still per set.
1. royals_courtyard: academy courtyard and castle front, white-and-gold banners (opening, the clash/fight).
2. royals_classroom: tiered royal classroom, Ordinaries' gray benches at the back.
3. royals_kitchen: academy kitchen / soup hall where Lina works (steam, pots).
4. royals_roof: academy roof at sunset (Ren and Lina).
5. royals_belltower: bell tower interior/top.
6. royals_hut: Ren's family hut with half a roof, Mom (worn, poor; cold light).
7. royals_streets: gray Ordinary streets (desaturated, overcast).
8. royals_palace: palace hall / crystal room (crystal on a plinth, royal crest).
9. royals_cityroad: royal city road (gold banners, crowd of gold students).
Props (data, not engine work): crystal, Lina's blue ribbon, gold thread, Dad's ring, cake, royal crest, gray light.
Engine work: none beyond the fight test's fire (done); per-expression faces for Ren/Lina only if zaiyh wants them.
FOR THE REAL SCENE (zaiyh): this fight test is a rough. In the actual royals render, add much more background and detail
everywhere: a fuller academy courtyard (props, stairs, statues, balconies with more watchers), more students with
varied looks and reactions, richer lighting and set dressing, more FX detail.

## Rage reference (zaiyh, 2026-12-10): refs/rage_reference.mp4
zaiyh's screen recording of an anime rage edit (TikTok, about 10 s), saved as the reference for Ren's rage at the
burning hut (technique only, not a copy). What it does, in order:
1. A one-frame flash of a screaming face, lit red and blue.
2. About 2 s of pure black (silence before the storm).
3. Cut to white: the hero stands still, head down, face in shadow, ash/petals falling around him.
4. A slow push-in on the shadowed face; hair and face become flat black-and-white ink shapes.
5. An extreme close-up of one eye: white, a tiny red pupil.
6. The eye blurs to white; the pupil turns into a black dot that grows.
7. Black again, then a screaming mouth lit purple glows up out of the dark.
For royals: Ren in front of the burning hut / as the gray light leaves Mom; ink-style frames, a tiny white-hot pupil
(his power is white), black holds, and the scream before "Everything went white."

### Audio fixes (2026-12-10)
- zaiyh: a hook word sounded cut short. Causes found: the pause cutter cut into soft word endings (now cuts only inside silence below -50 dB with 40 ms kept each side); "In" started at 0.00 s (now 0.3 s of silence first, all timings +0.3 s); the crystal crack + clang sat on "touched it, it" (now right after "cracked.", shots 4 and 90, via make_sounds.on()). The mixer now dips effects 6 dB while the voice speaks.
- Voice re-processed: rubberband (not atempo), adeclick, 70 Hz high-pass, de-esser. The old voice is kept as audio/narration_fast_atempo.wav.
- scripts/listen.py transcribes audio with faster-whisper and lists words that differ from the script or that it is unsure of (how Claude 'listens').

### Voice-over v2 (2026-12-10)
- New ElevenLabs take (Adam, Dominant/Firm, eleven v4) -> audio/narration_elevenlabs.mp3; v1 files kept as *_v1. Aligned 683/683, 256.6 s; sped up 1.5x with keep 0.255 (-4 dB first, no clipping), the last sentence at 1.2x (at 1.5x "light it" ran together). voice_check: no problems. Whisper hears every word (only spelling differences: Lena/Lina, Aldrich, 30, 10).
- Crashes go 150 ms after the word they follow (make_sounds.on); the ring split cracks on "split".
- 18:41 take (v3) replaces it: same checks pass, cleaner (noise 35 dB under the speech vs 31). Now audio/narration_elevenlabs.mp3; the 18:35 take is kept as *_v2.
- zaiyh: "don't make it as fast": now speed_up_voice ... 1.35 0.27 0.3 1.15 (243 wpm, was 272; mix 2:51, under 3:00). Studio pace target in voice_check stays 270 but royals uses 243.
- zaiyh: "as slow as it can go without trimming the script, remove any pitch alters": speed_up_voice ... 1.29 0.27 0.3 1.1 -> 232 wpm, mix 2:58.5 (the 3:00 limit). The stretch is tempo only (rubberband pitch=1, no formant setting, no de-esser). voice_check's 270 wpm pace WARN is expected for royals.
- "make it sound cleaner": voice EQ (-2.5 dB at 280 Hz, +2 dB at 3.5 kHz), 2.5:1 levelling, light de-esser (none move pitch); music 10 dB under the voice (--bed-db 10). A/B sent: A = rubberband (in use), B = atempo (VOICE_STRETCH=atempo, audio/narration_fast_B.wav).
- zaiyh picked B (atempo): "B is miles better". atempo is now the default in speed_up_voice.py; the mix in use is B (music 10 dB under).

## 2026-12-10 afternoon: speed, duel timing, captions
- Board renders 3.5x faster with the same pictures (613af35): the time was Blender re-evaluating the whole 17k-object scene on every parenting, not rendering. A kitchen set takes 159 s (was 549 s).
- The duel is re-timed to the slower voice: end_wide holds 96 frames, and shots 35/36 cut in at fight@20.7 and fight@22.1. The duel renders ALONE: beside a board set it ran out of VRAM.
- The palace book prints its names flat on the page; they used to read twice.
- Captions: `make_captions.py` writes captions.json, 307 phrases of 2-3 words timed to words.json, using the last video's rules and the script's own capitals. Rerun it after any voice change.
- Next: zaiyh reviews the new storyboard (all sets with the angle variants). After approval, the final renderer for royals (animated shots + duel pieces + captions.json + mix -> BlenderFinal).

## Music (zaiyh, 2026-12-10)
- Track: audio/music_the_demand_of_man.mp3 (zaiyh's violin piece "The Demand of Man"). Do NOT mix it in until the final render.
- It starts from its beginning when Ren sees the hut on fire: shot 75 "Our hut was burning", 126.44 s, and plays to the end of the video
  (silence before it; mix_audio.py loops music from t=0, so pad the track with 126.44 s of silence first, or add an offset).
- Other fixes today: the cake is a "cake" group in the streets set, hidden in shots 13 and 40 ("-cake"); only shot 73 is the birthday.
- Ren's "grin" (shot 40), approved by zaiyh 2026-12-10: his calm look stays, his cocky side shows. Brows in a V, narrowed
  eyes, a small closed smirk (Part131_grin.png; make_kit_faces FIXED marks surebrows, sharplids, smirk). Toothy grins were rejected.
- Final mix (2026-12-10): make_music.py builds audio/music_bed.wav (Fallen Down to 126.44 s, eased out over 0.5 s, then the
  violin from its start, both levelled alike); the bed cues after shot 75 are gone so the violin plays on to the end.
  Mix: mix_audio.py audio/narration_fast.wav (atempo B) words.json public/audio/royals.wav --music audio/music_bed.wav
  --sounds sounds.json --sfx-dir sfx --bed-db 10 --tail 2.0. The real duel renders with FT_SET=royals (out/fight_royals);
  plain fight_test.py without it is the old test arena.

## Moving re-render, 2026-12-11
Full video re-rendered with moving cameras (Old Souls grammar), natural stride walk, narration as inner voice (mouths only on quoted lines), rage aura + lightning on every frame. Frames in public/blender/royals_v2 (old frames in public/blender/royals kept). Out: out/royals_blender_v2.mp4 (280 MB), phone copy out/royals_blender_v2_phone.mp4 (24 MB, sent to zaiyh). Camera fixes: CAM_FIX for kitchen 47-52 (49 mcu, 51 medium on Lina), 58/72/91-95 set, 107 mcu (no glide: the push started inside the crystal). Waiting on zaiyh's review; known look-alikes: 60/67 (gold thread, no note prop), 82/85, 99/105, 101/106.


## Fire and smoke pass, 2026-12-11
House fire: connected cel flame sheets wrap the hut, climbing ~1.5 houses over the roof (zaiyh's house-fire reference), three drawings swapped on 2s, flickering light; more smoke (two rising columns, not overboard). All smoke moves (royals_rage.wisp / billow via DRIFT). Fire crackle in both fire scenes. Out: out/royals_blender_v3.mp4 (= out/Royals full render.mp4, 274 MB) and out/royals_blender_v3_phone.mp4. Full file delivered through the user's vidIQ upload storage (chat sends to the phone only up to 30 MB). Known look-alike: 45 vs 75 (same wide of the burning hut).


## v4, 2026-12-11
Shot 1 gold flicker was a z-fight (the palace's gold roof cone sat on the glass crown's top cap; lifted 6 cm in royals_world). Shot 7: a gray kid holding a broom by the courtyard brazier. Shot 73: Ren walks carrying the cake (walkCarry pose; the cake is parented to the walker for the shot). Out: out/royals_blender_v4.mp4 (= out/Royals full render v4.mp4), phone copy out/royals_blender_v4_phone.mp4; full size delivered via vidIQ upload.

- 2026-12-11: zaiyh couldn't hear the background track over the voice: music now 6 dB under the voice (--bed-db 6), replacing 10.

- v5 (2026-12-11): shot 1 re-rendered with the 2048 MB shadow pool (0 'Shadow buffer full', ceiling max frame change 8.8 -> 0.75); music 6 dB under. out/royals_blender_v5.mp4, phone copy, full size via vidIQ.

- v6 (2026-12-11): zaiyh: voice too loud. Music now 3 dB under the voice (--bed-db 3); audio swapped onto the v5 picture (out/Royals full render v6.mp4, phone copy royals_blender_v6_phone.mp4).

- v7 (2026-12-11): zaiyh asked for the same voice-to-music ratio as the reference 'reference videos/old-souls.mp4'. Measured (50 ms RMS, speech vs between-word level): old-souls 10.9 dB voice over music; ours matches at --bed-db 9 (10.9 dB). out/Royals full render v7.mp4, phone copy royals_blender_v7_phone.mp4.

- v8 (2026-12-11): zaiyh: music up a little. --bed-db 7 (measures 9.8 dB voice over music, old-souls is 10.9). out/Royals full render v8.mp4, phone copy royals_blender_v8_phone.mp4.

- v9 (2026-12-11): zaiyh: music up more. --bed-db 5 (8.6 dB voice over music). out/Royals full render v9.mp4, phone copy royals_blender_v9_phone.mp4.

- zaiyh approved the v9 mix (2026-12-11): 'Sounds great'. Royals mix stays at --bed-db 5.

- v10 (2026-12-11): shot 1 one continuous glide (the cut at frame 32 read as a quick clip) and the crown glass without refraction (the mirrors/pillars seen through it shook). Shot 1 frames 0-79 encoded alone (remotion --frames=0-79) and joined onto v9 from frame 80 (ffmpeg concat filter, re-encode crf 16): no full re-encode needed for a one-shot fix. Mirror band frame change median 0.49. out/Royals full render v10.mp4, phone copy royals_blender_v10_phone.mp4.

- v11 (2026-12-11): the 'mirrors' zaiyh saw shaking were the rib banners seen from inside; removed from royals_palace (other palace shots still show them in their old frames). Shot 1 re-rendered and spliced onto v9 again. Band frame change median 0.41, max 0.76, no jumps. out/Royals full render v11.mp4.

- zaiyh loves v11 (2026-12-11): 'I love it'; no other part needs re-rendering (the other palace shots stay as they are). Frames and earlier outputs kept until zaiyh says it's final.

- FINAL (2026-12-11): zaiyh: 'The 11 is the final.' Final video: out/Royals full render v11.mp4.

- v12 (2026-12-11): zaiyh: 'the voice isn't synced on the duel'. The fight@ offsets were set for an older, slower voice, so the duel's moments landed on the wrong lines (fire on 'Just enough', no fire on 'walked right through it'). Re-matched by content (duel frames: 0 sneer, 30 Ren, 70-135 standoff, 160-188 fire, 190-235 walk through, 282-291 eyes glow, 294-340 clash/hit, 430-485 floor, ~490 cheek, 590-629 red face): fight@0, 8.53, 3.33, 5.27, 6.4, 9.8, 15.17, 17.73, 19.93 for shots 26-35. Frames copied over royals_v2 (assemble.py only copies missing ones), duel 1213-1641 encoded alone and spliced into v11. out/Royals full render v12.mp4.

- v13 (2026-12-11): duel in order with the charge/clash once (zaiyh saw it twice in v12): fight@0, 1.9, 3.133, 5.27, 6.47, 9.133, 15.17, 17.73, 19.93. Stand-up shot (ald_fury, duel frames 588-627) re-rendered without depth of field or motion blur into out/fight_royals_fix (zaiyh: 'it blurs when he stands up'); the old duel frames are kept. out/Royals full render v13.mp4.

- FINAL (2026-12-11): zaiyh: v13 is the final (replaces v11). Final video: out/Royals full render v13.mp4.

- v14 (2026-12-11): zaiyh: remove 'The Demand of Man' and use leberch 'suspense-tension' (audio/music_suspense_tension.mp3) instead, from shot 75 to the end (make_music.py); Fallen Down unchanged before it; --bed-db 5. Sound only, on the v13 picture: out/Royals full render v14.mp4, chat copy out/Royals final v14 1080p.mp4 (HEVC, 28 MB). zaiyh: check the track's licence for publishing.

- FINAL (2026-12-11): zaiyh: v14 is the final (replaces v13; v13 picture with the suspense-tension music). out/Royals full render v14.mp4, chat copy out/Royals final v14 1080p.mp4.

