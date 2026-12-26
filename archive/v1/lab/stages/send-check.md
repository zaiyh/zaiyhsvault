# Send check

Run on every still, sheet and clip before it goes to zaiyh. How to judge: `lab/professional-standards.md`. If any box fails, fix it first. Never send a known fault.
The number checks record their own results in `projects/<video>/checks.json`; the send hook blocks a video until
they're all fresh PASSes. The eyes half is mine: write what I looked at into `gates.json` ->
`"sent": {"<file name>": "..."}` (the send hook also needs that).

## First line of every send (zaiyh 2026-12-14)
"Looks like Old Souls: yes/no", with the numbers (`scripts/roblox/look_deep.py <frames>`; it records nowhere, so it
runs on tests too). Camera numbers (move speeds, shot mix, face/prop position per shot type) within 5% of his
(ours/his 0.95-1.05), measured over all his shots of that type. If it misses, fix it; never send it as "is this okay?".

## Numbers (scripts; run them with the vault's Python: `.venv\Scripts\python.exe`)
- [ ] tech_check PASS (`run_luau.py scripts/roblox/tech_check.luau 600`): every actor R6 with its 6 joints connected,
      accessories welded, a face on every head, the Mixamo clips in Studio. Read its WARN images: any on a face or
      sign that looks blank in a recorded frame is a fault.
- [ ] tune_check PASS on the set's 6 stills (14 targets), before any full recording
- [ ] look_check PASS (sharpness, detail, brightness, black share, blown whites)
- [ ] video_check PASS (frozen <= 2%, no pops, motion >= 70% of Old Souls or it fails; aim for 100%, zaiyh 2026-12-26; median shot <= 1.3 s, none over 3 s, <= 180 s)
- [ ] overlap_check: zero LENS lines; no pass-through in view (actors through actors, walls, props)
- [ ] shot_mix PASS on the REAL camera sizes; every set opens with a wide that shows it off

## The reviewer, then my own eyes (2026-12-26)
- [ ] `scripts/roblox/review_sheet.py <clip> <cuts> out/<video>/review/<name>`: every page opened at full size (8-frame rows, 100% crops)
- [ ] The reviewer judged this exact file with the shot plan in hand; its words filed with `scripts/review_record.py`; no Critical, no Major
- [ ] After V1: `scripts/roblox/approved_check.py <new graded frames> <approved clip>` PASS. "Unchanged" is measured, never judged by eye
- [ ] The message says what is still unverified (I cannot hear the sound or watch at full speed)

## Eyes (me, on the real recorded frames)
- [ ] Watched start to end: 1-fps sheets of the whole clip read; nothing from `well-v1-dont.md`
- [ ] Every shot: someone doing something; no idle A-pose; no empty-set shot over 1 s; <= 2 POVs; no setup 3x in a row
- [ ] Hair and hats on heads; feet on the ground; seated legs hang; nothing through a body, chair or prop
- [ ] Walkers step (no gliding); moving things visibly move at playback speed
- [ ] Every speaker's mouth moves inside the face; faces match the line; eyes visible when needed
- [ ] Faces readable, nothing over them, no back of a head on a line that needs the face
- [ ] Sets: walls and ceiling there from the lens's side; dressed, lived in, signs; nothing floating
- [ ] White hair, cloth and skin keep their shading; no halos; no black or milky frames
- [ ] The first second has something happening
- [ ] Sound: music audible on a phone, voice clear, no clicks or cuts

## The Well v1 (what never to make again)
Camera through walls (41 pops) · 10% frozen frames · smeared textures · nobody moving (A-pose) · eye-level waist-up
helpers everywhere · 1.8 s median shots · 3:48 long · 2-4 s empty shots · same setup 20 times · POV tunnels of blown
white · giant cropped faces · splayed walking legs · 1.4 s sync drift · sent without anyone watching it end to end.
