# Master prompt: paste this to start every new video

Copy everything inside the box into a new Claude Code chat opened on the zaiyhsvault folder. Fill in the line in
[brackets] first. Rewritten 2026-12-13 after The Well (zaiyh: "write a flawless master prompt to make flawless Roblox
animations and scripts with Old Souls as the reference, where the quality needs to match it exactly").
History it replaces: Sky Drill and Name Bell (2026-12-12, first-try order), The Well (7 review rounds, usage rules).

BEFORE THE NEXT STORY: PREP CHAT (paste this box first, in its own chat, once; skip it when lab/prep-done.md exists)
~~~
Prep for the next video. Read lab/MASTER-PROMPT.md in full (THE WELL v1: WHAT NOT TO DO, OLD SOULS CAMERA GRAMMAR, WHO
CHECKS WHAT), lab/old-souls-study.md, lab/roblox-studio-know-how.md and the Well post-mortem at the top of lab/lessons.md.
Build three things, test each, commit and push each, and save the key facts in Graphify with remember:
1. Old Souls reference clips: out/ref/os_clips/ is DONE (23 clips + index.md, 2026-12-13); add clips only if a shot type is missing.
   (Was: about 20 clips with index.md: about 20 clips of 1-4 s, each with
   its timestamp, shot type, lens height, foreground and what the people are doing. Every shot list row points at one.
2. Old Souls camera kit (library/, with a README): a low eased push-in with foreground, travel-with-walker, a jump-cut
   push, an over-the-shoulder shot, an establishing wide. Each helper keeps the lens out of parts along the WHOLE move.
   Test each on an existing set: overlap_check zero LENS lines; record frame by frame with studio_rec; video_check
   motion >= 70% of Old Souls, nothing frozen, no pops. These replace close()/facing() as the default.
3. Action library (library/, with an index): ~15 R6 actions so nobody stands idle (point, carry, reach, turn and look,
   shout, hug, pull someone along, sit down/stand up, climb a ladder, kneel, knock, drop, wave, startled, cry), from
   the Mixamo clips where possible, converted like the walk. Each plays correctly in Studio.
Then send me ONE phone clip (15 s or less) of the camera kit and actions beside an Old Souls clip, for my yes.
When I say yes, write lab/prep-done.md listing what was built and where.
~~~

```
New video: [title or idea, or "give me titles"]. Voice-over: [attached / not yet].

THE BAR
Old Souls (reference videos/old-souls.mp4, notes in lab/old-souls-study.md) is the standard for EVERYTHING: story, voice,
sets, props, cast, animation, camera, light, picture, captions, sound. "Matches Old Souls" means it meets the numbers below,
measured by script, and holds up next to his frames by eye. Take his techniques only, never his story, characters or sets.
Never send me anything that fails the bar: fix it first.

WHO CHECKS WHAT (zaiyh, 2026-12-13, after The Well: "when the videos come out, I need to be able to check those ... the
recording failed, you have him check it? No, have me check it.")
- The reviewer agent checks PAPER and STILLS only: the shot list, storyboard, framing sheets, look stills, and the numbers.
  It never stands in for zaiyh on anything that moves.
- zaiyh checks EVERY VIDEO: every test clip, the first-scene clip, the draft motion cut and the final. Nothing goes to the
  next stage on a video until zaiyh says it's good. Before sending him a video, it must pass every automatic check
  (video_check, look_check, overlap_check LENS) and the SEND CHECK, so he only sees videos that are worth his time.
- Send videos as phone copies (HEVC, small): short test clips <= 15 s, with an Old Souls clip of a similar beat beside it
  when the clip is about camera or motion. Say in one line what to look at.
- The video checkpoints, in order (each waits for zaiyh's yes):
  V1. FIRST SCENE: as soon as the first set, cast and its shots work, a 10-15 s clip of that scene, side by side with
      Old Souls. It shows camera, movement, look and pace before anything else is built.
  V2. DRAFT MOTION CUT: the whole video, small and fast, with the voice and music. It shows pacing, shot flow and length.
  V3. FINAL: after the final frame-by-frame recording, post, captions and mix.
  A "no" with notes means fix exactly those notes and resend only what changed.

OLD SOULS IN NUMBERS (the targets; every one is checked)
- Picture targets come from his three 1080p videos (reference videos/os-ghost/hexed/skins-1080.mp4), NOT from
  old-souls.mp4: that copy is 360p and its compression softens detail, kills grain and invents little lights
  (scripts/roblox/ref_compare.py, 2026-12-13). Old Souls (and os-stitched-360) = pacing, camera, shot mix and by eye only.
- Picture (scripts/roblox/look_check.py <frames dir>, vs the 1080p videos): sharpness, detail, brightness within 15%;
  black share within 3 points; blown whites (pixels with min RGB >= 235) median <= 1%, no frame over 8%.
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
3. Code to reuse (NOT a style to copy): projects/well/studio has the plumbing (SETS with exp/fill/lift, the EMO face table,
   per-shot EXPO, film-set walls that hide only when the lens is outside, build_shots.py, M.lifts) and projects/name-bell the
   older structure. Their SHOTS are the example of what not to make (THE WELL v1: WHAT NOT TO DO). Design every shot new
   from OLD SOULS CAMERA GRAMMAR. Sky Drill, Royals and Liars Blue did well on YouTube: their pacing is the bar too.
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
- LENGTH: at most ~600 words (2:30-3:00 at 205 wpm; Old Souls is 2:52). Show me "N words = M:SS" with the script, every
  time. The Well's 772 words gave 3:48 and zaiyh called it "extremely long".

STAGE 3: VOICE-OVER
- I make the ElevenLabs read and send it. Accept it into the vault (audio/), then time it to ~205 wpm with
  slow_section.py raw.wav words_v1.json out.wav words.json <reveal from> <reveal to> 1.2 0.35 0.95 0.6
  (scale the 1.2 for another raw pace). Run voice_check.py. Send me the voice; I approve it. 265-270 wpm is too fast.
- From here on you run every stage yourself, and I check every video (WHO CHECKS WHAT: V1 first scene, V2 draft motion cut,
  V3 final). The reviewer checks paper and stills.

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
- Sets use real Roblox materials (plaster, fabric, carpet, wood, brick, slate), like his 1080p sets: no all-smooth-plastic.
- TUNING GATE (zaiyh, 2026-12-13: "why are you not making sure they're correct before doing this"): record 6 stills per set
  with the cast in them and run scripts/roblox/tune_check.py (14 targets: blacks, warmth, brightness, contrast, colour,
  little lights, grain, edges, flat area, sharpness, detail). Find the recorder settings with tune_search.py on raw frames
  (REC_POLISH=0). EVERY target PASS before any full recording or any clip goes to zaiyh.
- GATE: then run look_check.py on the same stills. Every measure PASS before you write shots. Picture fault? Record ONE raw frame (REC_POLISH=0) first to see whether Studio or the grade causes it.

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
- Write the shot list as a table BEFORE code: shot | words | seconds | size | lens height and angle | who | WHAT THEY DO |
  camera move | foreground. Check it on paper against OLD SOULS CAMERA GRAMMAR and the WHAT NOT TO DO rows 4-11: median
  <= 1.3 s, none over 3 s, an action in every shot, <= 2 POVs, no setup more than twice in a row, no-face shots <= 1 s,
  close-ups only on peaks. Count it. Fix the mix on paper.
- Put 6 of our planned frames (one per set) next to 6 Old Souls frames of similar beats (out/ref/os_shots/) and compare
  lens height, framing, foreground and how busy the frame is. If ours look different, change the plan, not the reference.
- Every shot with a person: close() (full figure by default, MED list for dialogue, TIGHT list for peaks only) or facing()/
  twoShot() (which find a clear side by raycast), then scripts/roblox/solve_angles.py solves the angle on the real camera
  (no rope, arm, hair or wall over a face; no back of a head on a line that needs the face; nothing in front of the lens).
  Never hand-place a camera on a person. A solver score of ~31 means no clean angle: restage the actor or change the shot
  type (e.g. top-down in a narrow shaft).
- Every shot moves (push-in by default). Lens low, foreground near the lens. Keep shot codes in shot order everywhere.
- Turn actors to face into the room, not into a wall, so the lens has space.

STAGE 5b: V1 FIRST-SCENE CLIP (zaiyh checks)
- When the first set, its cast and its shots work: overlap_check (zero LENS lines), then record that scene (10-15 s) frame
  by frame, run video_check on it (motion, frozen, pops) and look_check, then send zaiyh the phone copy beside an Old Souls
  clip of a similar beat. Build the rest only after his yes. His notes on this clip apply to every later scene.

STAGE 6: CHECKS, FRAMING SHEET, DRAFT MOTION CUT (numbers first, then eyes)
1. scripts/roblox/overlap_check.py <Shots.lua> --step 3: whole-timeline pass-through scan. Zero FIX lines at depth >= 5.
   Background people far away matter less; anything in view gets fixed. ZERO "LENS" lines (camera inside or against a
   part anywhere in a move). Every "no face in view" range is an insert its line names, <= 1 s, or it is re-shot.
2. Framing sheet: the first, middle and last frame of every shot (studio_rec.py --frames), then look_check.py on it.
   Every measure PASS.
3. The reviewer agent (.claude/agents/qa-reviewer.md; run it as a general-purpose agent told to read that file AND this
   whole prompt) checks the PAPER AND STILLS once in full: the shot list, the framing sheet, and the numbers from
   look_check and overlap_check. It judges what scripts can't: framing against Old Souls, readable faces, an action in
   every shot, does the shot fit its line, repeated setups. Later rounds see ONLY the changed shots. At most 3 rounds;
   after that fix what's left yourself.
4. The reviewer is a filter, not the judge. Before spending a fix round on a claim, check it cheaply (a "see-through" sleeve
   on the Well was solid: a bright test block behind it never showed). At the start of the first video using this prompt,
   calibrate it once: mix real Old Souls frames into a sheet. If it fails Old Souls it is too harsh; if it can't tell them
   apart, don't trust it on picture quality.
5. V2 DRAFT MOTION CUT (zaiyh checks): record the whole video fast and small (studio_vrec is fine for this draft), with
   the voice and music. Run video_check.py <dir> --cuts <starts.txt> (motion, shot length, pops, running time; its
   frozen-frame line only counts on final frames). Fails are design faults (static or long shots, lens paths): fix the
   shot list, not the grade, until it passes. Read the 1-fps sheets yourself. Then send zaiyh the phone copy. The final
   recording starts only after his yes.

STAGE 7: ONE RECORDING, POST, SOUND, V3 FINAL (zaiyh checks)
- ONE final recording with studio_rec.py (frame by frame, ~1 s a frame: start it, it runs unattended; it applies each set's
  lift and cannot drop or drift). studio_vrec live recording is for drafts only (The Well: 10% frozen frames, 1.4 s drift,
  smeared textures). Faults after that: re-record only those frame ranges.
- WATCH GATE before zaiyh gets the final: video_check.py on the final frames (every line PASS), look_check.py PASS, and
  YOU read 1-fps contact sheets of the WHOLE video (one frame per second, shot codes on them) plus the first and last
  frame of every shot. Any fault: fix, re-record that range, run the gate again.
- post_frames.py with --k 0 --shutter 0 (no motion blur, no smoothing), captions 'oldsouls', SFX, music mix.
- V3: send zaiyh the phone copy (HEVC, ~29 MB) for picture and sound together; the master stays in out/. Sound-only notes
  re-mix and copy the picture; picture notes re-record only those shots.

THE WELL v1: WHAT NOT TO DO (zaiyh scrapped it, 2026-12-13: "extremely laggy and buggy ... textures glitching ... camera
angles nothing like Old Souls ... 3:48 extremely long ... no mistakes, that's what we said". Use it as the example of what
never to make. Every row was measured on its frames; every fix is a gate below. Post-mortem: lab/lessons.md.)
 WHAT WENT WRONG                                    | THE FIX (a gate, not a hope)
 1  Camera went through walls, trees, shelves,      | overlap_check.py now also scans the LENS on every 3rd frame of every
    the well lid, actors mid-move: 41 pops, 36      | shot: lens inside a part, a part within 2.2 studs ahead. Zero LENS
    shots. Only the 55% frame was ever checked.      | lines or the shot is re-pathed. Check moves from first to last frame.
 2  10% frozen frames, freezes up to 1.3 s (OS 2%): | Final frames come from studio_rec.py (frame by frame, cannot drop).
    the live recorder (studio_vrec) dropped poses.  | studio_vrec only for drafts. video_check.py: frozen <= 2%.
 3  Textures smeared and crawled every frame:       | Same cause: Studio's compressed live video + polish's smoothing. Judge
    compressed live video + bilateral smoothing.     | any look filter on a PLAYED clip of 60+ frames, never on stills.
 4  Nobody moved: 80 of 123 shots near-static,      | Every shot has an action: walk, turn, point, carry, reach, react, look
    people stood facing the lens arms out (A-pose).  | round, sit, climb. No idle A-pose ever. Background people move too.
    Motion 31% of Old Souls.                         | video_check.py: motion inside shots >= 70% of Old Souls.
 5  Camera nothing like Old Souls: slow, eye level, | Shot list designed against his grammar (below) before any code, and a
    waist-up, centred, the Name Bell close()/facing()| strip of our frames placed next to his frames at the same story beat.
    helpers everywhere. Judged by a reviewer tally.  | The helpers are tools, not a style: every shot is chosen, not default.
 6  Shots 1.8 s median, up to 3.8 s (OS ~0.8 s);    | Cut on words: a line of 2+ s is 2-3 angles (or a jump-cut push).
    32 cuts/min vs 78.                               | video_check.py: median <= 1.3 s, no shot over 3 s.
 7  3:48 long (OS 2:52): 772-word script at 205 wpm.| Script <= ~600 words. State the running time (words / 205 min) with the
                                                     | script BEFORE zaiyh approves it. Target 2:30-3:00.
 8  Shots with nobody in them for 2-4 s: empty      | No-face shots max 1 s each and only as inserts that name the line
    room (G5 4 s), pipes (F11 3 s), a note macro    | (the candle, the lid). overlap_check prints "no face in view": each one
    (F12 3 s), jars and name cards (F10), a facade.  | is justified by its line or replaced.
 9  The same setup over and over: Gran facing the   | No setup used for more than 2 shots in a row; each set gets wide, full,
    lens in the room ~20 times; J12/J13 the same    | low 3/4, over-shoulder, insert. Count setups per set in the shot list.
    head-from-below for 7 s; 12 shaft POVs at the end|
 10 Shaft and rim POVs: tunnels of blown-white      | Max 2 POV shots per video. No surface within 3 studs of a light (whites
    rings, half the frame stone, tiny figures.       | clip); a POV frames a FACE, never a ring of wall.
 11 Giant faces cut at the frame (Tom, Gran, kids   | Close-ups only on the 3-5 peak lines, framed eyes-to-chin, head whole.
    from below cut at the eyes), big hats cropped.  |
 12 Bodies wrong: legs splayed while walking (G2,   | Walks use the Mixamo walk on flat ground; check a walking clip PLAYED.
    G10), people overlapping (G16, H2), the lantern | Held props attached to the hand and visible as the object (lit glass).
    a floating black block.                          |
 13 Full recording drifted 1.4 s out of step at the | Proof of sync on the final frames: compare 1 frame per shot with a
    end; the drift was found only after it was sent.| studio_rec frame (done automatically when final frames ARE studio_rec).
 14 Sent without anyone watching it start to end.   | zaiyh checks every video (V1, V2, V3). Before each: video_check
                                                     | + 1-fps sheets read by you. Stills passing
                                                     | is not a video passing.
 15 7 review rounds on stills, then the faults that | The reviewer checks paper and stills (first/mid/last frame per shot,
    mattered were never reviewed.                    | sheets + video_check numbers), with this whole prompt as its brief.

OLD SOULS CAMERA GRAMMAR (what the shot list is built from; from lab/old-souls-study.md)
- Lens LOW (hip to chest height) and CLOSE to the subject, wide-ish lens, a foreground object near the lens (rail, table edge,
  bush, door frame, a shoulder). Looking slightly UP at people. Never a lens at a ceiling corner looking down.
- People DOING something in every shot, framed full figure or waist-up IN their set with the set readable behind them.
- Camera always moving (measured on his 139 shots, 2026-12-13): 66% push in (median 17%/s, about 19% closer per shot),
  14% pull out, 11% static; ~5 deg roll drift on 20% of shots; travel with walkers (backwards in front of them or beside
  them); whip moves on action.
- Shots: median 1.07 s (half of them 0.75-1.57 s), cut on words; a long line becomes 2-3 angles or a jump-cut push.
- Reference clips: out/ref/os_clips/ (23 clips, index.md: type, measured move, what to copy). Every shot-list row names
  the clip it copies.
- Mix: wide/establishing ~25%, full figure ~30%, waist-up ~20%, insert ~15% (<= 1 s each), close-up ~10% (peaks).
- Each set: one wide that shows where we are, then the coverage. Crowds packed tight and moving.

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

RECORDING GATE (zaiyh 2026-12-14, after Star Gap V2 was recorded at full quality before the storyboard was sent):
a hook (.claude/settings.json -> scripts/hooks/rec_gate.py) blocks studio_rec.py until projects/<video>/gates.json has
"storyboard_sent" and "reviewer_run" filled in, and blocks full-quality --tiles runs over 15 s until "v2_yes" holds
zaiyh's own words. Fill each gate only when it really happened. At the start of every stage, re-read its section here.
Two more hooks (zaiyh 2026-12-14, "make the workflow structured"):
- scripts/hooks/session_brief.py runs at every session start AND after compaction: it prints the live video's gates
  (script_yes, voice_yes, look_gate, plan_yes, v1_yes, storyboard_sent, reviewer_run, v2_yes, v3_yes) and which
  MASTER-PROMPT section to re-read next. New video: create projects/<video>/gates.json with those keys and "sent": {}.
- scripts/hooks/send_gate.py blocks sending any video file until gates.json "sent" has that file name with what passed
  ("video_check PASS, look_check PASS, overlap 0 LENS, sheets read").

SEND CHECK: run it on every still, sheet and clip before you send it
[ ] tune_check.py PASS on the set's 6 stills (all 14 targets) before any full recording
[ ] look_check.py PASS (sharpness, detail, brightness, black share, blown whites)
[ ] video_check.py PASS on the final frames (frozen <= 2%, no pops, motion >= 70% of Old Souls, median shot <= 1.3 s, none
    over 3 s, running time <= 180 s)
[ ] overlap_check.py: zero LENS lines (camera never inside or against a part, first to last frame of every shot)
[ ] shot_mix.luau + shot_mix.py PASS: the REAL on-camera sizes (not the paper) hit the mix, every set opens with a wide
    that shows it off, no shot closer than its paper size (zaiyh 2026-12-14: "you didn't show the scenery and nice set
    we've built ... the same mistake every single video": Star Gap V2's paper said 18% wides, the camera gave 9%)
[ ] Every shot: someone doing something; no idle A-pose; no empty-set shot over 1 s; <= 2 POVs; no setup 3 times in a row
[ ] Watched start to end: 1-fps sheets of the whole video read by me; nothing in WHAT NOT TO DO appears. Then zaiyh checks it.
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
