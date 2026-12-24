# One More Second

## zaiyh's V1 notes (2026-12-23, afternoon) and what changed - read this first

His words: "that running / walk animation looks pretty bad ... It's not supposed to walk. Watch the whole entire Old Souls video, see how they walk, see how they run, and copy it like that, or just figure something better ... The quality looked nice. The lighting may have been a little dark, but I like the way it started. But you need to fix the running animation. And the facial expressions need to match the scene." This is NOT a `v1_yes`: V1 goes back to him with the fixes.

- **Run and walk redone** (`studio/gait.lua`, joined into V1Shots and S2Shots by both build scripts). I watched all 172 s of Old Souls as half-second sheets (`out/one-more-second/os_watch/w_*.jpg`) and its walks and runs frame by frame (`run_a/b/e.jpg`: 57-60 s, 102-104 s, 158-160 s). Theirs is the classic R6 swing pushed far, not a mocap clip: straight limbs, opposite arm and leg, body pitched forward, a bounce each step. `gait(rig, "run"|"jog"|"walk", t, opts)` builds that; no shot uses `run_in_place` / `walk_in_place` any more. The old runs also leaned BACK: a bare BF tips these rigs backward (measured), so the lean is now negative BF with the hips brought back under.
- **Faces redone** (`studio/oms_faces.py` -> `assets/roblox/talkfaces/oms/`, ids in its `ids.json` and in `OMSGateStills.lua`). Eli: alarm, awe, strain, worry, grin, smile; Mia: scared. The Eyes Down `shocked2` / `worried2` are no longer used. Per shot: s1 Eli alarm while he runs, strain in the leap, Mia scared from the moment she sees the car (1.41 s); s2 strain then alarm on "second"; s3 strain, alarm when he misses; s4 worry then awe on the find; s5 strain on the yank then awe; s6 grin; s7 strain; s8 strain then alarm as the door shuts; s9 worry then alarm on the press; s10 alarm; s11 alarm, strain through the door, grin at the end.
- **The leap** (s1 end, s2) is now a hand-built pose (legs split, body thrown forward, head up 46 so his eyes clear the fringe for the high close-up lens) instead of one held frame of the Mixamo run.
- **Lighting**: he said "may have been a little dark". Answered by the regrade he approved (see V1 APPROVED below).
- **Run and walk approved** by zaiyh on the test clip (out/one-more-second/run and walk test.mp4, made by gait_test.ps1 with workspace attribute GaitStep = 1/30): "Great. It looks awesome." That is a yes to the gait only, not 1_yes.
- **V1 APPROVED 2026-12-23** on take 2 (`renders/one-more-second/One More Second V1 take 2 - first scene.mp4`): "Yes, keep this grade". The street grade stays as it is in `studio/setgrade.json` (mapledusk LIFT 0.32, BP 0.17): mids lifted, blacks deep (look_check black 19.3 vs 18.0). He was told a brighter grade fails the black share and chose this one: do not brighten it. Next batch (MASTER-PROMPT 2b): every other scene, all checks, storyboard, reviewer, V2 draft.

## Scene 3 (s12-s22, the lockers and the juice) first build (2026-12-23, afternoon, after v1_yes)

**Files.** `studio/s3_body.lua` (frame 0 = video frame 467 = 15.57 s; 431 frames; cuts at 0 / 31 / 61 / 108 / 153 / 181 / 206 / 252 / 295 / 330 / 378), `studio/build_s3.py` -> `studio/S3Shots.lua` (it lifts the shared helpers out of `s2_body.lua`, from "local O =" down to the bell, so the two scenes share props and `world`), `studio/s3_test.ps1 "<frames>"`, `studio/s3_run.ps1 <name> [raw]`. New props in `workspace.ShotProps3` (the 114 key tag from OMS_Kit, a papier-mache pumpkin). `M.finish()` puts the lockers back to blue and the bench and juice home, so scene 2 still records right afterwards.

**Scene 2 with the new run and faces:** raw pass 5 (`out/one-more-second/s2_raw`): overlap PASS, tech PASS, 0 pops, 0 frozen, motion 95% of Old Souls; the one FAIL is still median shot length 1.48 s, measured on those eight shots alone.

**Where scene 3 differs from the plan or the set (tell zaiyh):**
- The set's bench is against the east wall, 11.6 studs from locker 114. The shots move it to the middle of the corridor (x -1) so Eli can back into it (s17) and Owen fits in frames with him. The set builder still has it at the wall.
- The set builds the juice cup on Eli's LEFT; the plan says RIGHT. The shots carry cup, pools and pencil across the sheet (mirrored).
- MATCH-A (s12 / s17) is a diagonal from south of the bench: the locker wall fills the frame behind Eli. Owen is at the left edge only, the fountain boy and the shoe boy are out of frame (a portrait frame is 5.7 studs wide at Eli's distance).
- s16: the lockers are already green from its first frame. A waist shot cannot hide every door behind his back, and a colour change in view would pop.
- s20: Owen points his pencil at the lockers instead of tapping the door (the door is 4 studs from the bench); it is a full two-shot from the south, not a waist pair (they sit 2 studs apart but he is seated and Eli stands).
- s21: NO mask behind the stairwell glass yet. The glass is 44 studs north; a medium on the key tag cannot hold both. To try: start wider and push in.
- s14: Mr. Harlan is behind the lens (the shot looks back at Eli from the front of the room).
- Faces: Eli has a new `worry_talk` (id in `assets/roblox/talkfaces/oms/ids.json`) for his line in s18. Owen wears the Eyes Down "Cute Freckle Face" (Nate's, same skin), so he uses Nate's worried_talk frames for "They've always been green."
## Scene 2 (s4-s11, the corridor) built ahead as stills (2026-12-23, late morning)

NOT approved and NOT sent: zaiyh has not answered V1 (`v1_yes` empty). Built ahead on his words "Don't stop, continue, and get the full project done" so it is ready when he says yes to V1. If his V1 notes change the look or Eli, redo these.

**Files.** `studio/s2_body.lua` (shot code; frame 0 = video frame 113 = 3.769 s; 354 frames; cuts at 0 / 50 / 101 / 168 / 194 / 236 / 265 / 308), `studio/build_s2.py` -> `studio/S2Shots.lua`, `studio/s2_test.ps1 "<frames>"` (raw stills + sheet in `out/one-more-second/s2_test`), `studio/s2_run.ps1 <name> [raw]` (build, overlap, tech, record 0-353, video_check, look_check --day, strip). Props live in `workspace.ShotProps2` (device, press light + ring + spikes, 10 loose sheets, ball, `Bell2`). The set's own pieces are moved by the shot code (Room12Door, WallBell hammer, clock second hand, mop, mitten, phone brick, cable tangle, dust) and remember their resting place in attribute `Home0`.

**Staging, and where it differs from the plan row (tell zaiyh):**
- s4: lens up the corridor (-3.9, -26.5) looking at the bin. Eli is bent into the bin, throws the mitten out (0.35), hauls (0.7), comes up on "found" with the cable tangle, the device swings out under it and glints on "button". The portrait frame is narrow at this distance: the banner girls, trombone boy and open locker door of the plan row are out of frame; the clerk, the card pair and the janitor are in the shot code.
- s5: lens beside the counter at the bin's east end (not "behind the bin": the umbrella in the bin covered the lens from there). It is a waist shot, not a full: the counter is 2 studs behind the bin, so the lens cannot get further back.
- s6: he has turned up the corridor (the lost-and-found sign and hatch behind him). Lens 8.6 studs away, so the device is about a third of the frame width, not 22%. The plan's two passing students became the umbrella girl at the bin and a boy bouncing a ball along the counter, because behind him is the counter now.
- s7: lens by Room 12 looking south, Eli runs at us (11 studs/s), the paper girl throws her sheets, the Harvest Fair banner and the lost-and-found are behind. I added a second wall bell (`Bell2`, a copy of the set's, 15.5 studs north and 0.8 lower) so a bell is in frame here and over Eli's head in s10: the set's own bell hangs 23 studs from the door.
- s8: over Eli's back into Room 12: Mr. Harlan sweeps the door shut (80 degrees in 0.4 s from 0.39), Eli's palms hit the glass at 0.87, the notice LATE? SEE OFFICE reads.
- s9: the device lies face-up in his left hand (tilted 42 degrees to the lens, which is 1.7 studs higher than the plan's chest height) so the press is seen: right hand comes across and down, plunger sinks at 0.27, one frame of white spikes, the pale ring grows, shocked2.
- s10: low lens north of him, the bell above his head, the world's clock runs 3.25 s -> 0.12 s (backward), Eli spins and ducks a sheet.
- s11: lens inside the class at the north-west (the teacher's desk sat across the plan's lens). Mr. Harlan is 3/4 from behind. Door opens on "opened", Eli slips under his arm 1.0-1.3.
**Raw motion pass 4 (354 frames, `out/one-more-second/s2_raw`, strip `s2_raw_strip.jpg`):** overlap_check PASS (0 lens, 0 to fix in view), tech_check PASS, video_check: 0 frozen, 0 pops (raw peaks 17 in s9, 20 in s11), 0 blown-white frames, motion 5.37 = 97% of Old Souls; its one FAIL is median shot length 1.48 s vs 0.8 s, measured on these eight shots only. Pops fixed on the way: the press light jumped on in one frame (89) -> eased in over 0.22 s at a quarter strength; Eli crossing close to the classroom lens (27) -> 0.66 s through the door, lens further back. NOT graded yet and no look_check on these frames: the corridor grade in setgrade.json was only tried on six stills.
- Not built yet: Eli's grin (no grin face in the face set: s11 ends on his plain face), Mr. Harlan checking his watch, kids diving through doors, the globe/books foreground.

## V1 (s1-s3) built (2026-12-23, morning) - read this first when resuming

zaiyh is away (his words 2026-12-23: "won't be able to respond to anything. Just keep going for the next like 8 hours"). He has NOT seen V1; `v1_yes` is empty and only his words fill it.

**Files.** `studio/v1_body.lua` is the shot code (30 fps, 113 frames, cuts at frames 0 / 59 / 87). `studio/build_v1.py` joins it with the helpers above the "sets" line of `OMSGateStills.lua`, `library/camera/OSCam.lua` and `library/actions/R6Actions.lua` into `studio/V1Shots.lua`. `studio/v1_test.ps1 "<frames>"` records raw test stills and a sheet; `studio/v1_run.ps1 <name> [raw]` does the whole pass (build, overlap_check, tech_check, record 0-112, video_check, look_check, strip); `studio/v1_clip.py <frames> <label>` cuts the clip and the Old Souls side-by-side (refs 047, 014, 056). Frames go under `out/one-more-second/` so the checks log to this video. tech_check takes the video as a third argument: `run_luau.py scripts/roblox/tech_check.luau 600 projects/one-more-second` (without it the result is written to whichever gates.json was touched last, which on this PC is shield-summon).

**Staging, and where it differs from the plan row (tell zaiyh):**
- s1 (full, lens on the far side of the road looking at the houses, push 12%): Mia runs off the curb after the ball, swings down the lane after it so her BACK is to the car, the lamps hit her, she looks back over her left shoulder with her right arm up (the arm on the lens side stays low so her face shows). The car's nose slides in at frame right. Eli runs the pavement and leaves the curb behind her. Plan said "arms up": only the far arm is up, because the near one covered her face.
- s2 (close, 3/4 from his right, lens 1.9 above his head): Eli hangs in the air, shocked2 then worried2 on "second". The kerb-side headlamp and its glow rise over his shoulder at frame right. The plan's glance at the lamp is dropped (turning his head left hid his face from this side). The car is placed for this lens (about 2 studs nearer the kerb than in s1): the stretched second is filmed from a new angle, so its position is a film cheat.
- s3 (insert from high over Eli's left side, where the car is coming from): bag and orange loop at the top, his right hand reaches it (0.15-0.3 stud from the loop at full stretch), the bag swings 38 degrees away, his arm drops; at the bottom the left hand brings the device up and the plunger sinks, rings snap a third of a turn, a white light pulse grows from the device. The plan's side-on waist insert could not show loop, hand and device together: Eli's leaning body covered the bag from every low angle tried (six stagings, stills in `out/one-more-second/v1_test*`).
- The fade to full white on the cut is done in the edit (`v1_clip.py`, last 0.14 s): a flat white frame trips the recorder's "window covering Studio" guard.
- Bag and device are scaled for the kids in these shots (bag 0.7, device 0.65 of the kit models, which are built big for their close-ups).
- Car: headlamps are Neon discs with a SpotLight (42 degrees, range 60) and a soft glow billboard each; wheels turn until the brakes lock at 0.9 s, brake lamps go red, the nose dips 2.8 degrees; the Driver (scale 0.8) leans on the wheel. Mia has no emotion faces yet (her drawn face only).
- Trap found: a BillboardGui taller than the picture is not drawn at all (the glow vanished in the close-up until it was made smaller).

**Checks on the raw recording (2026-12-23):** overlap_check PASS (0 LENS lines), tech_check PASS, video_check PASS (0 frozen, 0 pops, motion 162% of Old Souls, median shot 0.93 s), shot_mix --part PASS (s1 full 0.65, s2 close 1.95, s3 waist 1.38; none closer than paper). The first run had 3 pops in s3 (landing pose swap, a 20-degree body twist in 0.08 s, the light pulse): fixed by landing before the cut and easing them longer.

**Graded recording (2026-12-23, 07:30).** The first graded pass FAILED twice over: 4 pops in s3 (the brighter grade adds about 15% to every frame change; raw peaks of 23-24 became 26-30) and look_check black 11.4% against Old Souls' 18%. Fixes: (1) s3 motion: Eli now covers 96.5% of his leap before the cut and settles the rest with a slowing slide, the reach starts 0.3 s before the cut, miss / look / bag swing / device lift each run longer, the light pulse eases in, the lens sits 0.6 further back and pushes 6% (raw peak now 18); (2) grade with a deeper black point (`studio/setgrade.json`: BP 0.13, GBP 0.07, GMID 1.05, softer, SHARP 0.25), found offline with `studio/try_grade.ps1` on the raw recording (`studio/regrade.py` runs the recorder's own polish on raw frames; a raw pass is 3.3 minutes, a graded one 11). Result on the recorder's graded pass: video_check PASS (0 pops, motion 182% of Old Souls), look_check PASS (sharpness 0.94x, detail 1.23x, brightness 0.95x, black 17.3 vs 18.0), shot_mix --part PASS (s3 now 1.22 waist). tune_check 7 of 14: crushed 4.8 (5.5-8.5), warmth 0.154 (0.08-0.15) and median brightness 0.233 (0.25-0.48) miss by a hair; edge density 6.5, flat area 37%, local contrast 0.148 and detail 1.23 are the brick fronts, picket fences and bunting behind the action (a set property: no grade moved them without failing sharpness). Pushing gain to pass brightness failed contrast and the small-lights count, so it stays here.
- **V1 SENT 2026-12-23 08:05** (`renders/one-more-second/One More Second V1 - first scene.mp4` and `... beside Old Souls.mp4`, stand-in voice, no music; zaiyh away, no answer yet, `v1_yes` empty). Final numbers on the sent frames: video_check PASS (0 pops, motion 204% of Old Souls), look_check PASS (sharpness 0.91x, detail 1.17x, brightness 0.97x, black 15.4 vs 18.0), shot_mix --part PASS, tune_check 8 of 14. Told him: not fully Old Souls yet (busy street background, mids a touch dark, s3 crowded).
- Eye check before sending caught the car arriving at 1.7 s, after the word 'car' (1.41 s): the frame is only 5 studs wide at Mia's depth. The car now stops 1.2 studs short of her (nose x -7.2, start -51.4) and is in frame from 1.5 s.
- Headlamp glow: 16 stacked discs showed rings in the graded picture; the built-in sparkle image alone was a tiny star. Now 48 discs at 2.6% each plus the sparkle as a core.
- A Roblox Player window was opened on the PC at 06:39 (not by me); the recorder's blank-frame guard did not trip and the frames are clean. Studio's connector dropped once for a moment at 07:27 and came back with the same id.

**Look gate, in progress.** First measure of the street (6 cast stills, 160-try search was an hour a set, so 24-40 tries now): too dark (median 0.14, target 0.25-0.48), cold (warmth 0.03, target 0.08-0.15), saturation 0.70 (target 0.49-0.62). Mood `mapledusk` changed twice: Exposure 0.5 -> 1.1 and Sat 0.30 -> 0.06 (9 of 14 targets then passed), then Brightness 1.0 -> 1.7, warmer Ambient / OutdoorAmbient / Tint and Exposure 1.2. Corridor's first search: 10 of 14 (needs a brighter median, fewer crushed blacks, softer). `studio/gate_set.ps1 <set> raw|search|graded [tries] [--day]` runs each step; `studio/tune_all.ps1` searches all six.

## Build state (2026-12-22, night)

Everything below is BUILT in the Studio place (3newwwww) but nothing has passed a gate: no tune_check, look_check, overlap_check or Old Souls side-by-side has run (references not cloned: needs zaiyh's GitHub sign-in), and zaiyh has seen none of it.

| what | where in Studio | script | stills (`out/oms_stills/`) |
|---|---|---|---|
| Street, Maple Row (3,807 parts) | `SetMapleRow`, origin 48000,0,0 | `library/sets/maple_row/build.luau` | street_s1, street_s23b, street_east |
| School corridor + lockers (1,280) | `SetSchoolOMS`, origin 49000,0,0 | `library/sets/school_oms/corridor.luau` | corr_s4b, corr_114b, corr_nook, corr_north |
| Room 12 (824) | `SetSchoolOMS.Room12` (run after the corridor) | `library/sets/school_oms/classroom.luau` | room_s14, room_wide, room_back |
| House: entry + kitchen, photo hall, storage room (1,078) | `SetHouseOMS`, origin 50000,0,0 | `library/sets/house_oms/build.luau` | entry_s34b, entry_kitchen, hall_s41, store_s46b, store_door |
| Hall photos TWO / FIVE / SEVEN | `StarterGui.OMS_Photos` (ViewportFrames adorned to the frames) | `studio/photos.luau` | hall_photos, photo_two, photo_57 |
| Cast, 23 rigs | `ServerStorage.OMS_Cast`; lineup at 46040,0,6040 | `studio/cast.luau` | cast_main, cast_left, cast_right, cast_man, cast_harlan, cast_mia |
| Ball, Mia's bag, key tag 114, gauntlet, slate, tear | `ServerStorage.OMS_Kit`; preview at 46040,0,6000 | `studio/props.luau` | kit_all, kit_gaunt |
| Rig drivers: gauntlet grip, locker repaint, doors | `ServerStorage.OMSRig` | `studio/OMSRig.lua` (push with push_module.py) | |
| Wrist-grab pose test | `Workspace.OMS_Props.GrabTest` at 46040,0,6075 | `studio/grab_test.luau` | grab_wide, grab_side |
| Moods per set | applied by snap.py | `studio/OMSMoods.lua` | |

Build commands: sets with `scripts/roblox/run_set.py <file> 300`; cast, photos, grab test with `scripts/roblox/run_luau.py`; stills with `studio/snap.py <mood> name=x,y,z:tx,ty,tz:fov` and `OMS_ORIGIN`.

**Eli's school uniform is approved (zaiyh, 2026-12-22: "Yes, uniform approved"): navy blazer 10284374355, red tie, grey trousers 108940879370917, white torso, his own hair, face, backpack and red sneakers. Do not change it without asking.**

**Other cast picks (still need zaiyh's yes).** Rigs are the approved Eyes Down masters re-dressed, so heads are ones zaiyh has seen: Eli = ED Eli in navy blazer 10284374355 + grey trousers 108940879370917, backpack kept; Mia = ED S2's face, brown pigtails 14376846168, yellow raincoat 2095348570, grey skirt 12106010521, red boots, scale 0.78; Mom = ED Mom in rust knit 83876059747326, slippers; Owen = ED Nate (curly hair, round glasses) in uniform, no green hoodie under it; Mr. Harlan = ED A4, his hair tinted grey, moustache 14132579072, brown suit 12518463409 / 132016429; Driver = ED OrangeMan in bomber 10010400; nine pupils P1-P10 (no P2: that face is Mia's) in uniform; Janitor, Clerk, PumpkinWoman, three neighbours as their ED selves. **The Man** = catalog parts found on the first search, no Meshy credits spent: steel mask 130672902452291, dark green hood 130231890511771, green cloak with gold clasps 112221210385636, tunic with steel arms 124890819174532, plate legs 1022323352, scale 1.12, plus our own hinged left gauntlet. Sheets: `assets/roblox/clothing/one-more-second/`.

**Changed from the plan while building (tell zaiyh):**
- Street mood ClockTime 18.1 gave a black night sky; 17.85 is the blue hour the plan describes.
- The plan asks for twelve pupils and a longer list of background people; nine pupils and seven adults exist. No cat, dog, cyclist or birds-as-rigs yet.
- Photos are live ViewportFrames, not uploaded pictures. Eli's faint reflection in the glass is not built.
- Locker repaint is `OMSRig.lockers(school, "green")`, by part name, not a property on a mesh.

**Known faults, not fixed:**
- Car: FIXED 2026-12-23 (chrome strip now breaks at both wheel openings, arch edge has 28 steps; `scripts/blender/props/oms_car.py`, re-imported and re-rigged with `rig_parts.py ... OMS_Car wheel_fl wheel_rr 46000 0 6000`; the old import is parked as `ServerStorage.OMS_Car_old`; stills car_fixed, car_arch). Still no headlamp lights, beam cones or driver in the car.
- Wrist grab: the hand does close on the sleeve (channel = 1.02 x Eli's 0.78 sleeve; reach solve error under 0.01 stud; roots end 2.5 apart, not the planned 3.9, because R6 arms are short). But from the planned lens (yaw 40) The Man's back hides it; side-on it reads, and his forearm crosses near Eli's face. Staging is a look choice for the animation stage: nothing animated yet.
- Corridor: pumpkin and mop lie loose until actors hold them; the yard horizon shows sea beyond the grass. Street: blank side wall on the corner shop. Classroom: bags on chair backs are plain boxes.
- Mr. Harlan's face is a young anime face with red-brown eyes; he reads as a teacher only by suit, grey hair and moustache.
- Device screen pictures (s48-s50), press flash, smoke/steam/leaf picture cards, tears, emotion faces for the new clothes: not built.
- Not pushed to GitHub (no sign-in on this PC): commits are local.

**Look stills with the cast (2026-12-22, late):** `studio/OMSGateStills.lua` stages the cast in six sets (mapledusk, corridor, room12, entry, hall, storage; pick with the workspace attribute `GateSet`) and gives six cameras each; the recorder takes them with `--frames 0,1,2,3,4,5` (about 15 s a set, allowed by the hook as test stills). Ungraded stills and one sheet per set are in `out/oms_gate/<set>_raw` (`studio/gate_sheet.py <folder>` makes the sheet). Seen by eye: street, corridor, Room 12, entry and hall read well with people in them. The storage room was too dark to read The Man's mask, so it got a dim cool fill light (`Storage.RoomFill`, brightness 0.55, in build.luau) and the dust specks were made smaller and half clear (they showed as white squares). **tune_check and look_check have NOT run: both need the Old Souls frames in `out/ref`, which needs zaiyh's GitHub sign-in on this PC.** When they can run, put the frames under `out/one-more-second/` so the checks log to this video (checklog picks the video from the folder name; otherwise it logs to the most recently touched video). No `setgrade.json` yet.
**Studio was restarted on 2026-12-23 04:32** (it had closed overnight; all of the build above was saved in the place and is still there). `REC_STUDIO=0bf51726-7e8b-496e-9ccc-b7f986aa9f3e` until the next restart. The Import Queue is empty after a restart: use the toolbar Import button, type the .glb path, set Name, tick Anchored.

**Next, in order:** stills of each set WITH cast for the look gate (tune_check + look_check, 6 per set, setgrade.json), car fix + lights + driver, then cameras and s1-s3 for V1 (read stages 5, 6 and send-check first).
## New computer set up (2026-12-22, evening) - read this with "Where this stands"

- The vault now lives at `D:\zaiyhsvault` on the new PC (GTX 1070, i7-6700, 16 GB; C: has only 20 GB free, D: is empty). Clone with `git clone -c core.longpaths=true`.
- Installed: Git, Python 3.12 (`.venv` built, requirements + Pillow), FFmpeg 9.1 (winget, Gyan build), Blender 5.3.1 portable at `D:\tools\blender-5.3.1-windows-x64\blender.exe` (not on PATH; `scripts/roblox/rbxmesh_draco.py` still names the old PC's path).
- NOT installed: Node.js. Its installer is waiting on an administrator prompt only zaiyh can approve. Needed only for Remotion at the end.
- Studio: already open on 3newwwww; StudioMCP answers. `REC_STUDIO=47ca522e-ef89-4050-a98f-ca0ce9015a97` until Studio restarts.
- faster-whisper's model download stalls through the hub client here: fetch `model.bin` with curl into the hub cache snapshot folder, then run with `HF_HUB_OFFLINE=1`.
- Voice: the approved `narration.wav` is NOT here. `audio/one-more-second/narration_rebuilt_standin.wav` is rebuilt from the raw ElevenLabs read (flow WrfvzjGBCTF1ovz8L9Fw) with the recipe below: same words, same treatment, 84.02 s, but its word times differ from `words.json` by up to 93 ms (145 of 279 words by more than 20 ms), because the alignment of the raw read comes out slightly different on this PC. It is a stand-in for building only. For the real cut, copy `audio/one-more-second/narration.wav` from the old PC, or zaiyh OKs the rebuild and the shots are re-timed to `audio/one-more-second/words_rebuilt.json`.
- Old Souls references (`out/ref`) not cloned yet: private repo, needs zaiyh's GitHub sign-in.
- Build step 1 started. Blender models, each exported as one mesh per moving part (`run.py -- library/props --parts <name>`, new `kit.export_parts`):
  - `library/props/oms_button`: three interlocking steel rings (ring1-3, own pivots), black plunger (0.12 travel x 0.9), fold-out screen (hinge), bare back. 1.54 across, 8,340 tris.
  - `library/props/oms_car`: boxy teal sedan 15.65 x 6.4 (7.5 with mirrors) x 5.2, four wheel parts, tail lamps as their own part (`brake`), open glass, seats, dash. 13,300 tris.
  - Both are in Studio since 2026-12-22 evening: `Workspace.OMS_Props.OMS_Car` at (46000, 0, 6000) and `OMS_Button` at (46020, 0, 6000), on a grey `Stage` pad (an empty corner of the place, checked). Imported with File > Import (name set, Anchored ticked), then `scripts/roblox/rig_parts.py <parts.json> <Model> <anchorA> <anchorB> x y z` grouped the meshes into one Model per moving part, set materials and colours, and gave each part its pivot (LookVector = its axis; spin with `pivot * CFrame.Angles(0, 0, a)`). The prop's own pivot is its ground centre with LookVector = its front. Blender (x, y, z) lands in Studio as (-x, z, y).
  - Test stills (plain daylight, no set mood): `out/oms_props/`. Neither prop has had its Old Souls side-by-side (references not on this PC yet) or zaiyh's eyes. Moving parts tested in Studio and put back: rings turn in place, the plunger sinks 0.108, the screen folds behind the puck, wheels turn inside their arches (`button_moved.png`, `car_wheel_moved.png`).
  - Known faults to fix in the next Blender pass (needs a re-import): the car's chrome side strip runs straight across both wheel openings, and the arch edge is coarse close up.
- Node.js did install in the end (`C:\Program Files\nodejs`). After moving a session into the vault, restart the Claude app if the hooks say "Python was not found": they call `python`, which the app only sees after a restart.

## Where this stands (2026-12-22, 17:25) - read this first when resuming

- Done and approved: script (script-narration.txt, 279 words), voice take 2 (audio/one-more-second/narration.wav, 84.02 s, words.json here), shot plan (shots.md, 59 shots) and production-plan.md, emotion-plan.md. Gates: script_yes, voice_yes, plan_yes filled.
- Not started: anything in Studio or Blender. zaiyh: "Before you build anything though, I'm gonna connect you to a new computer to do the work on." Wait for him to say it is connected.
- Old Souls reference folder (out/ref, 1.2 GB) is in the PRIVATE repo zaiyh/zaiyhsvault-ref (2026-12-22): on a new PC run `git clone https://github.com/zaiyh/zaiyhsvault-ref out/ref` from the vault root. Never put it in the vault itself: the vault repo is public.
- The new computer may not have the audio (audio/ is gitignored): copy audio/one-more-second/ over, or remake from ElevenLabs flow WrfvzjGBCTF1ovz8L9Fw with the steps under "Voice take 2" and "Two breaths".
- First steps on the new PC: stage 0 checks (pull, venv, Studio MCP, nothing else recording), then the build order at the end of production-plan.md: button + car, street (V1 = s1-s3), wrist-grab test on grey, corridor + lockers, classroom, house, photos + screen pictures. Doom avatar: search the catalog inside Studio (a web search found nothing).
- An Opus helper (high effort) wrote the two plans; zaiyh wants it kept for later help once the PC is free. A new chat has to start a fresh helper and point it at these files.
- zaiyh's standing asks for this video are in the sections below: literal action in every shot, everyone has a job, fluid fast animation, the wrist grab as hero animation, A1 props tested beside Old Souls frames, a living beautiful world, emotion on faces without looking goofy.
- Still owed: planned-frame side-by-side with Old Souls frames and the 10 fps opening sheet (both need Studio); time per stage vs budget at the end.

60-second Roblox Studio short. [Script](script.txt) is the version Zay supplied on December 22, 2026. Preserve its school hallway opening and timestamps.

## Production prep

- Sets: school hallway and classroom threshold, residential curb and road, family hallway, bedroom turned storage room.
- Cast: schoolboy, his matching double, his sister, his mother, a school friend, and the hooded figure. Zay requested a Doctor Doom catalog model in the earlier chat. Keep the figure unnamed on screen.
- Props: handheld device with three interlocking rings, a pressable black button, and a two-view display; matching blue and green lockers; watch; drink and homework; paper ball and bin; street ball and backpack; family photos and boxes.
- Readability checks: the locker changes color and the watch switches wrists across their cuts. The sister returns to the curb before the backpack grab. The photos exclude the boy. Both views on the device show the same face in different places.
- Record the bell, click and brakes as distinct cues. Stage the three spoken lines within their scene timings. Music is pending.
- The prior chat discussed a subtle background cameo behind the stairwell glass. Confirm whether to carry it into this script before adding it to the shot plan.
- The earlier cloud Blender prep contains the device, two locker colors, stairwell door, street ball and storage box. The files still need to be brought over and checked against this script before import.
- Keep Studio prep separate from the other video’s active recording. Character rigs, sets and recording checks are pending.

## Approval

Zay approved the earlier script with “I like this And add boy at the end of the hooded figure sentence.” The supplied script includes that revision.

## Earlier 131-word timing pass

Zay selected the existing [131-word revision](script-revised.md) and prefers roughly 38 seconds if it fits. Use its wording and cut to black at the wrist grab. Its scene headings came from the earlier 60-second timing pass. Re-time those beats against the recorded voice before planning shots.

ElevenLabs timing take: Adam - Dominant, Firm (premade), eleven_v4, one take, 40.32 seconds raw. [Voice flow](https://elevenlabs.io/app/flows/EOe9YrGtt1KfotsoGzNH). This take has not passed the vault’s voice check. The timed picture cut is pending.

## Dialogue pass and emotional timing

Approved script: [dialogue pass](script-dialogue-pass.md), 86 spoken words. Voice: Adam - Dominant, Firm premade, eleven_v4, one take. [ElevenLabs flow](https://elevenlabs.io/app/flows/QfxvUnFLVvxUQRaDRNTR). Use the vault’s +3.5 semitone master treatment for the regular dialogue. The hooded figure is mastered separately at −2.5 semitones from source for a deep, stern delivery.

- Mom speaks to him with genuine concern at 47.50–48.82. Hold on the boy first: he expects recognition, searches her face, then looks down when it never comes.
- Give the photos across his sister’s ages and the boxes where his bed belonged the space from 48.82 to 56.20. His realization at 56.20–59.64 is quiet and hurt.
- The figure speaks at 61.20–65.24. His line has a measured delivery. Keep the final cut to black on wrist contact, with the picture target at 1:08.

The timed voice-only preview is 68 seconds. The 30.19-second dialogue master measured 171 wpm with 0.28-second median pauses. Level, clipping, and noise checks passed. The automated pace check flagged the slower dramatic read against its 190–220 wpm range, so the voice gate is still open. [Current alignment](words.json) uses picture-preview time.

## Approved first-person voice

Zay approved the re-recorded ending: “Good I like it”. Use [script-narration.txt](script-narration.txt) with the boy as the only narrator. The 279-word revised take is 82.64 seconds, 203 wpm, and passed the automated voice check. Its word timing is in [words.json](words.json). Local audio: project workspace, `one-more-second/audio/first-person/narration-ending-revised.wav`. The last line is at 81.43–82.45 seconds. Cut picture to black on wrist contact and let the final word finish. The shot plan is pending.

## Scenery and VFX direction

Zay wants detailed scenery and polished VFX to be production priorities. Begin the Studio build once Zay puts the session in Astra.

- Street: give the neighborhood depth past the curb with porch lights, hedge layers and a visible sidewalk. Let headlights sweep across the boy and the road so his face and the rescue stay readable. Match the opening headlight direction in the rescue replay and on the device's street view.
- School: dress the hallway with warm practical lights, worn locker paint and a believable lost-and-found. Match framing and lighting across the blue-to-green locker swap. Use a restrained rewind effect so the changed objects remain legible on a phone.
- Home: make the entry and photo hall feel lived in and warm. Keep the sister's photos readable at each age. Let the boxes take up the familiar bed footprint while a sliver of hall light keeps the boy's reaction visible.
- Set pieces: make the three rings and black button mechanically readable. Design the swap display, falling box, light-out cue and edge-lit mask as distinct beats. Keep the boy's face clear, confirm visible wrist contact, and cut to black on the grab.

Check the scenery and effects together with the cast in frame at phone size. The shot plan is pending approval and the build is on hold for Astra.

## Voice take 2 (2026-12-22, Claude Code chat)

zaiyh, 2026-12-22: "Emphasize on the emotions going on in the script when you make the 11 Labs. Give Dr. Doom like a deep voice." He also confirmed the hooded figure is Dr. Doom (catalog avatar, unnamed on screen) and that nothing is built in Studio until he connects the new computer.

- The approved first-person wav was never on this PC (it stayed in the Codex workspace), so the read was remade: Adam - Dominant, Firm (premade pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, flow WrfvzjGBCTF1ovz8L9Fw, a delivery tag on every line (prompt is in the flow). Same words as script-narration.txt.
- Raw 97.5 s / 172 wpm, 279/279 words aligned (2 interpolated: lost-and-found, should've).
- `slow_section.py raw.wav words_v1.json ... 234 278 1.14 0.35 1.0 0.6` (section = "Every time I'd pressed it" to the end, 177 wpm), run twice: VOICE_PITCH_ST=3.5 for the boy and VOICE_PITCH_ST=-2.5 for Doom's line (words 259-269, 74.86-78.44 s), spliced mid-gap, 1.5 s tail. Needs PYTHONUTF8=1 (curly quotes in words json) and ffmpeg on PATH.
- Result: 207 wpm, median pause 0.31 s, file 82.82 s, "wrist" at 80.90-81.17 s, voice_check no problems. audio/one-more-second/narration.wav (gitignored); words.json here replaces the earlier take's timings. Pitch in Hz not measured.
- shots.md seconds still come from the earlier take: re-time before plan_yes.

## zaiyh's direction for the shot plan, props and animation (2026-12-22, his words; "old source" = Old Souls)

"I really want you to emphasize on the shot plan. Please do a beautiful scenery. Props need to be A1. You can use Old Souls as a reference of everything you do. If it doesn't pass the Old Souls test on reference of what the prop should look like, [redo it]. Animations are going to be a big thing, especially when he grabs his wrist: it needs to look like it belongs there and worthy. Take your time, do everything correctly. Fluid animations, can't be super slow animations. The shot plan needs to convey what's going on in the story. Everyone should be moving, everyone should have a job. You can't just say 'he closed the door' and it's just him walking through the door. Stuff needs to happen."

Checks this adds for this video:
- Every shot shows the exact action its words name, by the person and with the prop named. No stand-in walks or looks.
- Everyone in frame has a job, extras included.
- Each action has timed beats (anticipation, action, follow-through) that fit the shot; fix the cut, never slow the action.
- The wrist grab is the hero animation: its own section in the plan, test clip checked before V1.
- Every story prop gets a test still beside an Old Souls frame of a comparable prop before it goes in a shot.

## Voice pitch in Hz (2026-12-22, scripts/voice_pitch.py, median of voiced frames)

- Raw read 124.0 Hz -> boy's narration after VOICE_PITCH_ST=3.5: 152.4 Hz. Same method on the approved videos: Eyes Down 156.9 Hz, Shield Summon 168.4 Hz. Old Souls is ~186 Hz.
- Doom's line: raw 87.0 Hz (he read it low himself) -> 81.2 Hz after -2.5 st. The lines after it are back at 172 Hz.
- Not remade: the boy is 0.5 semitone under Eyes Down with the locked +3.5 setting; changing it would need zaiyh's OK.

## Two breaths added to the voice (2026-12-22)

For zaiyh's emotion note: 0.7 s of silence after "What's your name, sweetheart?" (gap 0.31 -> 1.01 s) and 0.5 s after "I wasn't in it." (0.31 -> 0.81 s), so the boy's reaction has room before the narration moves on. File 84.02 s, 204 wpm, voice_check no problems; "wrist" at 82.10 s. The version without them is kept as audio/one-more-second/narration_take2_nobreaths.wav + words_take2_nobreaths.json if he wants it back. Acting for every emotional beat: [emotion-plan.md](emotion-plan.md).

## plan_yes (2026-12-22): "Yes those choices are fine"

Approved: shots.md (59 shots) and production-plan.md, with these answers:
1. The boy is Eli, the recurring character, in a navy school blazer (initials E.K.).
2. Ending: the steel hand closes on "caught", 0.37 s of his face changing, black as "wrist" starts.
3. Doom: best catalog avatar plus our own hinged steel gauntlets; ask before spending Meshy credits.
4. Clues: blue 114 key tag against green locker 114; E.K. scratched in the same spot on both doors.
5. Additions: second Eli in the bedroom window who doesn't copy him; device screen shows the boys left behind at each press; faint mask behind the stairwell glass in s21.
6. Music: quiet placeholder until he sends the track.
Known misses he saw: median shot 1.41 s (target 1.3); no Old Souls clip for the grab, rewind or photo beat; no planned-frame side-by-side yet (needs Studio).
Build waits for the new computer. Estimate ~7.5 h of build (rulebook 4.75 h + gauntlets, grab test, prop tests, moving-world loops).

## Scenes 4-8 staging (2026-12-23, inside the v1_yes batch)
- One shot file per scene, each under 450 frames: `studio/build_s<n>.py` builds `S<n>Shots.lua` from the shared head + `s<n>_body.lua`. Scenes 5-8 share `studio/house_head.lua` (props in `workspace.ShotPropsH`, bump `H_V` when they change). `studio/scene_test.ps1 <n> "<frames>"` takes raw test stills; `studio/scene_run.ps1 <n> s<n>_raw raw` runs overlap_check, tech_check, stops if either fails, then records and runs video_check.
- Scene 4 (street return, s23-s33): motion pass 1 had 12 pops, pass 2 had 7 (s25 head turn in close-up, s28 Mia crossing next to the lens); third pass recording. Differences from the plan to tell zaiyh: s27 replays V1 on V1's marks; no dog, cyclist or bin man; Eli keeps his backpack on; the ball is not scooped in s33; Neighbour3 + P7/P8 rake leaves far up the street; s29 is seen from the road and above instead of side-on.
- Scene 5 (entry, s34-s40): s35 is from beside the mat (over Eli his backpack filled the frame); s36 is in front of Mia, who points back with her right arm and grabs her own strap (the loop over her head hid her face); Eli waves with his left hand; Mia stands 1.85 studs from Mom's hip from s38 on (0.95 put her inside Mom).
- Scene 6 (photo hall, s41-s45): every lens looks along the photo wall from the west; in s44 he turns from the picture to the lens so the whole face and the tear read. The set's `BedroomDoor` is BUILT OPEN: shut = home * Angles(0, 90 deg, 0).
- Scene 7 (storage room, s46-s52): room coordinates rx east / rz north (rx = world +Z, rz = world -X). The device's picture is a lit card seated on its fold-out screen (`screen()` in house_head); the six pictures are crops of frames already recorded (`assets/roblox/talkfaces/oms/Screen_*.png`, ids in ids.json). The other Eli stands outside the black window, lifted 1.9 studs, with his own white light. A tall frame is narrow: lenses for one boy + device sit 5-9 studs away, not 3.
- Scene 8 (the masked man, s53-s59): s55 is staged in depth from the pillow end of the box bed (side-on the two do not fit a tall frame, and from outside the wall the ceiling glowed). s59: the man ends WEST of Eli facing east, Eli faces west turned 25 degrees to the lens, lens from the door side, so the catching arm (his left) and the caught arm (Eli's right) are both on the lens side; `MANX, MANZ` were measured in Studio at the catch frame.

## Raw motion passes, scenes 4-8 (2026-12-23)
- All five scenes clear overlap_check and tech_check. video_check on the raw passes: scene 8 PASS (0 pops, motion 84% of OS). Scene 4 FAIL on 5 pops, all s25 (Eli's head snaps to the road in close-up; failed after two fixes, zaiyh's call). Scene 5 FAIL: 6 pops (s34 door burst, s35, s36 Mia's turn, s40 Eli past the lens), s39 near-static, median 1.40 s. Scene 6 FAIL: 1 pop (s42 move from FIVE to SEVEN), s44 near-static, median 1.47 s. Scene 7 FAIL: 0 pops, motion 63% of OS, s46/s51/s52 near-static, median 1.70 s.
- Median shot length fails are the word-timed cuts of the approved plan, not staging.
- Pop causes found and fixed: a quarter turn in 4 frames; a walk starting at full speed; clip-to-gait switch inside a shot; a light jumping between two positions; a lens aim that follows a fast hand; camera shake bumps on a tight face; crossing 3.4 studs in 0.4 s with the lens following.
- zaiyh 2026-12-23, asked whether to split the long quiet shots to meet video_check or keep the approved plan: "Keep the plan". The median-length / near-static fails of scenes 5-7 stay as noted; no shots are split.

## Look gate, house sets (2026-12-23, evening)
- entry / hall / storage had no grade. Two rounds (raw stills -> tune_search 40 tries -> mood change -> search again): entry 9/14, hall 8/14 then 6/14 graded, storage 6/14 graded. Moods changed in `OMSMoods.lua`: entry Exposure -0.1 -> -0.45 and a less orange tint; hall Ambient up, Exposure 0.05; storage Ambient up, Exposure 0.35 (kept blue). Searched grades written to `setgrade.json` (entry, hall, storage, storagedark = storage).
- Graded stills (`out/one-more-second/gate/house_sheets.jpg`) FAIL tune_check and look_check on all three, and by eye the grade is harsh: hard contrast, blown ceiling lights, crushed blue in the storage room. Not approved, not used for any recording yet. Stopped for zaiyh (look choice, failed after two rounds).
- The gate stills of the storage set show Eli with a blank face (the gate file predates his house faces).

## House sets graded by eye (2026-12-24)
- zaiyh, 2026-12-24, on the house sets failing the look gate after two rounds: "Grade by eye". The searched grades
  (harsh contrast, blown ceiling lights, crushed blue) are dropped.
- Tool: `studio/grade_preview.py <set> <candidates.json> <out.jpg>` applies candidate grades to a set's raw look stills
  with the recorder's own polish pass, offline; one row per candidate, raw on top.
- The street grade (mapledusk) on the interiors crushes them (BP 0.17): not usable indoors.
- Chosen: entry and hall GAIN 1.0 COOL 0.1 LIFT 0.45 BP 0.03 GAMMA 0.36 GBP 0 GMID 0.97 GWARM 0.01 GSAT 0.02 GSOFT 1.0
  SHARP 0.2; storage and storagedark GAIN 1.05 LIFT 0.5 BP 0.02 GAMMA 0.42 GMID 0.96 (rest the same), so the boxes and
  Eli's dark jacket keep their drawing in the blue night room. The moods in OMSMoods.lua stay as changed on 2026-12-23.
- Checks on the by-eye graded stills still FAIL (kept, zaiyh's call was the eye): entry tune 8 fails, look_check
  sharpness 0.46x, detail 0.65x, black 12.1%; hall tune 8, sharpness 0.38x, detail 0.63x, black 33.3%; storage tune 11,
  sharpness 0.38x, detail 0.58x, brightness 0.72x, black 41.4%. By eye at full size the picture is crisp and readable.
  `look_gate` stays unticked (the checks tick it), and the send gate wants a look_check PASS for a video file.
- zaiyh, 2026-12-24, on the by-eye house grades: "I approve it." The entry/hall and storage grades are now approved:
  do not change them without asking.
- Graded passes with these grades: scene 5 video_check FAIL (5 pops s34 s36 s40, median 1.40 s), look_check FAIL
  (sharpness 0.51x, detail 0.79x, black 26.8%); scene 6 FAIL (10 pops: 60-67 s42, 166-167 s44; median 1.47 s), look
  sharpness 0.55x, black 23.4%; scene 7 FAIL (1 pop 92 s47, median 1.70 s), look only brightness 1.16x fails.
- Scene 8 graded: video_check PASS (0 pops, median 1.10 s), look_check PASS (sharpness 1.00x, black 17.5%).
- Scenes 2-4 graded (2026-12-24): scene 2 video_check FAIL (1 pop 202 s8, median 1.48 s), look --day black 13.3 vs 8.1;
  scene 3 FAIL (6 pops s16 155, 173-177; median 1.43 s; s14 near-static), look brightness 0.84x, black 12.5 vs 8.1;
  scene 4 FAIL (7 pops: 98-103 s25, 179 s28, 221-222 s29), look black 31.4 vs 18.
- Framing sheet: `studio/framing_sheet.py out/one-more-second/framing 1=v1 2=s2_g ... 8=s8_g` (first/mid/last of all
  59 shots from the graded passes, sheets scene1..8.jpg). look_check on its 177 frames: only sharpness 0.83x fails
  (detail 0.99x, brightness 1.06x, black 18.9 vs 18).
- SHOT MIX FAIL on the real sizes (out/one-more-second/all_shot_mix.txt): wide 0%, full 31%, waist 61%, close 3%,
  insert 5% of 59 (Old Souls 25/30/20/10/15); 25 shots are closer than their paper size: s4 s5 s7 s10 s12 s14 s15 s17
  s19 s23 s26 s27 s29 s30 s31 s34 s35 s38 s41 s45 s46 s52 s53 s55 s57. Every paper wide came out full or waist. To
  fix before the storyboard: pull those lenses back to the paper size (lens distance and the per-shot fov each shot
  returns), then overlap_check and fresh stills.

## Final (2026-12-24)
- zaiyh: "it's good enough to pass for now... this video needs to get out", then "This is the final. This video's done." Shipped as it is: the graded passes of scenes 1-8 joined (2,463 frames), no re-recording, shot mix and jumps left unfixed by his choice. Gates look_gate, storyboard_sent, reviewer_run, v2_yes, v3_yes were not filled.
- Ending: picture held 1.1 s past the last frame so "He caught my wrist." finishes; 0.3 s fade at 82.45 s (he found 1.2 s too slow); 83.2 s long.
- Sound: stand-in narration with the chopped end of "sweetheart?" given a 90 ms tail (`narration_standin_declicked.wav`); song 1 `music_upbeat_beginning.m4a` to 51 s at 0.14; song 2 `music_sad_ending.m4a` (Snowfall, from 13.2 s of the track) from 50.7 s, swap after "What's your name, sweetheart?" (his choice); rewind take A (`studio/rewind_sfx.py`, his pick of A/B/C) at 12.1, 19.28 (1.4x speed) and 35.9 s at 0.5. Both songs are committed to the public repo at his instruction.
- Two finals in renders/: "with music, full quality" (mono, song 2 at 0.12: near silent on a phone) and "FINAL, sad song audible on phones" (stereo, song 2 lowshelf -10 dB at 250 Hz, 0.48). Neither was heard by Claude.
- Not in the final: captions, the plan's other sound effects. zaiyh saw background glitches and clunky animation; not located.
- Thumbnail stills he asked for: renders "thumbnail face s54.jpg", "thumbnail face s58.jpg". Title options given; none chosen yet. The Man is not named in any.
- Comparison with Old Souls: lab/reports/one-more-second-vs-old-souls.md; lessons at the top of lab/lessons.md.
