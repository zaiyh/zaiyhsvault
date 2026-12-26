# Stage 0: start

## Fresh Codex chats

Open the vault and read `00 Start Here.md` and `lab/MASTER-PROMPT.md` before making assets or using the desktop. Root `AGENTS.md` points new chats to this sequence. For ongoing videos, recover decisions and approvals from the project's notes and gates.

If another session is recording, leave its Studio session alone. When Zay explicitly authorizes parallel prep, keep it independent of that recording and within the approved stage. Script work and Blender prop preparation can be done separately.

## Do
1. `git pull`. Check that no blender.exe, Roblox Studio recording or remotion render is running from another chat.
   If one is, wait or ask zaiyh.
   Python: every script runs with the vault's own `.venv\Scripts\python.exe` (the system Pythons have no Pillow).
2. Read `lab/MASTER-PROMPT.md` (the map) and this file. Read the other stage files only when you reach them.
3. Create `projects/<video>/gates.json`:
   `{"script_yes":"","plan_yes":"","voice_yes":"","look_stills":"","v1_yes":"","storyboard_sent":"","reviewer_run":"","v3_yes":"","sent":{}}`
   New videos get the full set of gates by themselves (MASTER-PROMPT section 5).
   (No look_gate key: it opens only when tune_check and look_check record PASSes in checks.json.)
4. zaiyh hands over everything at once: a rough story idea, the length, references, music files, and musts.
   If a piece is missing, ask for all missing pieces in ONE message. Every "must" goes into the checks from frame 1.

## Code to reuse (plumbing, NOT a style to copy)
- `projects/well/studio`: SETS with exp/fill/lift, the EMO face table, per-shot EXPO, film-set walls that hide only
  when the lens is outside, build_shots.py, M.lifts. Its SHOTS are the example of what not to make.
- `projects/name-bell`: the older structure.
- `lab/prep-done.md`: the camera kit and action library in `library/`.
- Sky Drill, Royals and Liars Blue did well on YouTube: their pacing is the bar too.

## Are the hooks on? (zaiyh 2026-12-26)
Hooks load only in a chat opened on the vault folder. No session brief at the top of the chat = they are off: run
`python scripts/hooks/session_brief.py` yourself before any work, move the chat to the vault, and tell zaiyh. Then post the
stage's checklist and the hour plan with clock times BEFORE starting the stage.

## Checklist
- [ ] Session brief seen (or run by hand); checklist and hour plan posted
- [ ] Pulled; nothing else rendering
- [ ] gates.json created
- [ ] Have his idea, length, references, music, musts (missing pieces asked in one message)

- TIME (lessons 2026-12-24, One More Second final vs Old Souls): past the budget, the first line of every message to zaiyh is hours spent, honest hours left and why. A hook block is final until zaiyh waives it in his own words; the path of a blocked file is not given to him either.
- BEFORE A NEW VIDEO: read `lab/recurring-mistakes.md`, then "How to make the next video better" in `lab/lessons.md` (search for the title; 2026-12-24, 17 points in working order, zaiyh asked for them), and send zaiyh the hour plan from its point 1.
