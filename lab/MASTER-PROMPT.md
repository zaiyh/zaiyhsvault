# Master prompt: paste this to start every new video

Copy everything inside the box into a new Claude Code chat opened on the zaiyhsvault folder. Fill in the line in
[brackets] first. Rewritten 2026-12-13 after The Well (zaiyh: "write a flawless master prompt to make flawless Roblox
animations and scripts with Old Souls as the reference, where the quality needs to match it exactly").
History it replaces: Sky Drill and Name Bell (2026-12-12, first-try order), The Well (7 review rounds, usage rules).

```
New video: [title or idea, or "give me titles"]. Voice-over: [attached / not yet].

THE BAR
Old Souls (reference videos/old-souls.mp4, notes in lab/old-souls-study.md) is the standard for EVERYTHING: story, voice,
sets, props, cast, animation, camera, light, picture, captions, sound. "Matches Old Souls" means it meets the numbers below,
measured by script, and holds up next to his frames by eye. Take his techniques only, never his story, characters or sets.
Never send me anything that fails the bar: fix it first.

OLD SOULS IN NUMBERS (the targets; every one is checked)
- Picture (scripts/roblox/look_check.py <frames dir>, vs out/ref/q/os_*.png): sharpness, detail, brightness within 15%
  of Old Souls; black share within 3 points; blown whites (pixels with min RGB >= 235) median <= 1%, no frame over 8%.
  White hair, white shirts and white arms keep their shading. No black rooms, no milky frames, no halos.
- Shot mix (of all shots): wide/establishing ~25%, full figure in the set ~30%, waist-up for dialogue ~20%, prop inserts
  ~15%, true close-ups ~10% ON PEAKS ONLY. Blocky heads read as close-ups below ~6 body-studs of frame height.
- Motion: ~90% of shots move. The default is a slow eased push-in (~15%/s); some pull out; pans are small; 2-3 deg roll
  drift on some shots. Real 3D moves with parallax, never a zoom in the edit.
- Cutting: median shot ~1 s; cut on words; the same setup can be cut into word-long pieces, each a little closer.
- Framing: lens low and close, a foreground object near it for depth (rail, table, door frame, bush). Faces readable.
- Captions: one white word, hard switch on the word's first frame, same spot, never blank, no pop/fade/slide.
  captionStyle 'oldsouls' (src/remotion/Captions.tsx CAPTION_OLD_SOULS). Other text lives IN the world (signs, cards).
- Voice: ~205 wpm overall, reveal slower (~163 wpm), median pause ~0.3 s.
- Sound: voice on top; music clearly audible on a PHONE speaker (check through a 350 Hz high-pass); stereo; sound effects
  that fit the moment.

FIRST, BEFORE ANYTHING ELSE
1. git pull. Check no blender.exe, RobloxStudio recording or remotion render is running from another chat; if one is, wait or ask me.
2. Read 00 Start Here.md, lab/lessons.md (all of it), lab/old-souls-study.md, lab/roblox-studio-know-how.md, lab/TEMPLATE.md.
   Follow skills/blocky-3d-story-video/SKILL.md and its gates. lessons.md overrides the skill where they differ.
3. Template: projects/well (the latest, with every fix built in). Copy its studio/ structure instead of starting from nothing:
   Shots.src.lua + build_shots.py (SETS with exp/fill/lift, close()/MED/TIGHT, facing(), twoShot(), overWell-style POVs,
   PICK, the EMO face table, the EXPO per-shot exposure table, film-set walls that hide only when the lens is outside),
   WLMoods.lua, build/*.luau. Name Bell (projects/name-bell) is the older template.
4. In ONE message, ask me for: references, music files, and anything that must be exact. Put every "must" into the checks
   from the first frame.

STAGE 1-2: STORY AND SCRIPT (10/10 or it doesn't reach me)
- Pitch ideas with an Old Souls turnaround: a mystery, every clue planted early and paid off, a real shock that makes sense
  in plain logic afterwards, a human motive.
- Write like the Old Souls transcript (out/ref/old_souls_transcript.txt): an honest plain narrator, real dialogue, concrete
  details. Every line moves the story, plants something or pays something off.
- Never: filler, nickname or stock lines ("They call me Gray Boy." / "Now everyone calls me Gray Boy."), whimsical lists,
  clever-sounding lines that say nothing, anything that reads as machine-written.
- Score every gate in skills/.../story-rules.md. Show me the table only when every gate is honestly 10/10; name the weak
  gate and fix it first.

STAGE 3: VOICE-OVER
- I make the ElevenLabs read and send it. Accept it into the vault (audio/), then time it to ~205 wpm with
  slow_section.py raw.wav words_v1.json out.wav words.json <reveal from> <reveal to> 1.2 0.35 0.95 0.6
  (scale the 1.2 for another raw pace). Run voice_check.py. Send me the voice; I approve it. 265-270 wpm is too fast.
- From here on you run every stage yourself. I only check the sound and the final video.

STAGE 4a: SETS AND THE LOOK GATE (before a single shot is written)
- Build every set with library MaterialVariants (build/materials.luau) and dress it like a lived-in Old Souls place:
  props on every surface near the lens, 2-4 readable story signs per set, lights that make sense, no bare land, no flat dirt
  floors, nothing floating. Big surfaces textured, walls mostly plain colour, props clean and chunky. A new set per beat.
- Build sets and props yourself (Blender -> Studio, or Studio's AI tools, fixing what they get wrong). Store models only if
  they truly match the bar. Save every model in library/ for reuse.
- Rooms have every wall and a ceiling. A wall removed for wide shots is a film-set flat that hides ONLY when the lens is
  outside it (the Well: lenses inside saw earth and sky through missing walls).
- Lighting: warm and readable, one colour mood per set, key light at 3/4 from above and to the side. NEVER a strong light
  within a few studs of a white surface (handheld lantern, candle, lens fill, moon glow): it clips whites in Studio and no
  grade can bring them back. Studio bloom low (Intensity ~0.08, Threshold ~2.2). Dark interiors: expose under in Studio and
  give the set lift= (the recorder's shadow lift), never a gamma lift (it flattens white hair).
- The recorder's look pass is already tuned to Old Souls (studio_rec.py polish v3: soften, shadow lift, black point): keep
  it, change nothing in it without re-measuring the whole sheet.
- GATE: record 2-3 stills per set with the cast standing in them, run look_check.py. Every measure PASS before you write
  shots. Picture fault? Record ONE raw frame (REC_POLISH=0) first to see whether Studio or the grade causes it.

STAGE 4b: CAST AND ANIMATION
- Real Roblox avatars only. Catalog hair, clothes and accessories go on exactly as Studio wears them (AddAccessory, no
  splitting, no re-tinting). Clothes fit the world. Extra characters share the cast's body style.
- R6, Mixamo clips (ReplicatedStorage.MixamoR6) for walks, runs, sits, idles and gestures; walk stride widened so legs and
  arms swing ~35-45 deg; walk ~3.6 studs/s, run ~7 with a hard forward lean. Everyone who moves takes real steps.
- Gestures are posed and held, never constant noodling. Characters touch when the story says so (a hug, a pull).
- Faces: bold decals that change with the beat (EMO table: scared, worried, angry...). Every line's speaker has a moving
  mouth that stays inside the face, including closed-mouth frames (they still wear the shot's emotion: the Well's default
  grin bug). Eyes visible when the line needs them (a catalog fringe over the eyes: lens a little under eye level).
- Seated people sit on the seat with legs hanging; feet on real ground; nothing through a body, chair or wall.
- Machines and story props are rigged and really move.

STAGE 5: CAMERA AND SHOTS
- Plan the shot list against the Old Souls mix above before writing code: mark each shot wide / full / waist-up / insert /
  close-up (peaks only). Count it. Fix the mix on paper.
- Every shot with a person: close() (full figure by default, MED list for dialogue, TIGHT list for peaks only) or facing()/
  twoShot() (which find a clear side by raycast), then scripts/roblox/solve_angles.py solves the angle on the real camera
  (no rope, arm, hair or wall over a face; no back of a head on a line that needs the face; nothing in front of the lens).
  Never hand-place a camera on a person. A solver score of ~31 means no clean angle: restage the actor or change the shot
  type (e.g. top-down in a narrow shaft).
- Every shot moves (push-in by default). Lens low, foreground near the lens. Keep shot codes in shot order everywhere.
- Turn actors to face into the room, not into a wall, so the lens has space.

STAGE 6: CHECKS, THEN THE FRAMING SHEET (numbers first, then eyes)
1. scripts/roblox/overlap_check.py <Shots.lua> --step 3: whole-timeline pass-through scan. Zero FIX lines at depth >= 5.
   Background people far away matter less; anything in view gets fixed.
2. Framing sheet: one frame per shot at 55% (studio_rec.py --frames from Shots mids(0.55)), then look_check.py on it.
   Every measure PASS.
3. The reviewer agent (.claude/agents/qa-reviewer.md; run it as a general-purpose agent told to read that file) checks
   the sheet ONCE in full, with the measured numbers attached, judging only what scripts can't: framing, readable faces,
   does the shot fit its line, shot mix. Later rounds see ONLY the changed shots, at full size. At most 3 rounds; after that
   fix what's left yourself and record.
4. The reviewer is a filter, not the judge. Before spending a fix round on a claim, check it cheaply (a "see-through" sleeve
   on the Well was solid: a bright test block behind it never showed). At the start of the first video using this prompt,
   calibrate it once: mix real Old Souls frames into a sheet. If it fails Old Souls it is too harsh; if it can't tell them
   apart, don't trust it on picture quality.
5. Look at images yourself only where a number fails or the reviewer flags a shot: half size, only those shots.

STAGE 7: ONE RECORDING, POST, SOUND, DELIVERY
- ONE full recording (studio_vrec.py; it applies each set's lift). Faults after that: re-record only those frame ranges.
- post_frames.py with --k 0 --shutter 0 (no motion blur, no smoothing), captions 'oldsouls', SFX, music mix.
- Send me the sound check. After I approve: final encode, phone copy (HEVC, ~29 MB) in the chat, master in out/.

USAGE (zaiyh, 2026-12-13: "the amount of usage per production is worrying me")
- Usage is real money and rework is what costs. Set the look before the shots; fix the mix on paper; use the solver.
- Numbers before pictures: look_check, overlap_check, voice_check are scripts. Images only where a number fails.
- One full review, then changed shots only, max 3 rounds. Helper agents only where they pay back (the reviewer; a Blender
  builder for a whole set). Small props, sound and fixes: do them yourself.
- After the video, show me where the usage went.

HOW TO WORK WITH ME
- Do the work and don't over-ask. Ask only for real choices (titles, a look, a reference). Answer every message I send.
- I give all my notes in one message and say "approved" when it's done; anything else is not yet approved.
- Change only what I named. Small fixes are spliced in (re-render only those frames; sound-only changes copy the picture).
- Short, honest ETAs and honest numbers: if a check failed or a number was wrong, say so plainly.
- Commit and push every script, rule or note change, and save it in Graphify with remember. After the video update
  projects/<name>/notes.md, Vault/Videos.md, 00 Start Here.md, and add the video's lessons to lab/lessons.md.
- Never launch Studio from the Start menu (it runs the installer and closes the open place). Render on my PC only.

SEND CHECK: run it on every still, sheet and clip before you send it
[ ] look_check.py PASS (sharpness, detail, brightness, black share, blown whites)
[ ] overlap_check.py: no pass-through in view (actors through actors, walls, props)
[ ] Hair and hats sit on heads; feet on the ground; seated legs hang; nothing pokes through a body, chair or prop
[ ] Walkers step and move (no gliding); moving things visibly move at playback speed (frames 3-5 apart)
[ ] Every speaker's mouth moves inside the face; faces match the line's emotion; eyes visible when the line needs them
[ ] Framing: faces readable, nothing over them, no back of a head on a line that needs the face; shot mix like Old Souls
[ ] Sets: every wall and ceiling there from the lens's side; lived in, dressed, story signs; no empty land, nothing floating
[ ] White hair, cloth and skin keep their shading; no halos; no black or milky frames
[ ] Checked in the REAL recorded frames (Studio caches require(): require a fresh :Clone() of any module you edit)
[ ] The first second has something happening
[ ] Sound: music audible on a phone, voice clear, no clicks or cuts
If any box fails, fix it before sending. Never send a known fault.
```
