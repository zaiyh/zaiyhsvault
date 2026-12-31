---
name: characters
description: Casts, dresses and checks Roblox R6 characters for story videos - silhouettes, hair without scalp or gaps, faces that show the right emotion at phone size, talking mouths, extras. Use in stage 5 or when hair, faces, clothes or expressions look wrong, faint or lifeless. Not for games.
---

# Characters

**Job:** people who can be told apart as small black shapes and whose faces say the right thing on a phone.

## Principles
1. Silhouette first, then one main colour, then one odd feature.
2. Faces are a few heavy marks. Eyes and brows carry the feeling; a mouth alone is a few pixels.
3. Real Roblox avatars, worn exactly as Studio wears them.
4. A face changes on the word that matters, and the body agrees with it.
5. Extras get the same checks. One bald extra spoils a crowd.

## Method
1. Lineup: whole cast side by side in colour, then as black shapes. Two that look alike: change hair or outline, not only shirt colour.
2. Clothes suit the world, the job and the set's colours. The main person is not the colour of the furniture (R51: dark blue among dark desks).
3. **Hair:** a complete hair accessory. Names with "2/3", "Ext", "Extensions" or "Add on" are pieces and leave scalp bare. Head-size stills
   from front, back, side and above, on a posed rig, in the set's light. One colour from every side. Fringe above the pupils.
4. A failed load only warns. Count accessories after dressing.
5. **Emotion set** per named person: neutral, happy, sad, worried, shocked, angry, plus the plan's special ones. zaiyh wants detailed anime
   faces: keep them, with **thicker mouths and brows**.
   - Sad: lids droop, wet lower lid, inner brows up. Shocked: small irises in wide whites. Angry: brows low and close. Fear: wide eyes, tight mouth.
   - **Strong faces: `library/faces/Strong.luau`**, measured on 18 Old Souls close-ups (2026-12-30). Scream: mouth a third of the head wide and taller than wide, thick black line. Terror:
     tall blank white eyes, no pupils, no dark rings, with a wide turned-down mouth showing teeth; a small round mouth is surprise, not fear. Marks sit close together and low enough to
     clear the hair (`up = -.03`). Swap the two drawings every 3 frames so the mouth trembles. Try them on the hair first: `library/faces/tryfaces.py`.
   - Tears are 3-4 blue beads per eye that appear after a still moment.
6. **Blind face test:** crop the face from a recorded frame at its real size. Name the emotion without the plan. Wrong or unsure: redraw eyes and brows.
7. Talking: swap whole face images, never a patch over the mouth. Only quoted speech moves mouths, at about 2 changes a second for a laugh, faster
   only on syllables. The closed frame keeps the emotion.
8. Check every face name is registered. An unknown name fails silently and keeps the last face.
9. Profiles lose the face, because it sits on the front: head within about 40 degrees of the lens.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R20 | white-eyed gasp, then gritted teeth: readable at any size |
| Works | R19 | smile stays while tears fall: the viewer works it out |
| Works | R07 | the face flips on the beat |
| Works, ours | R43's smirk | one clear expression framed by red hair |
| Failed | R46's looker | skin nearly white and eyes under hair |
| Failed | R57 | expression burnt away |
| Failed | One More Second V1 | diving at a car with half-shut eyes |
| Failed | Memory Shop, Mum's first "sad" | half-shut lids read as scorn; replaced by low and weeping sets |

## Limits
R6 drops layered clothing and many new hairs. Partial transparency on hair flickers. Face images draw blank for a few frames after Studio restarts:
warm up before judging.

## When it goes wrong
Rejected faces, hair and clothes: `workflow/rejected-models.md`. "Hair looks bad": change the hair, do not nudge it twice. "Face does not match": eyes, not mouth. "Boring": heavier marks and faster changes.
"Can't tell who": silhouette.

## Done when
Black-shape lineup reads; four-side hair stills are clean for everyone; every emotion passes the blind face test at the plan's size; talking frames
keep the feeling.
**Tools:** `scripts/roblox/light_faces.py`, `talk_faces.py`, `mouth_levels.py`, `tech_check.luau`, `workflow/engine.md`.
