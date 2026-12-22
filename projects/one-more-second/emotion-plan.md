# One More Second: emotion plan (faces and bodies)

zaiyh, 2026-12-22: "emphasize on the emotion on the character's face ... him realizing that he is messing up with the
multiverse and realizing that his mother doesn't know him anymore ... convey that message correctly without making it
look goofy. I want this to be a very fluid show." The shot plan (shots.md) names a face per row; this file says how each
emotional beat is acted. Times are from words.json (voice take 2 with the two added breaths, see notes.md).

## The rules for this video (from stage 4, lessons, and the reference reading at the bottom)

1. **The reaction is the destination.** Every emotional beat ends on the boy's face, never on the person talking.
   Mom's question is heard over HIS face.
2. **One change per shot, on the word.** A face that changes once inside the shot (smile -> stalled smile) reads; a
   held mask does not, and three changes in a second is goofy.
3. **Eyes first.** Eyes move 2-3 frames before the head, the head before the body. A blink sits right before each change.
4. **Small before big.** He is truly happy walking in ("I'm okay, Mom" with a real smile), so the stall hurts. The only
   big face in the video is the wrist grab. Everything between is held back.
5. **The body backs the face, quietly.** A hand that stops mid-wave and sinks, shoulders dropping, a half-step back,
   fingertips on the picture glass. No flailing, no hands to cheeks, no dropping to knees.
6. **He stops; the world doesn't.** Mom keeps stroking his sister's hair, the pot steams, the TV flickers. His
   stillness reads because everything else keeps moving.
7. **Distance tells it.** Mom pulls his sister in and half a step away from him. He never gets past the doormat. The
   front door stays open behind him with the dusk street in it: he is still outside his own home.
8. **Light tells it.** Warm lamp light on Mom and sister; he stands in the cooler spill from the door. The photo hall
   is dimmer and warmer; the bedroom is dark with one sliver of hall light across his eyes.
9. **Tears.** Wet lower lids from "I looked down the hall". One tear only, at "I wasn't in it." Never streams.
10. **Mouths.** Narration is his inner voice: his mouth moves only on "I'm okay, Mom." Mom, sister and Doom talk on
    their quotes. A closed mouth still wears the shot's emotion.

## Faces to make (boy; from his chosen catalog face, light_faces.py v2 + talk_faces.py)

| State | Eyes | Brows | Mouth | Used at |
|---|---|---|---|---|
| relief | soft, bright highlights | relaxed, slightly up | open smile | "I'm okay, Mom." |
| stall | same eyes, highlight smaller | inner ends start to lift | smile still there but flat, closed | "She put an arm around my sister." |
| searching | irises shift left-right between Mom's eyes (2 frames each side) | inner ends up | lips parted, no smile | "What's your name, sweetheart?" |
| hurt | heavy upper lids, wet lower lid | inner ends high, outer low | small, pressed, corners down | "I looked down the hall" to "seven" |
| remembering | lids lift a little, eyes up at the picture, a faint light back in them | soften | corners lift 1 px: the ghost of a smile | "I remembered holding her up" |
| gone | eyes drop from the picture to nothing, one tear on the lower lid | flat, tired | parted | "I wasn't in it." |
| numb | half-lidded, no highlight | flat | closed, straight | bedroom door, boxes |
| dread | small irises in more white, lit from below by the screen | up and together | parted | "There I was on the screen" |
| understanding | eyes move from the screen to his own thumb, then unfocus | drop slowly | closes | "another me had taken my place." |
| fear | wide, small irises, looking UP | high | open, teeth edge | Doom in the doorway |
| terror | widest, snaps from button to mask | highest | open | wrist contact, last frame before black |

Sister: scared-breathless, then bright and proud ("That boy saved me": she is happy, which is what makes it cruel).
Mom: startled, then warm and concerned. She is kind to him the whole time. Never cold, never suspicious.
Doom: no face. The mask tilts; the acting is in how little he moves.

## Beat sheet

| Time | Words | What he does (face, then body) | Around him |
|---|---|---|---|
| 43.25 | At home, she ran to Mom. | relief; he comes in behind her, slows on the doormat, one hand lifting to wave | sister runs the hall and hits Mom's hip; Mom turns from the stove with a dish towel, startled |
| 44.82 | "That boy saved me." | still smiling, a small proud breath; he doesn't hear "that boy" yet | sister points back at him with her whole arm, bouncing; Mom's eyes go from her to him |
| 46.14 | I said, "I'm okay, Mom." | relief, mouth talks; the wave finishes, he takes half a step in | Mom's hand goes to her daughter's hair |
| 47.83 | She put an arm around my sister. | blink, then stall on "arm": the wave hand stops in the air | the arm goes around and Mom draws her a half-step back, towel still in her fist |
| 49.62 | "What's your name, sweetheart?" | searching on "name": eyes go between hers; on "sweetheart" the hand sinks to his side and his shoulders drop | Mom leans down a little toward him, kind, head tilted; sister looks up at Mom, then at him, puzzled |
| +0.7 s breath | (silence) | he holds. One blink. Eyes leave Mom and go past her, down the hall | pot steams, TV light changes; nobody else moves toward him |
| 51.54 | I looked down the hall. | hurt arrives as he turns; he walks, not runs: three real steps | Mom and sister stay behind in the warm light, out of focus, Mom watching him go |
| 52.91 | There was my sister at two, at five, at seven. | hurt; he passes the frames, his eyes on each one a beat before his head follows | the three frames; a hall lamp; his own reflection faint in the glass of each, always beside her, never in the picture |
| 55.78 | I remembered holding her up for one of those pictures. | remembering: his hands come up to the height he held her at, the ghost of a smile | the age-two picture: she is held up by nobody, hands cropped out of frame |
| 58.00 | I wasn't in it. | gone: the hands open and come down slowly, fingertips slide off the glass; the tear | his reflection in the glass is the only place he is |
| +0.5 s breath | (silence) | he looks left, at the bedroom door | |
| 59.71 | I opened my bedroom door. | numb; hand on the handle a moment too long before it turns | door has the pale outline where a name sign used to be |
| 61.24 | Boxes where my bed should've been. | numb; he steps to where the bed's edge was and stops as if it were still there | boxes labelled in Mom's writing; four dents in the carpet where bed legs stood; dust in the sliver of light |
| 63.02 | The button lit up. | his face lights from below before he looks down; then he looks | rings glow through his blazer pocket first, then in his hand |
| 64.15 | There I was on the screen, back in the headlights. | dread; he brings the screen closer instead of pulling away | on the screen the other him is frozen mid-lunge in the same headlights as the cold open |
| 67.10 | Every time I'd pressed it, another me had taken my place. | understanding: eyes go screen -> thumb -> nothing; the hand with the button lowers an inch; he sits back against a box | the screen flicks through the earlier presses: door, cup, locker |
| 71.40 | Then the floor shook. | head snaps up, fear starts; one hand out to a box | box falls, hall light dies, dust drops from the ceiling |
| 72.88 | A man in a steel mask stood in the doorway. | fear, looking up; he backs one step into the boxes | Doom fills the door, cloak still settling, green edge light on the mask |
| 76.06 | "You have been messing with the multiverse for too long, boy." | fear; his thumb creeps toward the button while his eyes stay on the mask | Doom: one slow chin tilt on "multiverse", one step on "boy" |
| 80.24 | I reached for the button. | eyes drop to the button, jaw sets: the one brave look in the video | |
| 81.67 | He caught my wrist. | terror on contact, eyes snap up to the mask | gauntlet closes; black on the contact frame |

## Checks before these scenes are recorded

- Face crop test (stage 4): crop his face from one recorded frame of every row above and lay them in a strip. Each must
  be told apart from its neighbour at phone size without the caption. Any two that look the same: redraw the eyes.
- Goofy test: play each change at full speed. If the eye reads a "pop", add the blink before it or spread it over 3 frames.
- Body test: each row's body move starts within 4 frames of the face change and is done inside the shot.
- Mom is kind in every frame. If a still of her reads cold or scared of him, fix it.
- The world behind him moves in every one of these shots (steam, TV, curtain, dust).

## Reference reading (how to make it land without overacting)

- Eyes and blinks carry subtle emotion; small eye changes plus a blink read as sad where big head moves read as
  sleepy or silly; build a small lead-up before the moment and hold the reaction long enough to register:
  https://animationmentor.com/blog/10-advanced-acting-performance-tips-for-animators and
  https://www.animationmentor.com/blog/facial-animation-101/
- Restraint sets up the emotional reality so the one big reaction reads as emphasis:
  https://www.rmcad.edu/?p=86872
- The reaction shot is the payoff of the scene; stay close enough to catch small changes:
  https://www.backstage.com/magazine/article/reaction-shot-explained-77723/
- Distance between characters and motivated movement carry the relationship:
  https://nofilmschool.com/film-blocking-guide
