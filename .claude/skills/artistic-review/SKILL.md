---
name: artistic-review
description: Judges how a Roblox story video looks, moves and tells its story with a blind look and a 100-point rubric, separate from technical checks. Use on every first sample, scene, storyboard and final cut, before zaiyh sees anything, and when a picture feels wrong but every script passes. Not for games.
---

# Artistic review

**I do this look myself, two fix rounds at most, and send no score** (zaiyh, 2026-12-29: the reviewer "makes my quality worse"). The reviewer agent and the points below are only for when zaiyh asks for them. Steps: `workflow/stages/07-artistic-review.md`.

**Job:** find what is wrong before zaiyh does. Technical results are reported separately and never raise this score.

## Method
1. **Set the eye.** Open pages of a clip zaiyh approved ("Memory Shop V1 sharp" or "Streetlight V1"). That is about 82. Then 2-4 index entries of the same beat.
2. **Blind look.** Open each frame full size, before the plan row. Write one line: who, doing what, feeling what, where the eye went first.
3. Read the row. Mark each shot: shows it, half shows it, does not show it.
4. **Tests:** greyscale at 120 px (is the person found at once?); black shape (does the pose read?); face crop (name the emotion); hand (what does it hold, does it touch?).
5. **Movement:** motion pages, eight frames in a row. Follow a foot, a hand, the head. Stills only: movement is UNVERIFIED.
6. Watch in order as a stranger. Write the first second you would swipe.
7. Go through `workflow/mistakes.md` rows that apply, by ID.
8. Score. Every point taken off names a frame.
9. Before calling something missing or see-through, open the full frame. Still unsure: write UNSURE and how to test it.

## Rubric (100 points)
| Part | Points | Full marks look like |
|---|---|---|
| Tells the line | 20 | a stranger writes the plan's must-see without help |
| Focus and composition | 15 | one target, found at once, with layers |
| Light and colour | 15 | person stands apart from the background, mood is felt, source believable |
| Acting and movement | 15 | thought, weight, reaction; someone is always doing something |
| Contact and staging | 10 | touch is believable, nothing blocks |
| Characters and faces | 10 | emotion named at phone size, hair and clothes clean |
| Place and surfaces | 10 | lived in, right size, clean, continues past the frame |
| Flow and hook | 5 | no repeats, no swipe point, frame 0 odd and clear |

Give each part a percentage of its points too. The reported SCORE is the **lowest part's percentage**, so a weak part cannot hide behind the total. Report the
100-point total beside it. Pass: lowest part 80 or more, no Critical, no Major. The total never decides a pass.

- PARTS are written as percentages. For several shots, each part takes its **worst** shot, not the average.
- Stills only: judge acting from the poses, and write movement as UNVERIFIED if the plan's point is the motion itself. An unverified part is left out of the
  lowest part and the total is given out of the points that were judged. It is never a pass for a clip.
- Flow and hook: frame 0 and swipe points only for an opening. Elsewhere judge repeats and order.

| Severity | Means |
|---|---|
| **CRITICAL** | the shot fails its line, or something is broken: hidden subject, lens in a wall, bald head, approved shot changed |
| **MAJOR** | the line is still understood, but an ordinary viewer notices: hand off its target, stiff or sliding walk, flat or burnt face, bland hero prop, dead shot |
| **MINOR** | seen on a second look |
| **POLISH** | taste. The filing script calls this Optional |

One root fault that hits many shots is one entry with all its shots, plus its likely cause. That is how staging problems are found instead of forty nudges.

## Judging examples
- Pass: R16, R18, R26, R30. Small, blocky and simple, and each reads at once.
- **R54 is a Major although every surface is clean:** the arm hides the drawing the line is about.
- **R51 is a Major although the hall is handsome:** the boy is lost.
- R38 is a weak reference shot. A reference is not always right.
- Not a fault: one-stud arms, no fingers, plain feet. That is R6.
- Something zaiyh approved is Minor at most, unless it changed.

## Reply in this form (`scripts/review_record.py` reads it; keep it exact)
```
VERDICT: PASS | FAIL
SCORE: <lowest part, 0-100>
PARTS: line <n>, focus <n>, light <n>, movement <n or UNVERIFIED>, contact <n>, faces <n>, place <n>, flow <n>
TOTAL: <weighted total>/100
BLIND: <shot: what a stranger sees>, one per shot
FAULTS:
- [Critical|Major|Minor|Optional] <frame or range> <shot> <what is wrong> [seen full | sheet | number | UNSURE] -> <what to change, staging before nudging>
BESIDE THE REFERENCE: <2-4 lines>
CHECKED: <pages and frames opened, shots covered>
UNVERIFIED: <what could not be judged>
```
List only open faults. Do not repeat fixed ones: the filing script counts every line.

## Limits
**Tested blind, 2026-12-26:** eight old moments, four frames each, no names, no clip to set the eye. It failed all four rejected ones, and also three of four that sit
inside videos zaiyh approved; two rejected ones scored above those three. So a FAIL is a list of things to look at, not proof the shot is bad, and the score alone never
ranks two shots. Always set the eye first (step 1). Not retested since.
Reviewers vary by about 4 points and are not zaiyh. Compare items between rounds, not totals. A review of stills never stands for a clip.

## When it goes wrong
zaiyh rejects something that passed: add that frame here or to the index as a rejected example, and find which test should have caught it.

## Done when
Every shot has a blind line, every fault has a frame, parts and total are given, and what was not seen is said.
**Tools:** `scripts/roblox/review_sheet.py`, `scripts/review_record.py`, `.claude/agents/qa-reviewer.md`.
