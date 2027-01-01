# Stage 0: session start

0. zaiyh works on three computers. Run `git pull`, then `.venv\Scripts\python.exe scripts/sync_memory.py` (shares the memory notes, puts old skills away). Save a memory note: run it again. No `out/ref` there yet: `git clone https://github.com/zaiyh/zaiyhsvault-ref out/ref` (private, about 1.2 GB). Anything another computer needs goes in the vault and is pushed. Finished videos, places and voices are in the private repo's releases: `gh release download <video> -R zaiyh/zaiyhsvault-ref`.
1. Started with a brief? Read only that brief: it is complete. Otherwise: `workflow/RULES.md`, `workflow/MASTER.md`, then the video's `state.md`, `zaiyh.md` and `gates.json`. Nothing else yet.
2. Confirm which video, which PC, and whether another chat or recording is using Studio. If so, do not touch Studio.
3. Check that the hooks fired (the session brief is at the top of the chat). If not, say so and run the brief by hand.
4. Read the current stage file and its rows in `mistakes.md`. Post the exit list and an ETA.
   Two computers at once: each works on its own video. Write its name in `.claude/live_video.txt` there, pull before each step, push after it, and touch no file of the other video.
5. New video: review the Graphify notes first (`workflow/notes-review.md`), then read `workflow/start-kit.md` once. Make `projects/<video>/` with `gates.json` (copy `workflow/templates/gates.json`), `state.md` from `workflow/templates/state.md`, `zaiyh.md` (every word zaiyh says about this video, copied exactly) and `notes.md`. Put its name in `.claude/live_video.txt`.
6. Studio work: confirm the place name, save it, set quality 21, check nothing covers the window.

**Exit:** right video, right stage, next action named, Studio free or left alone.
