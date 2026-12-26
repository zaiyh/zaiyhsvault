# Stage 4: cast and animation

Checked by zaiyh in the V1 clip (stage 6).

## Cast
- Real Roblox avatars only (never home-built blocky ones). Catalog hair, clothes and accessories go on exactly as
  Studio wears them (AddAccessory, no splitting, no re-tinting). Clothes fit the world.
- Extra characters share the cast's body style. Same R6 as Old Souls.

## Movement
- R6, Mixamo clips (`ReplicatedStorage.MixamoR6`) for walks, runs, sits, idles and gestures. Action library in
  `library/` (point, carry, reach, turn and look, shout, hug, pull along, sit/stand, climb, kneel, knock, drop, wave,
  startled, cry).
- Walks: stride widened so legs and arms swing ~35-45 deg; walk ~3.6 studs/s; run ~7 with a hard forward lean.
  Everyone who moves takes real steps (no gliding). Check a walk PLAYED, not as stills.
- A run or walk is laid beside an Old Souls run/walk of the same framing as 8+ consecutive frames each BEFORE any
  shot uses it (zaiyh 2026-12-23, One More Second V1: "that running / walk animation looks pretty bad ... It's not
  supposed to walk"). Stills and frame-change numbers do not show a bad gait.
- Every shot has an action. Nobody stands idle; never an idle A-pose. Background people move too.
- Gestures are posed and held, never constant noodling. Characters touch when the story says so (a hug, a pull).
- Seated people sit ON the seat with legs hanging; feet on real ground; nothing through a body, chair or wall.
- Held props are attached to the hand and read as the object (a lit lantern, not a black block).

- Back Row girls wear the same uniform trousers as the boys (zaiyh 2026-12-14, after a flat skirt, a 3D skirt and
  shorts were all rejected). Never a flat classic skirt texture alone: on R6 it reads as bare legs.
- Hair is one colour; check front AND side (Hana's catalog hair was blonde in front, brown behind: seen only from the side).
- A complete hair, never an add-on: names with "n/3", "2/2", "Ext", "Extensions", "ADD ON" (mostly asset type 8) sit
  over a base and leave the top of the head bare. Pick a type-41 hair accessory or wear the whole set (zaiyh 2026-12-19:
  "Fix his best friend's hair", Nate wore curly 2/3 of 3).
- No scalp shows through hair from any side, extras included (sparse curl meshes do this). Judge it on a head-size still from
  front, back, side and above, never on a full-body line-up (zaiyh 2026-12-25, Memory Shop: "his hair looks bad").
- Seated people fit their seat and have room each side: shoulders (arms out) are ~4 studs wide on our R6, so seats in
  a row sit >= 4.5 studs apart centre to centre; if a set's chairs/stools are closer, space the furniture out
  (zaiyh 2026-12-19: "make sure the characters will fit in the chairs without being squished").

## Faces
- Bold decals that change with the beat (EMO table: scared, worried, angry...).
- An emotion face redraws the EYES and brows, not only the mouth, and is checked in a recorded close-up before any
  shot uses it (zaiyh 2026-12-23, One More Second V1: "the facial expressions need to match the scene"; Eli dived at a
  car with half-shut eyes). Every shot in the plan names its emotion; the neutral face is never the fallback.
- Named characters get faces with character (bold anime eyes, highlights, brows; blush for girls), chosen from a
  lineup sheet of catalog faces, never a plain line face (zaiyh 2026-12-14: "the faces are boring especially on Hana").
- Every speaker's mouth moves and stays inside the face, including closed-mouth frames (they still wear the shot's
  emotion: the Well's default-grin bug).
- Eyes visible when the line needs them (catalog fringe over the eyes: put the lens a little under eye level).

## Studio trap
- Studio caches `require()`: require a fresh `:Clone()` of any module you edit, and check in REAL recorded frames.

- To move an accessory for good, move its Handle's Attachment (`fit` in `projects/streetlight/studio/cast.luau`); a moved
  Handle or edited weld snaps back when the rig is copied. Check it on a POSED rig in a recorded close-up.

## Checklist
- [ ] Real avatars, accessories as Studio wears them
- [ ] Walks/runs step at the right speed and swing
- [ ] Every actor has an action; no A-pose
- [ ] Mouths move inside faces; faces match the beat
- [ ] Sitting, feet, held props correct
- [ ] Every seated actor measured in Studio: no part inside another actor, a neighbour's seat or desk (Eyes Down 2026-12-19)
- [ ] Every cast member seen from the front, from ABOVE, from the back and side at close range: hair covers the whole head (Eyes Down 2026-12-19: Nate's add-on curls left his crown bare) (Shield Summon 2026-12-15: bow hero wore bangs only; Vera's main hair never loaded, bald under a tuft). A failed LoadAsset only warns, so check the hair accessory is actually there
- [ ] Held/named props are detailed catalog meshes, never part-built (Shield Summon 2026-12-15: "Those models aren't detailed enough"); a close still of each beside an Old Souls close-up; held props face the lens (a shield side-on reads as a plank)

## From past videos (lessons.md line refs)
- Narration is the narrator's inner voice: no mouths move on narration lines. (234)
- Expressions change on the meaningful word; eyes look at things. (355)
- Emotion shows in the body (kneel, reach, cry). A sick character looks sick. (713)
- Gestures reach their pose in 2-4 frames. Falls and flights are fast (12-20 frames), never a slow float. (296)
- Actions fill the shot: wind-up, hold, arc, follow-through. A real swing, not just holding the prop. (586)
- Keep crowds out of a walker's lane. Climbers follow the step under the foot and tilt with the slope. (357, 328)
- Vehicles turn so the front points along the path. Props tied to something vanish with it. (499, 206)
- Robots or costumes go over the same body as the cast. Clothes chosen per video say who each character is. (779, 76)
- One of zaiyh's main characters appears in every video; all others are new. zaiyh confirmed 2026-12-14. (80)
- Faces act (zaiyh 2026-12-14, Back Row: "focus on the facial emotions ... don't just have still faces"): every named
  character has emotion faces (at least neutral, sad, happy, worried/shocked) and talking mouths, chosen per shot in
  the shot table's EMOTION column; a face held unchanged through an emotional beat is a fault.
  The emotion must READ AT SHOT SIZE (zaiyh 2026-12-14: "I want the emotion ... expressed on their face when they're
  being shown. That's what makes people want to watch"): a mouth-only change is a few pixels in a full shot and hair
  hides the brows, so the eyes carry it (sad = heavy lids drooping + wet lower lid; shocked = small irises in wide
  whites; scripts/roblox/light_faces.py v2) and the body backs it (head down, slumped, hands). Check: crop the face
  from a recorded frame of each emotional shot and compare with the neutral face; if you can't tell which is which,
  it's a fault.
