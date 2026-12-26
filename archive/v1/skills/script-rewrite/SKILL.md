---
name: script-rewrite
description: Write the script AND title for zaiyh's story videos from his rough idea, following every one of his script rules (Old Souls voice, hook in the first line, one simple mystery with one twist, planted clues paid off, ending that breathes, word count for the target length). Also rewrites a full script he sends. Use whenever zaiyh gives a video idea, a rough story, a premise, a script or a new-video handover, or asks for a script, a title, or to fix, tighten or check a script, even if he doesn't say "script".
---

# Write zaiyh's script and title from his idea, by his rules

zaiyh gives a rough idea of the story; I write the script and come up with the title, using his rules (zaiyh
2026-12-14: "I'm just gonna give you a rough idea ... You write it and come up with the title for it. But you use my
rules to write it."). If he sends a full script instead, I rewrite it to fit the same rules. This file is the ONE list
of his script and title rules. It merges `lab/story/` (story-rules, script-rules,
titles-and-scripts, title-script-style) and his later corrections. Where those older files disagree with this one,
this one wins: they're kept as background only.

## What stays his (never change without asking)
Everything his idea names: the premise, characters, twist, ending, world, and any line or moment he marks as a must.
What he leaves open (clues, the twist's mechanics, dialogue, the hook) I invent, by the rules below.
If his idea breaks a rule (e.g. 5 named characters, two twists), make the smallest fix that keeps his idea and list
it under "story changes" so he sees it.

## The title (I write it)
- 3-6 words, Title Case, present tense, one emoji at the very end that pictures the central thing
  (e.g. "Stars Fall On The Rich").
- States the world's rule as a plain fact or a warning ("Don't ..."). Everyday nouns a kid knows.
  Never says "I", never asks a question, never hints at the twist.
- Makes the viewer ask "what happens if ...?". Give 3 options and say which one I'd use.

## The rules (newest first wins)

**Length** (it decides the time budget too)
- Words = target minutes x 205 (~205 wpm voice). ~1 min = ~205 words, ~1:30 = ~305, ~2 min = ~410, hard max ~600.
- If he gave no target length, keep his length but never over 600 words. The Well's 772 words = 3:48 ("extremely long").

**Hook (first ~3 seconds)** (2026-12-13: openers lose viewers; the rest of the stories do well)
- Line 1 is the personal cost or the shock: what happened to ME. Then the rule. No calm world set-up first
  ("In this world, ..." as an opener is out).
- Frame 0 is that event already happening, so line 1 must be something you can SEE.
- Write 2-3 hook options and say which one I used.

**Keep it simple** (2026-12-13: Name Bell and The Well were "rushed, hard to follow, the mystery was kind of terrible")
- One rule, at most 3 named characters, one secret, one twist said in one plain sentence.
- Explain no hidden mechanism beyond one line.
- Test: the whole story in 3 sentences. If that's hard, it's too complicated.

**The mystery** (2026-12-08; one twist beats five)
- A central question raised in the first 3 seconds, and the viewer asks "what am I missing?", not "what next?".
- Belief ladder: belief A, evidence breaks it, belief B, evidence breaks it, the truth, which changes what the opening meant.
- One twist type: false villain, false solution, hidden motive, the world's rule is wrong, hidden connection,
  reversed threat, or the opening re-read.
- Fair play: 2-3 moments on screen before the reveal that make it make sense on rewatch. A shock that makes sense in
  plain logic afterwards, with a human motive behind it.
- Every clue is planted early (an object, note, photo, locked door, moved thing) and paid off later. A clue with no
  payoff is cut. Nothing in the set-up is decoration.
- Each big beat is a different kind: oddity, evidence, contradiction, decision, consequence, bigger than we thought.
- A false resolution early (it seems fixed, then it isn't) works well. A world rule may be said fast up front only if
  the story later breaks, fakes or misreads it.
- Make it personal within 20 s: a loved person at the centre, a deadline.
- No 12 s without a turn; a new question every 5-8 s; good/bad feeling swings about every 6 s.
- Dark comedy, not dark all the way: the most unsettling find in the most cheerful-looking place.

**The ending** (2026-12-13: endings felt crammed)
- The main payoff sits in the last 10-15%; give the ending ~15% of the words and let it land.
- It pays off or re-reads the opening; the last line calls back to the first third. Nothing new in the coda.
- A short, finished, cold last line (4-14 words). Solving the problem alone is not enough.
- Leave room for a pause before the closing line (the voice slows there).

**The voice and writing** (2026-12-12: "random stuff that seems robot generated")
- Write like the Old Souls transcript (`out/ref/old_souls_transcript.txt`; re-read it first): an honest, plain
  first-person narrator ("Honestly, I ..."), real dialogue that sounds like people, concrete details.
- Every line moves the story, plants something or pays something off. Otherwise cut it.
- Never: nickname or stock lines ("They call me Gray Boy." / "Now everyone calls me ..."), whimsical lists of world
  examples, clever-sounding lines that say nothing, a moral said out loud, anything that reads machine-written.
- Short sentences: median 5-7 words, about a quarter 4 words or fewer, only one or two long ones (max ~25).
  Fragments at the peaks ("Mud. Miles of it."). Starting with And / But / Then is fine.
- Everyday words a kid knows. Sound words as their own sentence ("Crack!"), one per big impact.
- Speech is short; a one-word line can land the joke or the feeling.
- Family or one loved person is the emotional anchor. Payoffs that land: winning with a planted thing, a doubted
  person proved right.

**Written for the captions and voice**
- Captions show one word at a time, lowercase, punctuation gone. Capitals only for "I" and names.
- Numbers written the way they're read aloud (digits only if he wants digits on screen).
- Never reuse anything from the reference samples or earlier videos: `script_check.py` shows shared five-word runs
  and taken names (`lab/story/title-script-style.md` section 8 and `lab/scores.csv` list what's taken).

## How to do it
0. Questions first (zaiyh 2026-12-14): read his idea and list every gap I would otherwise guess (who the twist is
   about, the ending, the main character, tone, a must). Ask them ALL in ONE message, with my suggested answer for
   each so he can just say "yes". Add the production questions in the same message (how the sets should feel,
   cast, references, musts) so production needs no extra stop. One round only; anything still open after that, I decide by the rules.
1. Read the Old Souls transcript. Plan first, briefly: his story in 3 sentences, the central question,
   the one twist + 2-3 fair-play clues, each clue's plant and payoff, the ending. Keep his musts.
2. Write it. Save his idea as `projects/<video>/idea.txt` and the script as `projects/<video>/script.txt`.
3. Run `.venv\Scripts\python.exe scripts/script_check.py projects/<video>/script.txt`.
   Use only: median/longest/short-sentence numbers, quoted lines, and the uniqueness lines.
   Ignore its "words" and "sentences" ranges: they come from the old 2-minute samples at 188 wpm; the length rule
   above wins.
3b. Second pass (zaiyh 2026-12-14): treat the draft as "just okay". Rewrite it once more, harder: cut every line
   that doesn't move/plant/pay, sharpen the hook, make dialogue sound like people, check nothing reads
   machine-written. Then run script_check again.
4. Score every gate out of 10 (be honest; fix the weakest, then rescore):
   hook pulls in the first 3 s · the central question is gripping · simple enough to tell in 3 sentences ·
   developments matter · clues planted and paid off · stakes rise · twist unexpected but logical · ending pays off the
   opening and has room · no line could be cut · sounds like a person (Old Souls voice).
5. Send zaiyh ONE message: the title options, the script, "N words = M:SS", the score table (all 10s), the hook
   options, and any "story changes" to his idea, each on its own line.
6. His yes is `script_yes` (his words). While he reads it, prepare what doesn't depend on the exact lines
   (set list, cast, references). After his yes: voice and the rest (MASTER-PROMPT section 3).
