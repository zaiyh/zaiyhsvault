# Master prompt: paste this to start every new video

Copy everything inside the box into a new Claude Code chat opened on the zaiyhsvault folder. Fill in the two lines in
[brackets] first. Written 2026-12-12 from everything learned making Sky Drill; update it after each video.

```
New video: [title or idea, or "give me titles"]. Voice-over: [attached / not yet].

FIRST, BEFORE ANYTHING ELSE
1. git pull. Check no blender.exe, RobloxStudio recording or remotion render is running from another chat; if one is, wait or ask me.
2. Read 00 Start Here.md, lab/lessons.md (all of it, especially the Royals and Sky Drill post-mortems), lab/TEMPLATE.md,
   lab/old-souls-study.md and lab/roblox-studio-know-how.md. Follow skills/blocky-3d-story-video/SKILL.md and its gates.
3. Before stage 4, build the QA reviewer agent and auto-checks (postponed from Sky Drill). It runs the SEND CHECK below on every
   still and clip before I see it, so I stop being the quality inspector.

HOW I WANT MY VIDEOS
- Style: Old Souls. He is the quality bar for everything: sets, props, lighting, camera, text, pacing, sound. Check his video
  before you build a set, before you plan camera angles and before you record. Never "a castle on open land": places are lived in
  (trees, roads, walls, ships in the sky, varied colours, people and robots moving about).
- Engine: Roblox Studio, captured frame by frame at 1080x1920, 30 fps (studio_vrec.py), then post_frames.py (motion blur and
  smoothing), then the Remotion encode. Render on my PC only.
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
  and sound effects that fit the moment. Ask me for the licence of every music track before the final mix.

HOW TO WORK WITH ME
- Do the work and don't over-ask. Ask only for real choices (titles, a look, a reference). Answer every message I send.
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
[ ] Sound: music audible on a phone, voice clear, no clicks or cuts
If any box fails, fix it before sending. Never send a known fault.
```
