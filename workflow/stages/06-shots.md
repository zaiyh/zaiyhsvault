# Stage 6: camera and animation

Skills: **`scene-match` first (the norm)**, then `camera`, `animation`, `physical-contact`, `vfx`. Walk, stop, stand, talk: `library/actions/Moves.lua`. Mistakes: M16-M21.

**Every shot, from the first sample on, three questions:** Is there one clear action, then a hold or a repeat (quick, unless the scene is calm)? Is the person brighter than the room? In a
sad moment, is the face clear of props and arms? A no is fixed before the next shot.

1. **Hard samples.** Stage one shot of each hard kind from the plan. For each: solve the reference's camera (`scene-match`), action first, then the camera that shows it. Open the first,
   middle and last frame full size, and eight frames in a row. Blind look. Failed twice: change the staging.
   **Nothing else is staged until these pass.**
2. **First scene**, 10-15 s including the opening. Record once, raw, then grade. Watch the clip through myself.
   **Before it is recorded,** I look at the first, middle and last still of every shot once (no reviewer agent, zaiyh 2026-12-29), and fast or handled actions as eight frames in a row. Fix there. A
   recording is never used to find faults. Afterwards only the shots that fail are recorded again (zaiyh, 2026-12-28: "11 takes is not good").
   **A shot zaiyh likes is locked.** A new version replaces it only if it is better side by side; otherwise the liked one stays (zaiyh, 2026-12-28: "we keep fixing stuff and making it
   worse"). Measure what holds each person up on every frame (`projects/monster-dad/studio/support_check.py`): "he's floating on nothing".
3. **STOP 2, FIRST CLIP.** One message: the clip beside a reference of a similar beat, a still of every set and main character, what the yes
   locks, what is unchecked. Fill `look_stills` before sending. Quote the yes into `v1_yes`.
4. The notes on it apply to every later scene. Write them in `state.md`.
5. Stage the rest scene by scene. Each scene: blind look at every shot, `shot_mix`, `overlap_check`, hand distances. Two fix rounds at most.
   One scene passes before the next is staged. Skipped on My Dad Is The Monster (2026-12-29): 32 shots were staged first, and the reviewer then found
   3 critical and 13 major faults at once.
   **What made unclear pictures clear there** (seen on stills, not yet proven in a finished video):
   - *An empty costume* must look empty: body flattened, on a visible hanger, feet off the floor, head apart and upside down. A whole suit with its head on reads as a live monster.
   - *"There was no X"* never shows X looking alive.
   - *A plaster cast* needs a modelled foot, toes and wrap, filmed from beside the leg so it runs hip to foot. From the front or the toes it is a white box.
   - *Broken* means a second, crushed model swapped in on the hit. A whole prop squeezed or tilted still looks whole.
   - *Waving, running to or looking at something* has that thing in the picture, and the eyes on it: go behind the shoulder and look up at it.
   - *A thing on TV* is inside the picture: behind the rim, cut off by it, under the banner. In front of the screen it looks like a real visitor (zaiyh, 2026-12-29).
   - *A thing on a screen* fills the screen, and the screen fills the frame. A paw in front of it only hid it.
   - *Running away* shows what he runs from, behind him, in a place the viewer already knows.
   **Lens direction and places are planned and measured, not only size** (zaiyh, 2026-12-29: "all of our frames are facing one way" and "in the same set"). Write the heading and the
   place in every plan row. Two shots in a row in one place turn the lens 30 degrees or more, unless it is a deliberate push. Look at every built side of a set before staging in it.
   Measure with `projects/monster-dad/studio/cam_dir.luau`.
   **Before fixing a list of faults, sort it by cause** (prop, lens side, eye line, light) and fix the cause (zaiyh, 2026-12-29: "make sure the camera angles are right before
   fixing stop and analyze").
   - *A giant's pat* is one fingertip coming straight down on the head. A whole hand or forearm reads as a bar across the picture.
   - *A tiny action seen from far away* needs a long lens on it, and both people still in frame after the hit.
   - *Someone watching something:* the watching face first, then a cut to what they see. No little figures reflected in an eye: zaiyh read them as people standing on it
     (2026-12-29: "Doesn't make any sense").
   - *A person who left the story in a costume* keeps wearing it, so the viewer knows them.
   **Give the camera change a reason** (My Dad Is The Monster, 2026-12-29; zaiyh has not judged it yet): the fake show is filmed straight on like a stage, and the lens
   leaves the front once the real monster comes.
   - *Turning the lens to a new side* must keep the giant's face in frame when its feeling is the line. New angles that lost the face were the main fault of the first try.
   - *A shadow that must read as a shape* (horned head on the ground): flat plates held level across the sunlight. The body's own shadow is a blob.
   - *After the recording* look at the corners of one full-size frame per shot, and at burnt white per shot. Small stills hid an editor marker, and s20 went to 28% white while its
     stills looked usable.
   - *Lifting a set's light* changes every shot that uses it, and each shot's own lamps were tuned for the old light. Measure burnt white on every one of them: s24 went to 12%.
   - *A watcher and what it watches in one frame:* lens high behind its head, looking down past the horns, so the watched thing sits just above them. From the side the back hides it.
6. Storyboard of the whole video to zaiyh, to look at if he wants. Not a stop: keep working; fix any note before the long recording.

**Exit:** every shot passed on stills, hard kinds passed in motion, storyboard sent.
