# The studio's one workflow (2026-12-31)

zaiyh directs. Claude does the work and finds its own mistakes. The short rules are `RULES.md`. If another file disagrees with this folder, this folder wins, except zaiyh's newest words, which always win.
Each rule lives in ONE place; other files link to it. A new rule replaces an old line, it is not added beside it.

## The steps
| Step | What happens | zaiyh sees it | Stage files |
|---|---|---|---|
| 1 Script | story, title, the story prop | **STOP 1** | `00`, `01` |
| 2 Shot cards | one card per shot (below), voice, timing | no | `02`, `03` |
| 3 Rough cut | the whole video as simple stills under the voice, before anything is finished | **STOP 2** | `03` |
| 4 First clip | sets and cast finished, hard shots passed, the opening moving, plus a still of every set and main character | **STOP 3** | `04`, `05`, `06` |
| 5 Draft | the whole video moving, low quality | **STOP 4** | `06`, `08`, `09` |
| 6 Final | 1080x1920 | **STOP 5** | `10`, then `11` |

Only zaiyh gives the yes. Copy the exact words into `gates.json`. Silence, a general "looks good" about something else, a score or a script result is never a yes. Nothing approved changes without asking, bug fixes included.
Questions go in one message, each with a suggested answer. What zaiyh has decided: `decisions.md`.

## Shot cards
One row per shot in `projects/<video>/shots.md`. All of it is filled in before the rough cut; the scripts refuse a blank.
`| shot | words | s | size | set | must be seen | who does what | also moving | light and colour | sound | hard? | camera | props | reference |`
- **camera** starts with the move: push, pull, slide, arc, rise, drop or follow, with how much. The recorder measures that it really happens.
- **props:** only these may be in the shot. **reference:** an R-number from `library/references/index.md`, or `own: <why none fits>`.

## Chats: how nothing gets forgotten
A long chat gets summarised and loses rules. So the work is done in short, fresh chats and everything they need is in files.
- **The main chat** talks with zaiyh, keeps the state, sends clips and takes the yeses. It writes no scenes itself.
- **A fresh chat** for each stage, and for each scene while filming. `scripts/brief.py <video> <job> <shots> --goal --done` writes its brief: zaiyh's words, the rules, its cards with the shots before and after,
  the reference pictures, the camera page, the rejected models, places and look, the commands. It refuses when something is blank. Only that brief is given; nothing is added from memory. At most about 20 shots in one brief: a longer one is not followed.
- Start it with `start_session` (fresh, `use_worktree: false`: Studio reads this folder), using the prompt `brief.py` prints. **One at a time when it needs Studio.** Two may never write the same files.
- When it reports back, the main chat opens its pictures and reruns `record.py --check-only` before zaiyh sees anything. Then it updates `state.md`.
- zaiyh's words go into `projects/<video>/zaiyh.md` the moment they are said, exactly.

## The loop inside every job
1. **Aim:** in one line, what the viewer must see, understand and feel.
2. **Open the reference pictures**, load the skill. `scene-match` is the norm for sets, first clips, hard shots and light. Techniques only, never his story, sets or characters.
3. **Hardest first:** one finished sample of the riskiest kind. Nothing else of that kind until it passes.
4. **Look blind:** write what a stranger sees before rereading the card. A mismatch is a fault. A picture that needs its caption fails.
5. **Fix the cause.** Two failed fixes with one approach: change the approach. Then scale from the passed sample.

**Props tell the story:** one story prop, said by the narrator, seen early, changed in the middle, paid off at the end (`story-craft`); every other object has a reason (`set-building` step 0).

## Who animates what
Big acting moments (a hug, a handover, a rescue): Moon Animator through its MCP, on trial since 2026-12-31 (`lab/anim-tools-test/README.md`). Walks, runs, talking: `library/actions/Moves.lua`. All cameras: code; tested against Moon, no difference in the picture.

## Truth
- A technical pass and a good picture are two separate results. Scripts find broken things; zaiyh judges the look.
- Say what was seen full size, what only on a sheet, what came from a number, and what was not checked. Before anything reaches zaiyh: `send.md`.
- Never write a check result or a waiver by hand. Never work around a hook. `proof.md` lists what is and is not proven.

## Time and state
About 4 h of work for a 1-minute video, 5.5 h for 2 minutes. A clock-time ETA before anything long. Half the budget gone with no passed hard sample: simplify the shots.
`projects/<video>/state.md` is one page: where we are, what is approved (quoted), open faults, next step. Rewrite it at the end of each step. History goes in `notes.md`.
