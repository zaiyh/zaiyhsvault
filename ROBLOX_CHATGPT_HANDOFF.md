# Roblox handoff for ChatGPT

You work on your own PC, in your own clone of this vault. Follow `AGENTS.md` and `workflow/MASTER.md`, like everyone else.
PC setup, the files zaiyh must copy over, running hooks by hand and the shared Studio place: sections 2, 5 and 6 of
`archive/v1/ROBLOX_CHATGPT_HANDOFF.md`, for setup only. Its workflow advice is retired.

## May I change it? (carried over; zaiyh's yes is always needed to move on)
| | Files |
|---|---|
| **Yes** | your own `projects/<your video>/`, `renders/<your video>/`, `out/<your video>/` |
| **Yes, add only** | a new entry at the top of `workflow/rejections.md`; your row in `Vault/Videos.md`; your line under "Right now"; new models in **new** `library/` folders |
| **Ask zaiyh first** | `workflow/`, `CLAUDE.md`, `.claude/`, everything in `scripts/` and `src/`, existing `library/` code, finished projects |
| **Never** | `game-design/`, another AI's active project, any check result by hand, secrets, another session's running process |

After a rejection: log it at once, then propose the rule change and wait for the yes. Stage by path, never `git add -A`, never force-push. Start commit
messages with `ChatGPT:`. The repo is public.
