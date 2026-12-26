# The old workflow (V1), kept for history

Not active since the V2 switch. Never follow it. The one workflow is `workflow/MASTER.md`.

An old note that names `lab/X` now means `archive/v1/lab/X`, except:

| Old path | Now |
|---|---|
| `lab/roblox-studio-know-how.md` | `workflow/engine.md` |
| `lab/lighting-reference.md` | `workflow/recording.md` |
| `lab/recurring-mistakes.md` | `workflow/mistakes.md` |
| `lab/professional-standards.md` | `.claude/skills/artistic-review/SKILL.md` |
| `lab/stages/old-souls-numbers.md` | `workflow/numbers.md` |
| `lab/stages/send-check.md` | `workflow/send.md` |
| `lab/story/ideas-2026-12-26.md` | `workflow/story-ideas-2026-12-26.md` |
| `skills/script-rewrite` | `.claude/skills/story-craft` |
| `skills/fight-scenes-animations-vfx` | `.claude/skills/animation`, `.claude/skills/vfx` |
| `library/camera/README.md` and `cookbook/` | `.claude/skills/camera`, `library/references/index.md` |

Still in `lab/` because scripts or games use them: `DIRECTIVE.md`, `samples*`, `scores.csv`, `config.json`, `pacing.json`, `os_clip_notes.json`, `reports/`,
`target/`. To bring V1 back: first revert any later commit titled "V2:", then `git revert --no-commit ebcd1dda..a955cfd0`, then commit. That undoes the nine V2 commits.
