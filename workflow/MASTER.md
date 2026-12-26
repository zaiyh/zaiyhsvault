# V2: the studio's one workflow

zaiyh directs. Claude does the work and finds its own mistakes. If another file disagrees with this folder, this folder wins, except
zaiyh's newest words, which always win. Quality is judged by looking at pictures and movement. Scripts only support that.

## The loop, every time
1. **Aim.** Say in one line what the viewer must see, understand and feel.
2. **Retrieve.** Load the skill for the job and open 2-4 matching entries in `library/references/index.md`. Look at the frames, not only the words.
3. **Hardest first.** Make ONE finished sample of the riskiest kind of thing. Nothing else of that kind is built until it passes.
4. **Look blind.** Open the full-size frame. Write what a stranger sees BEFORE rereading the plan row. Then compare. A mismatch is a fault.
5. **Fix the cause.** Two failed fixes with one approach means change the approach: other staging, other angle, other prop, other action.
6. **Then scale.** Build the rest from the passed sample.

## Stages
| # | Stage | Ends with | File |
|---|---|---|---|
| 0 | Session start | right video, right rules, right next step | `stages/00-session.md` |
| 1 | Story and retention | script and title that pass the story gates | `stages/01-story.md` |
| 2 | Visual development | the look on paper: colour strip, sets, hard shots | `stages/02-visual-development.md` |
| 3 | Shot plan, voice, timed reel | **APPROVAL 1: STORY**, then voice and reel | `stages/03-preproduction.md` |
| 4 | Environments | every set passes its look sample | `stages/04-environment.md` |
| 5 | Characters | cast passes close stills and a walk | `stages/05-characters.md` |
| 6 | Camera and animation | hard samples, first scene, **APPROVAL 2: LOOK**, then the rest | `stages/06-shots.md` |
| 7 | Artistic review | independent reviewer passes every shot | `stages/07-artistic-review.md` |
| 8 | Technical validation | the scripts find nothing broken | `stages/08-technical.md` |
| 9 | Recording, edit, sound | finished cut | `stages/09-post.md` |
| 10 | Final review | **APPROVAL 3: FINISHED VIDEO** | `stages/10-final.md` |
| 11 | Learning | causes fixed, results logged | `stages/11-learning.md` |

Read only the current stage file. 7 and 8 also run on each sample in 4, 5 and 6; they are not only a step at the end.

## Skills (load the one the job needs)
story-craft, art-direction, set-building, materials, lighting, characters, animation, physical-contact, camera, vfx, edit-and-sound,
artistic-review.

## Approvals
Three, and only zaiyh gives them: Story, Look, Finished. Quote the exact words into `gates.json`. Silence, a general "looks good" about
something else, a score or a script result is never an approval. Nothing approved changes without asking, bug fixes included.
Between approvals, keep working. Ask only for a story, look or cast choice, money, a change to something approved, or a big overrun.
Put all questions in one message with a suggested answer each. What zaiyh has decided: `decisions.md`.

## Truth
- Technical pass and artistic pass are two separate results. Neither stands in for the other.
- Say what was seen full size, what was seen only on a sheet, what came from a number, and what was not checked.
- Before anything reaches zaiyh: `send.md`.
- Never write a check result or a waiver by hand. Never work around a hook. Never send a known fault without naming it first.
- A part of this system counts as proven only after finished shots prove it. `proof.md` lists what is and is not.

## Time
Budget: about 4 h of work for a 1-minute video, 5.5 h for 2 minutes. Give a clock-time ETA before anything long. At half the budget with
no passed hard sample, stop and simplify the shots. Work on something else while a recording runs.

## State
`projects/<video>/state.md` is one page: where we are, what is approved (quoted), what is proven, open faults, next step. Rewrite it at the
end of each stage and before a chat ends. Detail and history go in `notes.md`.
