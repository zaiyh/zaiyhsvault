# V2 report (2026-12-26): deliverables A to H

Status: built on branch `workflow-v2`. **Not active yet**: see H.

## A. Executive summary
**Why the old workflow failed** (evidence: `audit.md`)
1. The checks measure pixels. None asks "does this picture show the line?". `look_check` passed Class Photo V1 twice while the reviewer scored it 45.
2. Rules reached the work late or not at all. The session brief shows the wrong stage's mistakes.
3. Many shots were built before one hard one passed, then nudged. Memory Shop: nudging poses for three rounds moved the score from 45 to 50.
4. Every incident added a rule and none was removed. `tune_check` passed 0 of 270 runs on five earlier videos, which taught overriding.
5. Gates had holes, and running over time never forced a change of approach (One More Second: 42 h against 4 h).

**Greatest artistic weaknesses:** no single target in the frame, openings that start normal, arms and hands, lost faces, bodies that stand.
**Greatest technical weaknesses:** hands aimed separately from body and lens; cameras that take the first clear angle; checks used as quality judges.
**Working well:** story approvals, the locked voice, the frame-by-frame recorder, walk and run, the defect scans, set dressing (already close to the reference).
**Changed:** one short workflow, look-first judging, hardest sample first, twelve skills, a searchable library of real moments, causes logged instead of rules
piled up.

## B. External research
`research.md`: sources, findings, professional techniques, tools, recommended and unnecessary tools, verified limits, open assumptions. Nothing was installed or bought.

## C. Reference analysis
`library/references/index.md`: 60 moments with file and timestamp (38 reference, 11 of ours approved, 11 failed), what the eye goes to, why, and what to do in
Studio. Where ours falls short, in order: walls and lamps outshine the person (R50, R51); openings start normal (R50 against R01-R05); arms and hands (R52, R54);
faces lost (R57, R59); people posed for the lens (R53); unreadable clues and blocked lenses (R55, R58); unusual images come late; night too black (R60). More props
will not fix any of these. Each has an owner: lighting, story-craft, physical-contact, characters, animation, camera, art-direction.
Limits: judged from frames, not live playback; no sound; Streetlight and Memory Shop V1 were not on this PC.

## D. Audit of the old workflow
Component table: `audit.md` section 6. Final verdicts, which replace it where they differ: `verdicts.md` (zaiyh: keep only what finished work proves).

## E. The new workflow
| Part | Where |
|---|---|
| Master prompt, loop, three approvals | `workflow/MASTER.md` |
| Stages 0-11 | `workflow/stages/` |
| Twelve skills | `.claude/skills/` |
| Reference retrieval | `library/references/index.md`, searched by tag |
| Artistic standard, 100-point rubric | `.claude/skills/artistic-review/SKILL.md`, used by `.claude/agents/qa-reviewer.md` |
| Technical validation | `workflow/stages/08-technical.md`, `workflow/numbers.md` |
| Knowledge | `workflow/decisions.md`, `mistakes.md`, `engine.md`, `recording.md`, `proof.md` |
| Improvement | `workflow/learning.md` (eight causes), `rejections.md`, stage 11 |
| New tools | `library/camera/ShotFinder.lua`, `library/actions/Contact.lua` |
| Efficiency | a session reads the master page, one stage, one skill and 2-4 references; master, stages and skills together are about 11,000 words |

## F. Implementation
- **Created:** everything in E, plus `workflow/send.md`, two project `state.md` files, `archive/v1/`, `static_check.py`, `hook-changes.py` (proposal, not applied).
- **Modified:** `CLAUDE.md`, `AGENTS.md`, `00 Start Here.md`, `Vault/Studio.md`, `library/README.md`, `ROBLOX_CHATGPT_HANDOFF.md`, the reviewer.
- **Preserved:** recorder, voice, check scripts, sets, props, Remotion assembly, all project folders and approvals, `lab/DIRECTIVE.md` (zaiyh's words), script data in `lab/`.
- **Retired:** the camera kit as shot chooser, the shot cookbook, `look_check` and `tune_check` as judges of quality, the old stage files, the two old skills.
- **New dependencies:** none.
- **Skills:** load by their description, or by name from the stage file. Sessions opened in the parent folder must read them by path.
- **Session start:** the hook's brief names the next stage; `state.md` says where the video is.
- **Known limits:** the reviewer is stricter than zaiyh (see G); nobody can hear the sound or watch live; ShotFinder knows geometry, not beauty; Contact handles reaching, not hugs; the personal copies of the
  two old skills still load on this PC, and `CLAUDE.md` tells sessions to ignore them.

## G. Verification
**Static (done; nothing recorded or rendered)**

| Claim | Evidence |
|---|---|
| Files, links and skill headers | `static_check.py`: the only open item is `lessons.md`, which moves at activation |
| Approvals and check results unchanged | all 19 approval and check files identical to main at ebcd1dda |
| Games untouched, nothing deleted | no `game-design/` file in the diff; old documents are moves |
| New tools do the maths | 20 of 20 known-answer tests in a blank Studio place, temporary blocks removed |
| Index matches the footage | 12 of 60 entries opened again and compared |
| Hooks still run | six self-tests pass on the real hooks, and on the changed copies |
| Reviewer tells failures from approved work | **Only partly.** Blind test on eight old moments (A R57, B R39, C R52, D R45, E R55, F R49, G R54, H R43): failed 4 of 4 rejected, but also 3 of 4 approved, and ranked C and G above D, F and H. Strict, not yet accurate. The test had no clip to set the eye and only four small frames each. Its unclear scoring rules were fixed after; not retested |

**Production (not done):** no scene has been made with V2. Nobody can say yet that videos look better. `workflow/proof.md` lists what must be proven.

## H. Migration
- **To activate:** apply `hook-changes.py` to the hooks, move `lab/MASTER-PROMPT.md`, `lab/stages/`, `lab/lessons.md` and `lab/recurring-mistakes.md` to
  `archive/v1/lab/`, run the static check and hook self-tests, merge to main, push, save in Graphify, update the parent-folder `CLAUDE.md` and memory, then every PC pulls.
- **What the hook change does:** same blocks, same approvals. It changes where messages point, fixes the wrong stage's mistakes being shown, and the session brief
  stops waiting for `tune_check` before it ticks the look step.
- **New sessions enter by themselves:** `CLAUDE.md` and the session brief both name `workflow/MASTER.md`.
- **Old rules stop:** nothing active links to them; the archive says never to follow it.
- **To go back:** `git revert -m 1 <merge commit>`.
- **Needs zaiyh:** the typed words "waive rules", for the hooks and `MASTER-PROMPT.md`. The merge waits for that, because untouched hooks would send every session
  back to the old files.
- **To validate in production:** each row under Unproven in `workflow/proof.md`, first on Class Photo and Memory Shop.
