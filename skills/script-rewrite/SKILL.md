---
name: script-rewrite
description: Rewrite zaiyh's own story-video script so it fits every one of his script rules (Old Souls voice, hook in the first line, one simple mystery with one twist, planted clues paid off, ending that breathes, word count for the target length) while keeping his story. Use whenever zaiyh sends or pastes a script, a story draft or a new-video handover with a script, or asks to fix, tighten, check or rewrite a script, even if he doesn't say "rewrite".
---

# Rewrite zaiyh's script to fit his rules

zaiyh writes the story; I rewrite it to fit his rules (zaiyh 2026-12-14: "rewrite my script to fit just within the
rules"). This file is the ONE list of his script rules. It merges `lab/story/` (story-rules, script-rules,
titles-and-scripts, title-script-style) and his later corrections. Where those older files disagree with this one,
this one wins: they're kept as background only.

## What stays his (never change without asking)
His plot, his characters and who they are, his twist, his ending idea, his world, any line he marks as a must.
If the story itself breaks a rule below (e.g. 5 named characters, two twists), make the smallest fix that keeps his
idea, and list it under "story changes" so he sees it.

## What I change freely
Wording, sentence length, order of lines, cutting filler, the hook line, planting a clue earlier, splitting or
merging sentences, making dialogue sound like people, trimming to the word count.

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
1. Read his script and the Old Souls transcript. Note his story in 3 sentences and his musts.
2. Rewrite. Save his original as `projects/<video>/script_original.txt` and mine as `projects/<video>/script.txt`.
3. Run `.venv\Scripts\python.exe scripts/script_check.py projects/<video>/script.txt`.
   Use only: median/longest/short-sentence numbers, quoted lines, and the uniqueness lines.
   Ignore its "words" and "sentences" ranges: they come from the old 2-minute samples at 188 wpm; the length rule
   above wins.
4. Score every gate out of 10 (be honest; fix the weakest, then rescore):
   hook pulls in the first 3 s · the central question is gripping · simple enough to tell in 3 sentences ·
   developments matter · clues planted and paid off · stakes rise · twist unexpected but logical · ending pays off the
   opening and has room · no line could be cut · sounds like a person (Old Souls voice).
5. Send zaiyh ONE message: the rewritten script, "N words = M:SS", the score table (all 10s), the hook options, and
   a short list of what I changed and why (wording changes in one line; every story change on its own line).
6. Don't wait: go on to the voice and sets (MASTER-PROMPT 2b). If he objects to a change, fix it and redo only the
   voice lines it touches.
