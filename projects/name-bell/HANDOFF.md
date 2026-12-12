# Handoff: Your Name Rings At Ten 🔔 (`name-bell`)

Written 2026-12-12 at the end of stage 2. Branch: `name-bell` (pushed). Read this, then `notes.md`.

## Where we are
- Stage 1 titles: done (zaiyh picked "Your Name Rings At Ten").
- Stage 2 script: **approved** (`script.txt`, v2, 693 words, about 2:34 at 270 wpm; longer than the samples on purpose).
- Stage 3 voice-over: **next**. Waiting for zaiyh's ElevenLabs file.

## What to do next
1. git pull on `name-bell`. Check nothing else is recording or rendering (blender.exe, Studio recording, remotion).
2. Read `00 Start Here.md`, `lab/lessons.md` (all), `lab/MASTER-PROMPT.md` (the SEND CHECK and no-hiccup system),
   `skills/blocky-3d-story-video/SKILL.md` stage 3.
3. Voice-over, the same recipe as Sky Drill (`projects/sky-drill/notes.md`, "Stage 3"):
   - raw read: ElevenLabs "Adam - Dominant, Firm", eleven v4 -> `audio/narration_eleven_raw.wav`
   - align -> `words_v1.json`; measure raw median pitch (librosa pyin); `VOICE_PITCH_ST` = 12 x log2(186 / raw Hz)
   - `slow_section.py` (it speeds the whole read to ~270 wpm and slows one range): slow the reveal, from
     "And I'd just handed him the key" back through Mum's lines ("He sends me a list every year..."), to about 200 wpm
   - `voice_check.py`; send zaiyh the result to listen to. Gate: zaiyh approves.
4. **Before stage 4: build the QA reviewer agent and the auto-checks** (MASTER-PROMPT.md "NO-HICCUP SYSTEM" a-e, and
   memory note qa-reviewer-next-project). This was postponed from Sky Drill and is due now.
5. Then stage 4: cast and sets (Roblox Studio, Old Souls style, real Roblox avatars, Blender-built sets saved in library/).

## Decisions from zaiyh (this chat)
- Music: "Fallen Down" (`C:\Users\isaia\Downloads\roblox short soundtrack\undertale-fallen_down_but_more_comforting.wav`).
  **No licence check needed, ever** (MASTER-PROMPT.md updated).
- **Every story is 10/10 on every gate**, written in a plain human voice like the Old Souls transcript
  (`out/ref/old_souls_transcript.txt`); no robot-sounding lists or filler. Now in `skills/.../story-rules.md`.
- Sky Drill: zaiyh uploads to YouTube himself (no tool here can post a new YouTube video); the upload copy and thumbnail
  were sent to him in chat.

## The story in one breath (spoilers)
The bell rings every child's real name and job at ten; "Silent" kids go up the tower and never come down. The narrator's
Mum is the bell keeper (sings flat, bread "for the birds", key in her coat, Dad was rung Miner and never came back up). The
night before their ringing, the narrator finds a list in Mum's handwriting with their own name: Silent. They take it, and
Mum's key, to the mayor (mint, counts Miners on his fingers), who says "Show me". In the tower: twelve hidden kids, Tam
(Old Pell's son) and Mum. The mayor writes the list for his mine; Mum rang Silent to hide the ones she couldn't send. The
narrator handed him the key. At dawn the mayor takes the big rope; the narrator and the twelve kids ring the patterns Mum
taught: "Keeper" for the narrator, the mayor's name followed by silence. Nobody argues with the bell. Last line: "Now it's my hand."

## Cast and places (from the script, for stage 4)
- Cast: narrator (10), Mum (bell keeper), the mayor, two guards, Old Pell, Tam (about 21), 11 other hidden kids,
  townsfolk at the ringing.
- Places: bell square on ringing day (lived in, festival), home (Mum's coat), tower door at night, tower stairs (200 steps),
  bell chamber with many ropes, the mountain mine (Dad's story, a vignette).

## To start the next chat, type
> next video: name-bell, continue from stage 3. Read projects/name-bell/HANDOFF.md.

and attach the voice-over file.
