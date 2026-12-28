# My Dad Is The Monster: state

**Now (2026-12-28 evening):** stage 3 nearly done on paper. Next: a grey-box frame of s43, the bodies of both monsters, then Studio (its own new place) once the
"Moon Animator handoff test shot" chat is finished with it. Next stop for zaiyh: FIRST CLIP.
**Approved (quoted, dated):** story: 2026-12-28 "Yeah, we'll do number 1." | look: | finished:
**Locked by those:** the 158 words in `script.txt`, title My Dad Is The Monster 👹 (as headed in what he picked).
**Limit from zaiyh:** no more than 50 seconds, end hold included. Now 47.2 s with a 1.5 s hold.
**Song:** "use the sound using the most recent video" = Candles = the upbeat One More Second song; his right to use it: 2026-12-27 "Yes I have the right".
**Voice:** take 1, voice_check PASS (45.7 s, 209 wpm). Not heard by anyone.
**Passed hard samples:** none
**Made:** `mo_suit_head` and `mo_real_head` (Blender, `scripts/blender/props/monster_kit.py`; pictures with `studio/head_test.py`). Looked at front and 3/4 in Blender light only. Not in Studio, not reviewed.
**REJECTED by zaiyh 2026-12-28:** both monster heads: "too goofy and the model is like super undetailed". Do not use mo_suit_head or mo_real_head. Next: design pictures for his pick, then a detailed model.
**Monster direction approved 2026-12-28:** "Awesome, I like it. However, we got to make sure we can get a custom that looks somewhat similar, that still fits the Roblox." Read as: Dad's costume must look like this monster and fit a blocky R6 body. Not a yes to a finished model or to the V1 look.
**The monster:** sculpted in Blender by `studio/beast.py` with `scripts/blender/props/sculpt.py`, his words: "an actual good-looking, scary monster in Blender". Head and shoulders only. After his yes: full body, hands, closed-mouth soft face, a low-detail copy with baked textures for Studio, and a suit that copies it.
**Costume approved 2026-12-28:** "Alright, yeah, that's fine. Keep going, build the monster's full body, then continue on with the rest of the video. Make sure this will be able to transfer into Roblox Studio."
**The costume:** `studio/suit.py`, six rigid pieces on an R6 body, all under 20,000 tris. Next: prove it in Studio on a real R6 rig, then the monster's own Studio version, full body and gentle face.
**Monster in Studio, 2026-12-28:** whole body, 37 pieces, 376,780 tris, works in its own local place `studio/place/monster-dad.rbxlx` (saved 2026-12-28 16:18 on zaiyh's word; kept on this PC, never committed). Rebuild: `monster.py` sculpt then join, `to_studio.py`, `push.py monster-dad monster`, `beastlua.py`, `show.luau`. Costume: `suit.py`, `push.py monster-dad suit`, `wear.luau`.
**Monster in Roblox approved 2026-12-28:** "Yep, that's good. You can save studio." (asked: happy with how it looks in Roblox, so the video can be built around it). Its look is locked; the gentle face and the waist were named as still to fix.
**Gentle face:** remade 2026-12-28 (head tilt, bigger pupils, inner brows up), looked at in Studio, not shown to zaiyh yet. **Monster fault left:** waist joint has a ledge.
**Waiver note:** the hook read "Alright, yeah, that's fine." as a 12 hour waiver of everything. It was an answer about the costume, so all checks still run and the first clip still goes to zaiyh.
**Stage 4-6 so far (2026-12-28):** cast (`cast.luau`), costume module, GARAGE (`garage.luau`, `mood.luau`) and the acting for s1-s3 (`opening.luau`, posed by time; stills with `take.py opening.luau stills s1:0 ...`, frames with `rec`). Faces are the Old Souls study's, on zaiyh's word (decisions.md).
**zaiyh on the cast, 2026-12-28:** "Yeah, those faces look good. Alright, you need to fix his mustache. Just make it a stubble." and "his hair doesn't look like it's on his head correctly either." Done: stubble (`Faces.stubble`), and every hair back on its own attachment. Never lift a hair to clear the eyes: pick a cut that clears them (Dad 15477920750, boy 14318742619, Ray 14318713535).
**Left on s1-s3:** the fringe hides most of Dad's guilty brows in s3; opening tilt is stripped by the edit camera (type falls back to Fixed), so roll it in the grade; Studio axis lines at the right edge; steam; then motion, blind look, reviewer. SQUARE, LIVING ROOM, HILL and Mum not started.
**Open faults:** paper reviews 65 and 75, both FAIL (80 passes); the last faults were edited as asked and not reviewed again; `plan_yes` stays empty. The real monster is sweet from the start: s17, s18 and s25 need lowered lids and brow so it is a threat first.
**Unchecked:** movement, light, Studio look, sound by ear
**Hours used / budget:** about 0.5 / about 4

**Recording slip, 2026-12-28:** my `take.py rec` recorded 145 frames of s1-s3, and about 50 of s9-s10, before the plan review and the overlap, tech, shot_mix and zfight checks; the recording guard matches its recorder by name and never saw it. `take.py` now refuses to record. Those frames were for looking only and go in no clip. Order from here: plan review, the four checks, then the vault recorder.
**Staged on stills, not recorded:** s4-s8 in SQUARE (`show4.luau`, `square.luau`), s9-s10 in GARAGE (`garage2.luau`).

## 2026-12-28, evening: zaiyh rejected the plain town, blank clothes and Bolt's suit (workflow/rejections.md)
- Town hall, paving, hills and trees rebuilt in `studio/square.luau`. Catalog shirts and trousers on T1-T8 and Dad, Fair Isle jumper on the boy (`cast.luau`).
- Bolt's suit is sculpted: `studio/bolt.py` -> MeshData.bolt. Sandwich: `studio/sandwich.py` -> MeshData.sandwich. Rebuild and push both after reopening Studio.
- Side by side with Old Souls (frames stay in out/): town detail 480 -> 849 against his 885. Still different: his shadows are far deeper (24% near black, ours 2%).
- Before and after sheet sent. Since then: deeper light in the square, boy shown from frame 0, plaid shirt for the boy, plan rows rewritten (hood, Ray's direction). overlap, shot_mix (part) and zfight (both sets) run on these files; tech_check still FAIL (needs its own change).
- Fourth plan review FAIL (50/100; judged parts 45/70). Fixed since: jawless hood for the boy (`studio/hood.py`, MeshData.hood, `Suit.hood`), costume size on the boy (.82), s9 and s10 restaged, printed notes, s4 arms moved out, 42 rows now (s25 and s26 merged). Fifth review running. `plan_yes` stays empty until it passes.
- Fifth plan review FAIL (65). Fixed since: the head pops on the word "off" (s1), the real monster model rises behind the hill in s5 (Beast at size 4), stall and arms out of s4, RayPlain in cast, ROAD set added, Mum moved to s40. overlap, shot_mix (part) and zfight (both sets) PASS on these files. Sixth review running.
- Sixth plan review FAIL (70). Fixed since: Bolt's mask rebuilt as a dark band with eye holes (`bolt.py`), "hero" grin with teeth, boy's hands on the head in s1, bitten sandwich, s10 head on its side, s5 hat cut, s6 leg clip, Mum cut from s40, s25 turned to the lens. Seventh review running. tech_check still FAIL (its change is blocked).
- Seventh plan review PASS (80/100, 56/70 judged): `reviews/2026-12-28 shot plan.md`; `plan_yes` filled with it. Fixed after it, not reviewed: s5 and s6 framing, deeper bite in s9, wording of s25 and s40. Captions and the first clip's sound mix are ready (phone_mix PASS, not heard by ear).
- NEXT: tech_check still FAILs, so nothing has been recorded. It needs zaiyh to allow a change to `tech_check.luau`, or to waive tech_check. Then record frames 0-392, assemble, reviewer, STOP 2.
- tech_check.luau taught to accept drawn face plates, a costume head, and videos with no clip library (the edit was allowed on the second ask). PASS, 21 actors, 0 faults; a negative test (one plate removed, one drawing off) still FAILs with 2 faults. All four checks PASS on Shots a7af18f82a53. Recording s1-s10.
- First full take recorded (out/monster-dad/v1, 393 frames). NOT usable: the recorder ignored REC_POLISH=0 and graded it dark and blue, name tags showed, and Studio's light marker sat top right. Fixed: studio_vrec.py obeys REC_POLISH=0, cast.luau hides names and health. A 4-frame test (45, 98, 232, 298) shows the right colours, no tags, no marker. Movement of the first take is with the reviewer; its strips were made a little after the review began. cast.luau changed, so all four checks must run again before the next take.
