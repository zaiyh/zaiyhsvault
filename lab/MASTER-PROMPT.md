# Master prompt: paste this to start every new video

Copy everything inside the box into a new Claude Code chat opened on the zaiyhsvault folder. Fill in the two lines in
[brackets] first. Written 2026-12-12 from Sky Drill, updated the same day after Name Bell (4+ hours, ~15 fix rounds: the goal now is FIRST TRY).
Template video: projects/name-bell (zaiyh: "keep this as a template"). Copy its studio/Shots.lua structure (SETS, close(),
PICK, EMO faces) and build/ scripts (materials.luau, belfry_dress.luau) instead of starting from nothing.

```
New video: [title or idea, or "give me titles"]. Voice-over: [attached / not yet].

FIRST, BEFORE ANYTHING ELSE
1. git pull. Check no blender.exe, RobloxStudio recording or remotion render is running from another chat; if one is, wait or ask me.
2. Read 00 Start Here.md, lab/lessons.md (all of it, especially the Royals and Sky Drill post-mortems), lab/TEMPLATE.md,
   lab/old-souls-study.md and lab/roblox-studio-know-how.md. Follow skills/blocky-3d-story-video/SKILL.md and its gates.
3. The QA reviewer agent (.claude/agents/qa-reviewer.md) and auto-checks (qa_check.py) exist: use them. The reviewer runs the
   SEND CHECK on every still, sheet and clip before I see it. I only check the sound and the final video.

USAGE AND THE REVIEWER (zaiyh, 2026-12-13, The Well: 7 full reviews at ~170-280k tokens each; "the amount of usage per
production is worrying me", "how can this agent be accurate")
- Usage is real money. Rework is the cost: set the look on the sets BEFORE writing shots, never re-light 123 shots at the end.
- Numbers before pictures: metrics, blown-white %, overlap scan are scripts. Open an image only when a number fails,
  half size, only the shots in question.
- The reviewer is a filter, not the judge. It is often right (blown whites, cut faces) and sometimes wrong (called a solid
  sleeve see-through; verdicts drift round to round). Verify a claim cheaply before spending a fix round on it (e.g. a
  bright test block behind a "see-through" part). zaiyh is the final judge.
- Give the reviewer the measured numbers; it judges only what scripts can't: framing, readable faces, does the shot fit the line.
- Next video, at the start: calibrate it once by mixing real Old Souls frames into a sheet. If it fails Old Souls, it is
  too harsh; if it can't tell them apart, don't trust it on picture quality.
- After the video: show zaiyh where the usage went.
FIRST-TRY ORDER (Name Bell lost hours doing these late; do them in this order, each gate passed before the next)
1. Sets: build with library MaterialVariants (build/materials.luau: Brick->LIB_StoneWall, Wood->LIB_Timber, planks, flagstone)
   and dress them (lanterns, clutter, signs of life). No set without textures.
2. Look gate: record 4 stills (one per set), run the quality metrics against Old Souls frames (out/ref/q/os_*.png):
   sharpness, detail, brightness, black share must be within ~15% of Old Souls. Key light at 3/4 from above and to the side,
   NEVER a fill at the lens (flat white faces). No motion blur. The recorder's look pass (studio_rec polish v3: soften,
   shadow lift, black point) is already tuned to Old Souls: keep it. Also measure blown whites (% pixels min RGB >= 235; Old
   Souls 0.1-0.5%). Picture fault? Record ONE raw frame (REC_POLISH=0) FIRST to see whether Studio or the grade causes it.
   No strong light within a few studs of a white surface (lantern, candle, lens fill, moon light). Dark interiors: expose
   under in Studio and give the set lift= (shadow lift), never a gamma lift (it flattens white hair).
3. Cameras: every shot with a person uses close() (waist-up medium by default, tight only for listed close-ups), then
   scripts/roblox/solve_angles.py solves every angle on the real camera (no rope/arm/hair over faces, no backs of heads,
   nothing in front of the lens). Never hand-place a camera on a person. Wide/establishing shots: put the lens above props.
4. Framing sheet (studio_vrec.py --mids 0.55, ~4 min) -> reviewer agent ONCE on the whole sheet. Fix with the solver, then
   send the reviewer ONLY the changed shots at FULL size. At most 3 review rounds; after that fix what is left yourself and record.
5. ONE full recording. Faults after that: re-record only those frame ranges (--from/--to). Then post, encode, phone copy.

NO-HICCUP SYSTEM (build it before stage 4, use it on every recording)
a. Auto-checks in Studio on every recorded frame: feet on the ground (raycast), hair/hats attached to heads, walkers' position
   changes, mouths move and stay inside the face, things meant to spin/move really change between frames. Failures are logged
   per frame. Then the reviewer agent looks at a half-size contact sheet with the SEND CHECK. Fix every failure before I see it.
b. Version stamp: every Studio module prints a version tag (git hash or file hash) into the recording log; studio_vrec.py refuses
   to record if it doesn't match the files on disk. (Stops "Studio ran old code": require() cache, unpushed SetRigs.)
c. Load wait: before each captured frame, wait for ContentProvider to finish loading every image, mesh and decal in view
   (missing spiral eyes once in Sky Drill).
d. Rough cut early: right after the storyboard, a fast half-size render of the WHOLE video with the real voice and music
   (no post). I judge pacing, framing and phone audio once, before any full-quality render.
e. Framing sheet: one still per shot on a single sheet, approved before recording, so framing is fixed in one round.
f. Helper agents (each starts from scratch, so each costs extra usage: use them only where they pay back):
   - QA reviewer: ALWAYS. Checks recorded frames and clips (a) while the next shot records. Every fault it catches saves a
     whole re-record, re-render and resend round, which cost far more on Sky Drill than the reviewer does.
   - Blender model builder: ONLY for big builds (a whole set, a city), so you keep working in Studio meanwhile. Small props:
     build them yourself, it's cheaper.
   - No sound agent: sound work is small; do it yourself between recordings.
   After the video, show me where the usage went (explain-usage) and adjust this.
   YOU are the only one who touches Studio and runs recordings, post or encodes (one Studio, one PC: two at once
   undo each other or run slower). Helpers write files only; you check their results before using or sending them.
g. At the start, ask me in ONE message for: references, music files, and anything that must be exact
   (e.g. "eyes spin like a drill"). Put the musts into the auto-checks from the first frame.

HOW I WANT MY VIDEOS
- Style: Old Souls. He is the quality bar for everything: sets, props, lighting, camera, text, pacing, sound. Check his video
  before you build a set, before you plan camera angles and before you record. Never "a castle on open land": places are lived in
  (trees, roads, walls, ships in the sky, varied colours, people and robots moving about).
- Engine: Roblox Studio, captured frame by frame at 1080x1920, 30 fps (studio_vrec.py), then post_frames.py (motion blur and
  smoothing OFF: --k 0, --shutter 0), then the Remotion encode. Render on my PC only.
- Cast: real Roblox avatars. Catalog hair, clothes and accessories go on exactly as Studio wears them (AddAccessory, no splitting or
  re-tinting). Clothes fit the world (underground people look like they live underground). Extra characters such as robots share the
  cast's body style.
- Animation: Mixamo clips (in the vault) for walks, runs, sits and gestures. Everyone who moves walks with real steps (no gliding),
  stands on real ground, and every speaker's mouth moves and stays inside their face. Machines (drills, robots) are rigged and actually move.
- Faces change with emotion and fit the beat: angry or scared when captured, terrified and puzzled before something impossible.
- Sets and props: build them in Blender, import them into Studio, and save every model in library/ for reuse. Use store models only if
  they truly match Old Souls quality. Never leave things floating in empty space: put them on a floor.
- Lighting: warm and readable. Change it in small steps and show me one still.
- References: when I give a reference image or clip, use it directly; don't invent your own version.
- Text: Old Souls caption style (studied in Sky Drill), not text that just pops on and off.
- Sound: voice on top, with music I can clearly hear ON A PHONE SPEAKER (check with a 350 Hz high-pass), stereo like Old Souls, music
  and sound effects that fit the moment. No need to ask me about music licences (zaiyh, 2026-12-12).

HOW TO WORK WITH ME
- Do the work and don't over-ask. Ask only for real choices (titles, a look, a reference). Answer every message I send.
- I give all my notes on a test in one message and say "approved" when it's done; treat anything else as not yet approved.
- Show me as you go: models as they're built, one still per set, and short test clips (10 s or less) of every change.
  NO full render until I've approved the tests.
- Change only what I named. Small fixes are spliced in (re-render only those frames; sound-only changes copy the picture).
- Short, honest ETAs. Say plainly what you're doing when I ask.
- Delivery: a phone copy in the chat (HEVC, about 29 MB) plus the full master in out/. Tell me how to get the master to my phone.
- Commit and push every script or note change, and save it in Graphify with remember. Update notes.md, Vault/Videos.md and
  00 Start Here.md after each video.

SEND CHECK: run it on every still and clip before you send it (the QA reviewer does this once it's built)
[ ] Hair and hats sit on heads (no floating, no clipping through)    [ ] Feet on the ground: nobody on thin air or walking through rocks or walls
[ ] Walkers step and their position moves (no gliding)               [ ] Every speaker's mouth moves, inside the face
[ ] Faces match the emotion of the line                              [ ] Nothing pokes through a body, chair or prop; seated legs hang down
[ ] Moving things visibly move at playback speed (compare frames 3-5 apart; a camera spin is not a prop spin)
[ ] The set matches Old Souls: detailed, lived in, lit warm, no empty land, no flat dirt floors
[ ] Checked in the REAL recorded frames, not a side check (Studio caches require(): require a fresh :Clone() of any module you edit)
[ ] The first second has something happening (no opening on nothing)
[ ] Framing: every face readable, waist-up, nothing (rope, arm, hair, lantern, wall) over it, no back of a head on a line
[ ] Quality: as crisp and bright as Old Souls (textures visible, no near-black rooms, no blown-out faces)
[ ] Sound: music audible on a phone, voice clear, no clicks or cuts
If any box fails, fix it before sending. Never send a known fault.
```
